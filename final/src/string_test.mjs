import { cases } from './read_cases.mjs';

function units(text) {
  const result = [];
  for (let i = 0; i < text.length; i++) {
    const hex = text.charCodeAt(i).toString(16).toUpperCase();
    result.push(hex.padStart(4, '0'));
  }
  return result.join(' ');
}

for (const [id, s, other] of cases) {
  const reversed = s.split('').reverse().join('');
  const first = s.slice(0, 3);
  const upper = s.toUpperCase();
  const equal = Number(s === other);
  console.log([id, s.length, units(reversed), units(first), units(upper), equal].join('\t'));
}
