import { readFileSync } from 'node:fs';

const segmenter = new Intl.Segmenter('bs', { granularity: 'grapheme' });
const lines = readFileSync('data/cases.tsv', 'utf8').trimEnd().split(/\r?\n/);
for (const line of lines) {
  const [id, s, other] = line.split('\t');
  const groups = [];
  for (const part of segmenter.segment(s)) groups.push(part.segment);
  const first = groups.slice(0, 3).join('');
  const reversed = groups.reverse().join('');
  const same = s.normalize('NFC') === other.normalize('NFC');
  console.log([id, groups.length, first, reversed, Number(same)].join('\t'));
}
