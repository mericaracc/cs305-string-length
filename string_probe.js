// Project 5 - JavaScript (Node.js)
// In JavaScript a string is a sequence of UTF-16 code units.
const fs = require("fs");

function showUnits(s) {
  let result = "";
  for (let i = 0; i < s.length; i++) {
    let hex = s.charCodeAt(i).toString(16).toUpperCase();
    while (hex.length < 4) hex = "0" + hex;
    result = result + hex + " ";
  }
  return result;
}

function print(id, measure, value, units) {
  console.log("JavaScript\t" + id + "\t" + measure + "\t" + value + "\t" + units);
}

// read the test strings
const ids = [];
const texts = [];
const lines = fs.readFileSync("test_strings.txt", "utf8").split("\n");
for (const line of lines) {
  if (line === "") continue;
  const parts = line.split("\t");
  ids.push(parts[0]);
  texts.push(parts[1]);
}

for (let i = 0; i < ids.length; i++) {
  const s = texts[i];
  const reversed = s.split("").reverse().join("");
  const first3 = s.slice(0, 3);
  const upper = s.toUpperCase();

  print(ids[i], "input", s, showUnits(s));
  print(ids[i], "length", s.length, "");
  print(ids[i], "reverse", reversed, showUnits(reversed));
  print(ids[i], "first3", first3, showUnits(first3));
  print(ids[i], "upper", upper, showUnits(upper));
}

// S08 and S09 look the same, S10 and S11 look the same
print("S08=S09", "compare", texts[7] === texts[8], "");
print("S10=S11", "compare", texts[9] === texts[10], "");
