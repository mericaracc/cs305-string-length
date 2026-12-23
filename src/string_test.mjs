import { readFileSync } from 'node:fs';

const lines = readFileSync('data/cases.tsv', 'utf8').split(/\r?\n/);
const segmenter = new Intl.Segmenter('bs', { granularity: 'grapheme' });

function units(text) {
  const result = [];
  for (let i = 0; i < text.length; i++) {
    const hex = text.charCodeAt(i).toString(16).toUpperCase();
    result.push(hex.padStart(4, '0'));
  }
  return result.join(' ');
}

for (const line of lines) {
  if (!line) continue;
  const [id, s, other] = line.split('\t');

  if (process.argv[2] === '--reference') {
    const groups = Array.from(segmenter.segment(s), part => part.segment);
    const first = groups.slice(0, 3).join('');
    const reversed = groups.reverse().join('');
    const same = s.normalize('NFC') === other.normalize('NFC');
    console.log([id, groups.length, first, reversed, Number(same)].join('\t'));
  } else {
    const reversed = s.split('').reverse().join('');
    const first = s.slice(0, 3);
    const upper = s.toUpperCase();
    console.log([id, s.length, units(reversed), units(first), units(upper), Number(s === other)].join('\t'));
  }
}
