// Project 5 - C++ (std::string)
// std::string is a sequence of char (1 byte each).
// Our file is UTF-8, so one letter can take 1 to 4 bytes.
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <cctype>
#include <cstdio>
using namespace std;

string showUnits(string s) {
    string result = "";
    for (int i = 0; i < (int)s.length(); i++) {
        char hex[4];
        sprintf(hex, "%02X", (unsigned char)s[i]);
        result = result + hex + " ";
    }
    return result;
}

void print(string id, string measure, string value, string units) {
    cout << "C++\t" << id << "\t" << measure << "\t" << value << "\t" << units << endl;
}

int main() {
    // read the test strings
    vector<string> ids;
    vector<string> texts;
    ifstream file("test_strings.txt");
    string line;
    while (getline(file, line)) {
        if (line == "") continue;
        int tab = line.find('\t');
        ids.push_back(line.substr(0, tab));
        texts.push_back(line.substr(tab + 1));
    }
    file.close();

    for (int i = 0; i < (int)ids.size(); i++) {
        string s = texts[i];

        string reversed = "";
        for (int j = (int)s.length() - 1; j >= 0; j--) {
            reversed = reversed + s[j];
        }

        string first3 = s.substr(0, 3);

        string upper = s;
        for (int j = 0; j < (int)upper.length(); j++) {
            upper[j] = toupper((unsigned char)upper[j]);
        }

        print(ids[i], "input", s, showUnits(s));
        print(ids[i], "length", to_string(s.length()), "");
        print(ids[i], "reverse", reversed, showUnits(reversed));
        print(ids[i], "first3", first3, showUnits(first3));
        print(ids[i], "upper", upper, showUnits(upper));
    }

    // S08 and S09 look the same, S10 and S11 look the same
    print("S08=S09", "compare", texts[7] == texts[8] ? "true" : "false", "");
    print("S10=S11", "compare", texts[9] == texts[10] ? "true" : "false", "");
    return 0;
}
