import { readFileSync } from 'node:fs';

function units(text) {
  const result = [];
  for (let i = 0; i < text.length; i++) {
    const hex = text.charCodeAt(i).toString(16).toUpperCase();
    result.push(hex.padStart(4, '0'));
  }
  return result.join(' ');
}

const lines = readFileSync('data/cases.tsv', 'utf8').trimEnd().split(/\r?\n/);
for (const line of lines) {
  const [id, s, other] = line.split('\t');
  const reversed = s.split('').reverse().join('');
  const first = s.slice(0, 3);
  const upper = s.toUpperCase();
  const equal = Number(s === other);
  console.log([id, s.length, units(reversed), units(first), units(upper), equal].join('\t'));
}
