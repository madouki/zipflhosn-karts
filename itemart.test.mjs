import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {ITEM_SVG} from './itemart.mjs';
test('jedes Item im Spiel hat ein eigenes, gueltiges Bild', () => {
  const g = fs.readFileSync('./game.js', 'utf8'), names = g.match(/ITEM_NAMES=\{([^}]*)\}/)[1].split(',').map(s => s.split(':')[0].trim());
  for (const k of [...names, 'empty']) {const s = ITEM_SVG[k]; assert.ok(s, k); assert.ok(s.startsWith('<svg') && s.endsWith('</svg>'), k); assert.ok(!/undefined|NaN/.test(s), k);
    for (const t of ['g', 'svg', 'defs', 'linearGradient']) assert.equal((s.match(new RegExp(`<${t}[ >]`, 'g')) || []).length, (s.match(new RegExp(`</${t}>`, 'g')) || []).length, k + ' ' + t);
    for (const id of s.match(/url\(#(\w+)\)/g) || []) assert.ok(s.includes(`id="${id.slice(5, -1)}"`), k + id);}
  assert.equal(new Set(Object.values(ITEM_SVG)).size, Object.keys(ITEM_SVG).length);
});
