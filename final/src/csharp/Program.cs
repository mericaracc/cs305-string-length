using System;
using System.IO;
using System.Text;

class Program
{
    static string Units(string s)
    {
        var units = new string[s.Length];
        for (int i = 0; i < s.Length; i++)
            units[i] = ((int)s[i]).ToString("X4");
        return string.Join(" ", units);
    }

    static void Main(string[] args)
    {
        if (args.Length > 0 && args[0] == "--runtime")
        {
            Console.WriteLine(Environment.Version);
            return;
        }
        foreach (string line in File.ReadLines("data/cases.tsv", Encoding.UTF8))
        {
            string[] fields = line.Split('\t');
            string s = fields[1];
            string other = fields[2];
            char[] chars = s.ToCharArray();
            Array.Reverse(chars);
            string reversed = new string(chars);
            string first = s.Substring(0, Math.Min(3, s.Length));
            string upper = s.ToUpperInvariant();
            int equal = s == other ? 1 : 0;
            Console.WriteLine(string.Join("\t", fields[0], s.Length, Units(reversed),
                              Units(first), Units(upper), equal));
        }
    }
}
