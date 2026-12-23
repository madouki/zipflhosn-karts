// R99 Anreise und Querfeldein-Sprints in der offenen Welt - reine Rechnung, ohne Browser pruefbar (trip.test.mjs)
//   Anreise  zwischen zwei Cup-Rennen faehrt man das letzte Stueck bis zum Tor der naechsten Strecke selbst;
//            unterwegs liegen Muenzen, sie werden zum Startguthaben im naechsten Rennen
//   Sprint   von einer Saeule am Strassenrand quer ueber die Insel zu einem anderen Tor, auf Zeit, bis zu drei Sterne
export const TRIP = Object.freeze({
  lead: 380,        // so viele Meter vor dem Zieltor geht die Anreise los
  leadMin: 220, leadMax: 620,
  coins: 12, gap: 24, first: 40, wave: 4.6,
  bonusMax: 5,      // hoechstes Startguthaben
  limit: 90,        // danach geht es von selbst weiter
  pace: [27.5, 23, 18], // m/s fuer drei, zwei, einen Stern (Luftlinie)
  grace: 3.5,       // Anfahren und Einlenken
  sprints: 6,
});
const mod = (a, n) => ((a % n) + n) % n;

/** Startpunkt der Anreise: moeglichst lead Meter vor dem Tor, nur an freien Stellen. */
export function tripStart(gate, length, free = () => true) {
  const hi = Math.min(TRIP.leadMax, length * .4), lo = Math.min(TRIP.leadMin, hi);
  for (let k = 0; k <= 60; k++) for (const s of [1, -1]) {
    const lead = TRIP.lead + s * k * 6;
    if (lead < lo || lead > hi) continue;
    const d = mod(gate - lead, length);
    if (free(d)) return {d, lead};
  }
  const lead = Math.min(Math.max(TRIP.lead, lo), hi);
  return {d: mod(gate - lead, length), lead};
}
/** Muenzen in einer Schlangenlinie zwischen Start und Tor. */
export function tripCoins(d0, lead, length) {
  const out = [];
  for (let i = 0; i < TRIP.coins; i++) {
    const x = TRIP.first + i * TRIP.gap;
    if (x > lead - 20) break;
    out.push({d: mod(d0 + x, length), off: TRIP.wave * Math.sin(i * .9)});
  }
  return out;
}
/** Startguthaben aus den eingesammelten Muenzen. */
export const tripBonus = (got, total) => total > 0 && got > 0 ? Math.max(1, Math.round(Math.min(1, got / total) * TRIP.bonusMax)) : 0;
/** Sprint-Paare: Saeule hinter Tor i, Ziel vier oder fuenf Tore weiter, quer ueber die Insel. */
export function sprintPairs(n, count = TRIP.sprints) {
  const out = [];
  if (n < 4) return out;
  for (let k = 0; k < Math.min(count, Math.floor(n / 2)); k++) {const from = k * 2, to = (from + Math.floor(n / 3) + (k % 2)) % n; out.push({from, to, id: 'q' + (k + 1)});}
  return out;
}
/** Zeiten (Sekunden) fuer einen, zwei und drei Sterne, absteigend streng. */
export const sprintPar = dist => TRIP.pace.map(v => Math.round((dist / v + TRIP.grace) * 10) / 10);
export const sprintStars = (time, par) => Number.isFinite(time) && time > 0 ? par.filter(p => time <= p).length : 0;
/** Winkel von der Blickrichtung h zum Ziel, -PI..PI. */
export function bearing(x, z, h, tx, tz) {
  let a = Math.atan2(tx - x, tz - z) - h;
  while (a > Math.PI) a -= 2 * Math.PI;
  while (a < -Math.PI) a += 2 * Math.PI;
  return a;
}
