"""R120: Effekte in voll statt 8-Bit - Publikum (Raunen, Jubel, Ohhh) aus Einzelstimmen, Klatschen und Pfiffen synthetisiert; Fahr- und Item-Klaenge aus
Orchesterinstrumenten (MuseScore General, MIT) plus Geraeuschschichten. Alles eigene Klaenge. Aufruf: python3 art/r120/make_sfx.py [Name ...]"""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
s9 = open('art/r113/make_jingles.py').read(); exec(s9[:s9.index('MAJ = (0')]); SR = 48000; R = np.random.default_rng(12); ONLY = sys.argv[1:]
T = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, 20000)], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def mix(d, *L):  # (Zeit, Signal, Staerke)
    y = np.zeros(int(d * SR))
    for t, x, g in L: a = int(t * SR); n = min(len(x), len(y) - a); y[a:a + n] += x[:n] * g
    k = int(.012 * SR); y[-k:] *= np.linspace(1, 0, k); return y
def sweep(d, f0, f1, w=.7, o=2):  # Rauschen, dessen Band wandert: Summe fester Baender mit laufendem Gewicht
    t = T(d); n = R.standard_normal(len(t)); y = np.zeros(len(t)); F = np.geomspace(min(f0, f1) * .7, max(f0, f1) * 1.4, 12); c = np.log(f0) + (np.log(f1) - np.log(f0)) * t / d
    for f in F: y += bp(n, f * .84, f * 1.19) * np.exp(-((np.log(f) - c) / w) ** 2 * 3)
    return y / (np.abs(y).max() + 1e-9)
def env(d, a, r, p=1): t = T(d); return np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (d - t) / r)) ** p
def thump(d, f0, f1, k=9): t = T(d); f = f1 + (f0 - f1) * np.exp(-t * 26); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * k)
def inst(ev, d): x = render(ev, d, '-')[:int(d * SR)].copy(); x[-600:] *= np.linspace(1, 0, 600); return x / (np.abs(x).max() + 1e-9)
def out(name, x, sr=24000, peak=.86, soft=1.5):
    x = x / np.abs(x).max(); x = resample_poly(np.concatenate([x, x[:0]]), sr // 1000, 48); x = np.tanh(x / np.abs(x).max() * soft) / np.tanh(soft); wavfile.write(OUT + name + '.wav', sr, (x * peak * 32767).astype(np.int16)); print(name, round(len(x) / sr, 2), 's')
want = lambda n: not ONLY or n in ONLY
# ---- Stimme: Obertoene mit Formanten (F1, F2 wandern von Vokal a nach b)
VOK = {'a': (800, 1250, 2700), 'e': (520, 1850, 2600), 'o': (460, 820, 2600), 'u': (330, 700, 2400), 'i': (300, 2250, 3000)}
def stimme(d, f0, f1, f2, v0, v1, rau=.03, a=.06, r=.3):
    t = T(d); u = t / d; f = np.where(u < .3, f0 + (f1 - f0) * (u / .3) ** .7, f1 + (f2 - f1) * ((u - .3) / .7)); f = f * (1 + .012 * np.sin(2 * np.pi * R.uniform(4.5, 6.5) * t + R.uniform(0, 6)) + rau * lp(R.standard_normal(len(t)), 30) * 6); ph = 2 * np.pi * np.cumsum(f) / SR; y = np.zeros(len(t))
    A, B9 = VOK[v0], VOK[v1]; F = [x + (z - x) * np.clip(u * 2, 0, 1) for x, z in zip(A, B9)]; w = R.uniform(.92, 1.12)
    for h in range(1, 15):
        fh = f * h; g = sum(q * np.exp(-((fh - c * w) / b) ** 2) for c, b, q in zip(F, (160, 210, 340), (1, .62, .3))) + .03; y += np.sin(ph * h + R.uniform(0, 6)) * g * (fh < 7000)
    return (y + bp(R.standard_normal(len(t)), 700, 3600) * .22) * env(d, a, r)
def klatsch(): d = .07; t = T(d); f = R.uniform(900, 2100); return bp(R.standard_normal(len(t)), f * .6, f * 1.9) * np.exp(-t * R.uniform(60, 110)) * np.minimum(1, t / .001)
def pfiff(d, f): t = T(d); u = t / d; fr = f * (1 + .28 * np.sin(np.pi * u) ** 2 + .1 * u); return (np.sin(2 * np.pi * np.cumsum(fr) / SR) + .1 * R.standard_normal(len(t))) * env(d, .04, .1)
def raum(x, ring=False):  # viele Reflexionen von Dach und Rueckwand
    y = x.copy()
    for k in range(26): dl = int(R.uniform(.011, .32) * SR); g = .34 * np.exp(-dl / SR * 9) * R.choice((-1, 1)); y += np.roll(x, dl) * g if ring else np.concatenate([np.zeros(dl), x[:-dl]]) * g
    return y
def ringadd(y, x, t, g): i = (int(t * SR) + np.arange(len(x))) % len(y); np.add.at(y, i, x * g)
if want('crowd'):  # nahtlose Schleife 8 s: Raunen, Rufe, Klatschen, einzelne Pfiffe
    D = 8.0; y = np.zeros(int(D * SR))
    for k in range(230): d = R.uniform(.25, .9); m = R.random() < .55; f = R.uniform(105, 170) if m else R.uniform(190, 310); ringadd(y, stimme(d, f, f * R.uniform(1, 1.25), f * R.uniform(.8, 1), *R.choice(list('aeoui'), 2)), R.uniform(0, D), R.uniform(.25, .6))
    for k in range(46): d = R.uniform(.5, 1.2); f = R.uniform(210, 330) if R.random() < .5 else R.uniform(330, 520); ringadd(y, stimme(d, f, f * 1.4, f * 1.1, *R.choice(['ae', 'oe', 'ea', 'ie'][:3])), R.uniform(0, D), R.uniform(.5, .9))
    for k in range(620): ringadd(y, klatsch(), R.uniform(0, D), R.uniform(.5, 1.6))
    for k in range(5): ringadd(y, pfiff(R.uniform(.25, .5), R.uniform(1900, 2600)), R.uniform(0, D), .22)
    out('crowd', raum(y, True), 24000, .8, 1.2)
def menge(D, n, on, f, v, claps, pf, glide=(1.45, 1.1)):
    y = np.zeros(int(D * SR))
    for k in range(n): d = min(R.uniform(.9, 2.2), D - .05); t = min(max(0, R.normal(on, on * .55)), D - d); b = R.uniform(150, 260) if R.random() < .5 else R.uniform(270, 480); b *= f; y[int(t * SR):int(t * SR) + int(d * SR)] += stimme(d, b, b * glide[0] * R.uniform(.9, 1.1), b * glide[1], *R.choice(v), a=.09, r=.55) * R.uniform(.4, 1)
    for k in range(claps): t = D * R.beta(1.5, 1.8); c = klatsch(); a = int(t * SR); m = min(len(c), len(y) - a); y[a:a + m] += c[:m] * R.uniform(.7, 1.9)
    for k in range(pf): c = pfiff(R.uniform(.3, .6), R.uniform(1800, 2700)); a = int(R.uniform(.2, D - .8) * SR); y[a:a + len(c)] += c * .5
    return raum(y) * env(D, .05, D * .5, 1.4)
if want('cheer'): out('cheer', menge(3.4, 120, .28, 1.05, ['ea', 'ae', 'ua'], 520, 5), 24000, .84, 1.4)
if want('ohh'): out('ohh', menge(1.7, 80, .10, .95, ['oo', 'ou', 'uo'], 0, 0, (1.12, .72)), 24000, .8, 1.2)
if want('hurra'):  # kurzer, spitzer Jubel beim Ueberholen vor der Tribuene
    out('hurra', menge(1.8, 70, .12, 1.15, ['ea', 'ae'], 200, 3), 24000, .8, 1.3)
# ---- Fahren
def arp(N, dt, d, p, v=108, t0=0): return [(t0 + i * dt, d, n, v, p) for i, n in enumerate(N)]
if want('boost'): out('boost', mix(.8, (0, sweep(.75, 260, 3200, .8) * env(.75, .03, .55, 1.5), .75), (0, thump(.4, 150, 46, 9), .9), (.02, inst(arp((55, 62, 67), .035, .34, BRS, 112) + arp((79, 83, 86, 91), .035, .2, GLO, 70, .06), .8), .42)))
if want('rocket'): out('rocket', mix(1.15, (0, thump(.6, 190, 38, 6), 1), (0, sweep(1.1, 300, 4200, .9) * env(1.1, .02, .85, 1.3), .85), (.03, inst(arp((60, 67, 72), .06, .5, TPT, 118) + arp((48, 55), .06, .6, TBN, 112), 1.1), .5)))
for n, N in (('mt1', (67, 71, 74)), ('mt2', (69, 73, 76, 81)), ('mt3', (72, 76, 79, 84, 88))):
    if want(n): k = int(n[2]); d = .42 + .1 * k; out(n, mix(d, (0, sweep(d, 420, 2400 + 700 * k) * env(d, .015, d * .8, 1.5), .4 + .1 * k), (0, thump(.2, 130, 60, 16), .5), (0, inst(arp(N, .036, .16, XYL, 112) + arp(N, .036, .22, TPT, 84 + 8 * k), d), .7)))
if want('hit'): t = T(.6); out('hit', mix(.6, (0, thump(.4, 210, 44, 10), 1), (0, bp(R.standard_normal(len(t)), 250, 2600) * np.exp(-t * 22), .8), (.01, sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((317, 13), (548, 16), (871, 20), (1406, 26))), .22), (.05, inst(arp((50, 44), .11, .16, TBN, 118), .5), .45)))
if want('bump'): t = T(.26); out('bump', mix(.26, (0, thump(.24, 170, 62, 17), 1), (0, bp(R.standard_normal(len(t)), 300, 1500) * np.exp(-t * 48), .7), (0, np.sin(2 * np.pi * 240 * t) * np.exp(-t * 34), .3)))
if want('land'): t = T(.4); out('land', mix(.4, (0, thump(.34, 120, 48, 12), 1), (.0, bp(R.standard_normal(len(t)), 180, 1100) * np.exp(-t * 26), .55), (.06, sweep(.3, 1500, 500) * env(.3, .01, .28, 2), .18)))
if want('slip'): t = T(.75); f = 900 + 130 * np.sin(2 * np.pi * 3.1 * t) - 260 * t; ph = 2 * np.pi * np.cumsum(f * (1 + .02 * lp(R.standard_normal(len(t)), 60) * 5)) / SR; out('slip', mix(.75, (0, (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * env(.75, .02, .5, 1.3), .5), (0, bp(R.standard_normal(len(t)), 900, 3600) * env(.75, .02, .6, 1.4), .35)))
if want('spin'): t = T(.8); f = 1050 - 420 * t + 90 * np.sin(2 * np.pi * 5 * t); ph = 2 * np.pi * np.cumsum(f * (1 + .03 * lp(R.standard_normal(len(t)), 80) * 4)) / SR; out('spin', mix(.8, (0, (np.sin(ph) + .6 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * env(.8, .015, .5, 1.2) * (.7 + .3 * np.sin(2 * np.pi * 9 * t)), .5), (0, bp(R.standard_normal(len(t)), 700, 3000) * env(.8, .01, .7, 1.3), .4)))
if want('whoosh'): out('whoosh', mix(.5, (0, sweep(.5, 380, 2100, .7) * np.sin(np.pi * T(.5) / .5) ** 1.5, 1)))
if want('splash'):
    t = T(1.0); y = bp(R.standard_normal(len(t)), 500, 5200) * np.exp(-t * 6.5) * np.minimum(1, t / .012)
    L = [(0, y, .9), (0, thump(.4, 130, 52, 9), .8)]
    for k in range(22): d = .07; q = T(d); f = R.uniform(500, 1500); L.append((R.uniform(.12, .85), np.sin(2 * np.pi * np.cumsum(f * (1 + 6 * q)) / SR) * np.exp(-q * 55), R.uniform(.12, .3)))
    out('splash', mix(1.0, *L))
# ---- Sammeln und Hinweise
if want('item'): out('item', mix(.75, (0, inst(arp((79, 83, 86, 91), .055, .3, GLO, 108) + arp((67, 71, 74, 79), .055, .1, XYL, 100), .75), 1), (0, sweep(.4, 900, 4200) * env(.4, .05, .3, 1.5), .16)))
if want('ring'): out('ring', mix(.7, (0, inst(arp((84, 88, 91), .05, .4, CEL, 112) + arp((96,), .05, .4, GLO, 92, .1), .7), 1), (0, sweep(.35, 700, 2600) * env(.35, .06, .25), .22)))
if want('trick'): out('trick', mix(.6, (0, inst(arp((74, 78, 81, 86), .042, .12, PICC, 108) + arp((74, 78, 81, 86), .042, .15, XYL, 96), .6), 1), (0, sweep(.34, 500, 2600) * env(.34, .04, .26), .25)))
if want('lap'): out('lap', inst(arp((67, 72, 76), .085, .08, TPT, 112) + [(.255, .5, n, 118, p) for n, p in ((79, TPT), (76, TPT), (72, BRS), (60, TBN))] + [(.255, .6, 91, 96, GLO), (.255, .7, 49, 78, -1)] + arp((38, 38, 38), .085, .05, -1, 86), 1.15))
if want('throw'): out('throw', mix(.4, (0, sweep(.36, 500, 2300) * np.sin(np.pi * T(.36) / .36), .8), (0, inst(arp((72, 79), .05, .1, XYL, 104), .4), .5)))
if want('grab'): out('grab', mix(.55, (0, thump(.2, 210, 90, 18), .8), (.03, inst(arp((60, 64, 67, 72), .04, .16, ACC, 108), .5), .7)))
if want('warn'): out('warn', inst([(0, .09, 79, 112, TPT), (0, .09, 73, 104, TPT), (.13, .13, 79, 118, TPT), (.13, .13, 73, 108, TPT)], .36))
if want('wrong'): out('wrong', inst([(0, .13, 55, 112, TUBA), (0, .13, 56, 96, TBN), (.17, .26, 50, 116, TUBA), (.17, .26, 51, 98, TBN)], .5))
if want('beep'): out('beep', mix(.3, (0, inst([(0, .12, 60, 118, TPT), (0, .2, 84, 90, GLO), (0, .1, 37, 100, -1)], .3), 1)))
if want('go'): out('go', mix(.95, (0, inst([(0, .7, n, 120, p) for n, p in ((72, TPT), (76, TPT), (79, TPT), (60, TBN), (84, GLO))] + [(0, .5, 49, 84, -1), (0, .1, 36, 112, -1)], .9), 1)))
if want('hop'): t = T(.16); f = 260 + 420 * (t / .16) ** .8; out('hop', mix(.16, (0, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(.16, .006, .13), 1), (0, bp(R.standard_normal(len(t)), 400, 2200) * np.exp(-t * 60), .25)))
if want('boing'): t = T(.6); f = 150 + 330 * (1 - np.exp(-t * 9)) + 60 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 6); ph = 2 * np.pi * np.cumsum(f) / SR; out('boing', mix(.6, (0, (np.sin(ph) + .45 * np.sin(2 * ph) + .3 * np.sin(3.01 * ph)) * np.exp(-t * 5.5), 1), (0, thump(.2, 150, 70, 16), .6)))
if want('overtake'): out('overtake', inst(arp((79, 84), .06, .12, XYL, 108) + arp((79, 84), .06, .18, GLO, 78), .4))
if want('shield'): out('shield', inst(arp((72, 76, 79, 84), .03, .7, CEL, 112) + arp((72, 79), .03, .6, STR, 84), .95))
