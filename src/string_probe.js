const fs = require("fs");
const ids = ["", "S01", "S02", "S03", "S04", "S05", "S06", "S07",
             "S08", "S09", "S10", "S11", "S12", "S13"];
const texts = [];

function show(id, operation, text) {
    let codes = "";
    for (let i = 0; i < text.length; i++) {
        codes += text.charCodeAt(i) + " ";
    }
    console.log(id + "\t" + operation + "\t" + text + "\t" + codes);
}

function measure(id, text) {
    let reverse = "";
    for (let i = text.length - 1; i >= 0; i--) {
        reverse += text[i];
    }

    show(id, "input", text);
    console.log(id + "\tlength\t" + text.length);
    show(id, "reverse", reverse);
    show(id, "first3", text.slice(0, 3));
    show(id, "upper", text.toUpperCase());
}

const lines = fs.readFileSync("test_strings.txt", "utf8").split("\n");
let count = 0;
for (let i = 0; i < lines.length; i++) {
    const line = lines[i].replace("\r", "");
    if (line === "") continue;

    const parts = line.split("\t");
    const index = ids.indexOf(parts[0]);
    if (parts.length !== 2 || index < 1 || parts[1] === "" || texts[index] !== undefined) {
        console.error("Invalid or repeated row: " + line);
        process.exit(1);
    }
    texts[index] = parts[1];
    count++;
}

if (count !== 13) {
    console.error("Missing input");
    process.exit(1);
}
for (let i = 1; i <= 13; i++) measure(ids[i], texts[i]);

console.log("S08=S09\tcompare\t" + (texts[8] === texts[9]));
console.log("S10=S11\tcompare\t" + (texts[10] === texts[11]));
