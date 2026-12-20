using System;
using System.IO;
using System.Text;

class StringProbe
{
    static void Show(string id, string operation, string text)
    {
        string codes = "";
        for (int i = 0; i < text.Length; i++)
            codes += (int)text[i] + " ";

        Console.WriteLine(id + "\t" + operation + "\t" + text + "\t" + codes);
    }

    static void Measure(string id, string text)
    {
        string reverse = "";
        for (int i = text.Length - 1; i >= 0; i--)
            reverse += text[i];

        int count = Math.Min(3, text.Length);

        Show(id, "input", text);
        Console.WriteLine(id + "\tlength\t" + text.Length);
        Show(id, "reverse", reverse);
        Show(id, "first3", text.Substring(0, count));
        Show(id, "upper", text.ToUpperInvariant());
    }

    static int InputError()
    {
        Console.Error.WriteLine("Check test_strings.txt. Each ID from S01 to S13 needs one text.");
        return 1;
    }

    static int Main()
    {
        Console.OutputEncoding = Encoding.UTF8;
        string[] ids = {"", "S01", "S02", "S03", "S04", "S05", "S06", "S07",
                        "S08", "S09", "S10", "S11", "S12", "S13"};
        string[] texts = new string[14];
        if (!File.Exists("test_strings.txt")) return InputError();
        string[] lines = File.ReadAllLines("test_strings.txt");
        int count = 0;

        for (int i = 0; i < lines.Length; i++)
        {
            if (lines[i] == "") continue;
            string[] parts = lines[i].Split('\t');
            int index = Array.IndexOf(ids, parts[0]);
            if (parts.Length != 2 || index < 1 || parts[1] == "" || texts[index] != null)
                return InputError();
            texts[index] = parts[1];
            count++;
        }

        if (count != 13) return InputError();
        for (int i = 1; i <= 13; i++) Measure(ids[i], texts[i]);

        Console.WriteLine("S08=S09\tcompare\t" + (texts[8] == texts[9]));
        Console.WriteLine("S10=S11\tcompare\t" + (texts[10] == texts[11]));
        return 0;
    }
}
