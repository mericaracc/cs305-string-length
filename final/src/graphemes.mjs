import { cases } from './read_cases.mjs';

const segmenter = new Intl.Segmenter('bs', { granularity: 'grapheme' });
for (const [id, s, other] of cases) {
  const groups = Array.from(segmenter.segment(s), part => part.segment);
  const first = groups.slice(0, 3).join('');
  const reversed = groups.reverse().join('');
  const same = s.normalize('NFC') === other.normalize('NFC');
  console.log([id, groups.length, first, reversed, Number(same)].join('\t'));
}
