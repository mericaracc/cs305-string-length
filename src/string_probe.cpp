#include <iostream>
#include <fstream>
#include <string>
#include <cctype>
using namespace std;

void show(string id, string operation, string text) {
    cout << id << '\t' << operation << '\t' << text << '\t';
    for (int i = 0; i < (int)text.length(); i++) {
        unsigned char byte = text[i];
        cout << (int)byte << " ";
    }
    cout << endl;
}

void measure(string id, string text) {
    string reverse = "";
    for (int i = (int)text.length() - 1; i >= 0; i--) {
        reverse += text[i];
    }

    string upper = text;
    for (int i = 0; i < (int)text.length(); i++) {
        unsigned char byte = text[i];
        upper[i] = (char)toupper(byte);
    }

    show(id, "input", text);
    cout << id << "\tlength\t" << text.length() << endl;
    show(id, "reverse", reverse);
    show(id, "first3", text.substr(0, 3));
    show(id, "upper", upper);
}

int main() {
    string ids[] = {"", "S01", "S02", "S03", "S04", "S05", "S06", "S07",
                    "S08", "S09", "S10", "S11", "S12", "S13"};
    string texts[14];
    ifstream file("test_strings.txt");
    string line;
    int count = 0;

    while (getline(file, line)) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        if (line.empty()) continue;

        // Each row starts with an ID like S08 followed by a tab.
        int i = 1;
        while (i <= 13 && ids[i] != line.substr(0, 3)) i++;
        if (i > 13 || line.length() < 5 || line[3] != '\t' ||
            line.find('\t', 4) != string::npos || texts[i] != "") {
            cerr << "Invalid or repeated row: " << line << endl;
            return 1;
        }
        texts[i] = line.substr(4);
        count++;
    }

    if (count != 13) {
        cerr << "Check test_strings.txt for missing input." << endl;
        return 1;
    }
    for (int i = 1; i <= 13; i++) measure(ids[i], texts[i]);

    cout << "S08=S09\tcompare\t" << (texts[8] == texts[9] ? "true" : "false") << endl;
    cout << "S10=S11\tcompare\t" << (texts[10] == texts[11] ? "true" : "false") << endl;
    return 0;
}
