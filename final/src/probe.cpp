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
    for (unsigned char c : s) {
        if (out.tellp() > 0) out << ' ';
        out << setw(2) << static_cast<unsigned>(c);
    }
    return out.str();
}

int main() {
    setlocale(LC_CTYPE, "C");
    ifstream file("data/cases.tsv", ios::binary);
    if (!file) return 1;
    string line;
    while (getline(file, line)) {
        istringstream in(line);
        string id, s, other;
        getline(in, id, '\t');
        getline(in, s, '\t');
        getline(in, other);
        string rev = s, upper = s;
        reverse(rev.begin(), rev.end());
        for (char& c : upper)
            c = static_cast<char>(toupper(static_cast<unsigned char>(c)));
        string first = s.substr(0, 3);
        bool equal = s == other;
        cout << id << '\t' << s.size() << '\t' << units(rev) << '\t'
                  << units(first) << '\t' << units(upper) << '\t'
                  << equal << '\n';
    }
    return 0;
}
