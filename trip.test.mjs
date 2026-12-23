import test from 'node:test';
import assert from 'node:assert/strict';
import {TRIP, tripStart, tripCoins, tripBonus, sprintPairs, sprintPar, sprintStars, bearing} from './trip.mjs';

test('Anreise beginnt im erlaubten Abstand vor dem Tor und meidet gesperrte Stellen', () => {
  const L = 3000, a = tripStart(100, L);
  assert.equal(a.lead, TRIP.lead); assert.equal(a.d, 2720);
  const b = tripStart(100, L, d => d < 2700 || d > 2800);
  assert.ok(b.lead >= TRIP.leadMin && b.lead <= TRIP.leadMax); assert.ok(b.d < 2700 || b.d > 2800);
  const c = tripStart(100, L, () => false); assert.equal(c.lead, TRIP.lead);
});
test('Muenzen liegen zwischen Start und Tor auf der Fahrbahn', () => {
  for (const lead of [220, 380, 620]) {const c = tripCoins(2900, lead, 3000);
    assert.ok(c.length >= 6 && c.length <= TRIP.coins);
    for (const q of c) {const x = (q.d - 2900 + 3000) % 3000; assert.ok(x >= TRIP.first && x <= lead - 20); assert.ok(Math.abs(q.off) <= 5);}}
});
test('Startguthaben waechst mit den Muenzen und bleibt begrenzt', () => {
  assert.equal(tripBonus(0, 12), 0); assert.equal(tripBonus(1, 12), 1); assert.equal(tripBonus(12, 12), TRIP.bonusMax); assert.equal(tripBonus(99, 12), TRIP.bonusMax); assert.equal(tripBonus(3, 0), 0);
  let p = 0; for (let i = 0; i <= 12; i++) {const b = tripBonus(i, 12); assert.ok(b >= p); p = b;}
});
test('Sprints verbinden verschiedene Tore, jede Nummer einmal', () => {
  const s = sprintPairs(12); assert.equal(s.length, 6); assert.equal(new Set(s.map(q => q.id)).size, 6);
  for (const q of s) {assert.notEqual(q.from, q.to); const gap = Math.min((q.to - q.from + 12) % 12, (q.from - q.to + 12) % 12); assert.ok(gap >= 4);}
  assert.deepEqual(sprintPairs(2), []);
});
test('Sterne: schneller gibt mehr, Unsinn gibt keinen', () => {
  const par = sprintPar(520); assert.ok(par[0] < par[1] && par[1] < par[2]);
  assert.equal(sprintStars(par[0], par), 3); assert.equal(sprintStars(par[1], par), 2); assert.equal(sprintStars(par[2], par), 1); assert.equal(sprintStars(par[2] + .1, par), 0); assert.equal(sprintStars(NaN, par), 0);
});
test('Peilung zeigt nach vorn, links und hinten', () => {
  assert.ok(Math.abs(bearing(0, 0, 0, 0, 10)) < 1e-9); assert.ok(Math.abs(bearing(0, 0, 0, 10, 0) - Math.PI / 2) < 1e-9); assert.ok(Math.abs(Math.abs(bearing(0, 0, 0, 0, -10)) - Math.PI) < 1e-9);
  assert.ok(Math.abs(bearing(0, 0, 3, 0, 10)) <= Math.PI);
});
