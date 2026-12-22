using System;
using System.IO;
using System.Text;

static string Units(string text)
{
    string[] codes = new string[text.Length];
    for (int i = 0; i < text.Length; i++)
        codes[i] = ((int)text[i]).ToString("X4");
    return string.Join(" ", codes);
}

foreach (string line in File.ReadLines("cases.tsv", Encoding.UTF8))
{
    string[] fields = line.Split('\t');
    string text = fields[1];
    string other = fields[2];

    int length = text.Length;
    char[] chars = text.ToCharArray();
    Array.Reverse(chars);
    string reverse = new string(chars);
    string first = text.Substring(0, Math.Min(3, length));
    string upper = text.ToUpperInvariant();
    int equal = text == other ? 1 : 0;
    Console.WriteLine(string.Join(",", fields[0], "C#", length, Units(reverse), Units(first), Units(upper), equal));
}
