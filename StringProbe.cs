// Project 5 - C#
// In C# a string is a sequence of char, and a char is a UTF-16 code unit.
using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

class StringProbe
{
    static string ShowUnits(string s)
    {
        string result = "";
        for (int i = 0; i < s.Length; i++)
        {
            result = result + ((int)s[i]).ToString("X4") + " ";
        }
        return result;
    }

    static void Print(string id, string measure, string value, string units)
    {
        Console.WriteLine("C#\t" + id + "\t" + measure + "\t" + value + "\t" + units);
    }

    static void Main()
    {
        Console.OutputEncoding = Encoding.UTF8;

        // read the test strings
        List<string> ids = new List<string>();
        List<string> texts = new List<string>();
        foreach (string line in File.ReadAllLines("test_strings.txt"))
        {
            if (line == "") continue;
            string[] parts = line.Split('\t');
            ids.Add(parts[0]);
            texts.Add(parts[1]);
        }

        for (int i = 0; i < ids.Count; i++)
        {
            string s = texts[i];

            char[] chars = s.ToCharArray();
            Array.Reverse(chars);
            string reversed = new string(chars);

            string first3 = s.Substring(0, Math.Min(3, s.Length));

            // invariant: result does not depend on the computer's language setting
            string upper = s.ToUpperInvariant();

            Print(ids[i], "input", s, ShowUnits(s));
            Print(ids[i], "length", s.Length.ToString(), "");
            Print(ids[i], "reverse", reversed, ShowUnits(reversed));
            Print(ids[i], "first3", first3, ShowUnits(first3));
            Print(ids[i], "upper", upper, ShowUnits(upper));
        }

        // S08 and S09 look the same, S10 and S11 look the same
        Print("S08=S09", "compare", (texts[7] == texts[8]).ToString().ToLower(), "");
        Print("S10=S11", "compare", (texts[9] == texts[10]).ToString().ToLower(), "");
    }
}
