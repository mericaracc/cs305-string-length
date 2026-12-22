import { readFileSync } from 'node:fs';

const lines = readFileSync('data/cases.tsv', 'utf8').split(/\r?\n/);
if (lines[lines.length - 1] === '') lines.pop();

export const cases = lines.map(line => line.split('\t'));
