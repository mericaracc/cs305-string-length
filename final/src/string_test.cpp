#include <algorithm>
#include <cctype>
#include <clocale>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;

string units(const string& s) {
    ostringstream out;
    out << hex << uppercase << setfill('0');
    for (size_t i = 0; i < s.size(); ++i) {
        if (i > 0) out << ' ';
        unsigned char byte = s[i];
        out << setw(2) << static_cast<int>(byte);
    }
    return out.str();
}

int main() {
    setlocale(LC_CTYPE, "C");
    ifstream file("data/cases.tsv", ios::binary);
    if (!file) return 1;
    string line;
    while (getline(file, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        istringstream in(line);
        string id, s, other;
        getline(in, id, '\t');
        getline(in, s, '\t');
        getline(in, other);
        string rev = s, upper = s;
        reverse(rev.begin(), rev.end());
        for (char& c : upper) {
            unsigned char byte = static_cast<unsigned char>(c);
            c = static_cast<char>(toupper(byte));
        }
        string first = s.substr(0, 3);
        bool equal = s == other;
        cout << id << '\t' << s.size() << '\t' << units(rev) << '\t'
                  << units(first) << '\t' << units(upper) << '\t'
                  << equal << '\n';
    }
    return 0;
}
