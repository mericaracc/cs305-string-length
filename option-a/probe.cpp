#include <algorithm>
#include <cctype>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;

string units(const string& text) {
    ostringstream out;
    out << hex << uppercase << setfill('0');
    for (size_t i = 0; i < text.size(); i++) {
        if (i > 0) out << ' ';
        unsigned char byte = text[i];
        out << setw(2) << int(byte);
    }
    return out.str();
}

int main() {
    ifstream file("cases.tsv");
    if (!file) {
        cerr << "Cannot open cases.tsv\n";
        return 1;
    }
    string line;
    while (getline(file, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        istringstream row(line);
        string id, text, other;
        getline(row, id, '\t');
        getline(row, text, '\t');
        getline(row, other);

        size_t length = text.size();
        string reversed = text;
        reverse(reversed.begin(), reversed.end());
        string first = text.substr(0, 3);
        string upper = text;
        for (char& c : upper) {
            unsigned char byte = c;
            c = static_cast<char>(toupper(byte));
        }
        bool equal = text == other;
        cout << id << ",C++," << length << ',' << units(reversed) << ','
             << units(first) << ',' << units(upper) << ',' << equal << '\n';
    }
}
