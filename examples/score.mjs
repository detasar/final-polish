#!/usr/bin/env node
import assert from 'node:assert/strict';

// Contract: score is a number or null. Null alone means missing.
const originalTable = score => score === null ? '—' : String(score);
const originalCard = score => score === null ? '—' : String(score);
const tempting = score => String(score || '—');
const displayScore = score => String(score ?? '—');
const tableScore = displayScore;
const cardScore = displayScore;

for (const [input, expected, shortcutExpected] of [
  [8, '8', '8'],
  [0, '0', '—'],
  [null, '—', '—'],
]) {
  for (const render of [originalTable, originalCard, tableScore, cardScore]) {
    assert.equal(render(input), expected);
  }
  assert.equal(tempting(input), shortcutExpected);
  console.log(`${String(input).padEnd(4)} | original ${expected} | shortcut ${tempting(input)} | shared ${displayScore(input)}`);
}
assert.notEqual(tempting(0), originalTable(0));
console.log('Both views preserve zero and missing. The truthiness shortcut fails at zero.');
