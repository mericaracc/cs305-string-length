import { readFileSync } from 'node:fs';

function units(text) {
  const codes = [];
  for (let i = 0; i < text.length; i++) {
    const hex = text.charCodeAt(i).toString(16).toUpperCase();
    codes.push(hex.padStart(4, '0'));
  }
  return codes.join(' ');
}

const lines = readFileSync('cases.tsv', 'utf8').split(/\r?\n/);
for (const line of lines) {
  if (line === '') continue;
  const [id, text, other] = line.split('\t');
  const length = text.length;
  const reverse = text.split('').reverse().join('');
  const first = text.slice(0, 3);
  const upper = text.toUpperCase();
  const equal = Number(text === other);
  console.log([id, 'JavaScript', length, units(reverse), units(first), units(upper), equal].join(','));
}
