"""R127: die letzten 8-Bit-Effekte (22 kHz) durch volle Klaenge ersetzt - Helfer und Instrumente aus art/r120. Aufruf: python3 art/r127/make_sfx.py [Name ...]"""
s120 = open('art/r120/make_sfx.py').read(); exec(s120[:s120.index("if want('crowd')")]); PK = {}
def arp(N, dt, d, p, v=108, t0=0): return [(t0 + i * dt, d, n, v, p) for i, n in enumerate(N)]
def nz(d): return R.standard_normal(int(d * SR))
def gliss(d, f0, f1, k=4, ob=(1, .5, .28, .14), vib=0, vf=6):
    t = T(d); f = f0 * (f1 / f0) ** (t / d) * (1 + vib * np.sin(2 * np.pi * vf * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    return sum(a * np.sin(ph * (i + 1)) for i, a in enumerate(ob)) * np.exp(-t * k) * np.minimum(1, t / .006)
def glocke(d, f, k=3): t = T(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k * q) for m, a, q in ((.5, .5, .6), (1, 1, 1), (1.19, .5, 1.3), (1.5, .35, 1.6), (2, .6, 2), (2.74, .3, 3), (3.76, .2, 4))) * np.minimum(1, t / .002)
S = {}
S['bell'] = lambda: mix(.7, (0, glocke(.7, 1250, 6), 1), (0, bp(nz(.05), 2500, 8000) * np.exp(-T(.05) * 120), .3))
S['bonus'] = lambda: inst(arp((72, 76, 79, 84, 88), .07, .35, GLO, 108) + arp((60, 64, 67, 72, 76), .07, .12, XYL, 100) + [(.35, .5, n, 100, STR) for n in (72, 76, 79)], 1.0)
S['boom'] = lambda: mix(1.1, (0, thump(.9, 130, 30, 4.5), 1.2), (0, lp(nz(1.1), 900) * np.exp(-T(1.1) * 5), 1.5), (0, bp(nz(.3), 800, 5000) * np.exp(-T(.3) * 22), .5))
S['crown'] = lambda: inst(arp((67, 72, 76, 79), .11, .12, TPT, 114) + [(.44, .8, n, 120, p) for n, p in ((84, TPT), (79, TPT), (76, BRS), (60, TBN))] + arp((84, 88, 91, 96), .05, .6, GLO, 90, .46) + [(.44, .8, 49, 80, -1)], 1.4)
S['crush'] = lambda: mix(.7, (0, thump(.4, 170, 40, 9), 1.1), (0, bp(nz(.6), 200, 2600) * np.exp(-T(.6) * 11), .9), *[(R.uniform(.03, .4), bp(nz(.05), 900, 4500) * np.exp(-T(.05) * 90), R.uniform(.3, .8)) for _ in range(12)])
S['fake'] = lambda: inst(arp((74, 70, 66), .07, .12, XYL, 104) + arp((50,), .07, .2, TUBA, 96, .2), .55)
S['fakepop'] = lambda: mix(.6, (0, thump(.25, 320, 70, 14), 1), (0, bp(nz(.25), 700, 5000) * np.exp(-T(.25) * 24), .7), (.06, gliss(.45, 700, 180, 5, vib=.05, vf=14), .45))
S['flat'] = lambda: mix(.6, (0, thump(.22, 190, 60, 15), 1), (.04, gliss(.5, 420, 130, 4, (1, .6, .4, .3), .06, 22), .5), (.02, bp(nz(.5), 900, 3200) * env(.5, .01, .45, 2), .4))
S['unflat'] = lambda: mix(.4, (0, gliss(.3, 180, 620, 5), .8), (.1, thump(.15, 300, 130, 22), .8), (.12, inst(arp((84,), .1, .2, GLO, 90), .28), .3))
S['ink'] = lambda: mix(.8, (0, bp(nz(.7), 250, 1800) * np.exp(-T(.7) * 8), 1), (0, thump(.35, 210, 60, 10), .9), *[(R.uniform(.05, .5), gliss(.09, R.uniform(300, 700), R.uniform(700, 1500), 28, (1, .2)), R.uniform(.3, .6)) for _ in range(12)])
S['mega'] = lambda: mix(1.3, (0, inst(arp((43, 47, 50, 55, 59, 62), .1, .18, TBN, 116) + arp((55, 59, 62, 67, 71, 74), .1, .18, TPT, 108) + [(.6, .6, n, 120, p) for n, p in ((67, TPT), (62, TPT), (43, TUBA), (55, TBN))] + [(.6, .6, 49, 90, -1)], 1.3), 1), (.58, thump(.5, 120, 36, 6), .8))
S['shrink'] = lambda: mix(.7, (0, inst(arp((84, 80, 77, 73, 70, 66), .07, .09, PICC, 104), .6), .7), (0, gliss(.6, 1300, 260, 3, (1, .3), .03, 12), .45))
S['squash'] = lambda: mix(.45, (0, thump(.25, 240, 55, 14), 1), (.01, bp(nz(.35), 250, 1500) * np.exp(-T(.35) * 15), .9), (.05, gliss(.25, 500, 160, 10), .35))
S['meteor'] = lambda: mix(1.4, (0, sweep(1.0, 3600, 420, .7) * env(1.0, .3, .15), .7), (0, gliss(1.0, 1500, 320, .8, (1, .3)) * env(1.0, .3, .1), .25), (.92, thump(.45, 160, 34, 7), 1.2), (.92, lp(nz(.45), 1600) * np.exp(-T(.45) * 9), 1.1))
def muh():
    d = 1.25; t = T(d); f = 150 + 38 * np.sin(np.pi * np.clip(t / d, 0, 1) ** .7) - 26 * t; ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 5 * t))) / SR; q = np.clip(t / .3, 0, 1); y = np.zeros(len(t))
    for h in range(1, 22): fh = f * h; F1 = 260 + 360 * q; F2 = 750 + 350 * q; y += np.sin(ph * h) * (np.exp(-((fh - F1) / 150) ** 2) + .55 * np.exp(-((fh - F2) / 200) ** 2) + .16 * np.exp(-((fh - 2400) / 400) ** 2) + .02)
    return (y + .25 * bp(nz(d), 300, 1500)) * env(d, .09, .42, 1.3)
S['moo'] = muh
S['sand'] = lambda: mix(.4, (0, bp(nz(.4), 1200, 6500) * env(.4, .03, .35, 1.6), 1), (0, thump(.15, 110, 60, 20), .3))
S['select'] = lambda: mix(.16, (0, inst(arp((79,), .1, .08, XYL, 100) + arp((91,), .1, .1, GLO, 60), .15), 1))
S['spiky'] = lambda: mix(1.0, *[(i * .12, thump(.2, 150 + 14 * i, 60, 16), .9) for i in range(7)], *[(i * .12 + .04, bp(nz(.06), 1500, 5200) * np.exp(-T(.06) * 70), .6) for i in range(7)], (0, lp(nz(1.0), 500) * env(1.0, .05, .4), .7))
S['sun'] = lambda: mix(.8, (0, inst(arp((76, 80, 83, 88), .05, .5, CEL, 108) + [(.05, .6, n, 84, STR) for n in (64, 68, 71)], .8), 1), (0, sweep(.6, 600, 4500) * env(.6, .2, .3), .18))
S['thunder'] = lambda: mix(2.4, (0, bp(nz(.3), 900, 8000) * np.exp(-T(.3) * 18), 1), (.03, lp(nz(2.3), 260, 3) * np.exp(-T(2.3) * 1.9) * (1 + .5 * np.sin(2 * np.pi * 3.3 * T(2.3))), 4.5), (0, thump(1.2, 90, 28, 3.5), .8))
def pfeife():
    d = 1.25; t = T(d); g = (np.minimum(1, t / .03) * ((t < .28) + (t > .38) * np.minimum(1, np.maximum(0, (t - .38) / .03)))) * env(d, .01, .3); y = sum(a * np.sin(2 * np.pi * f * (1 - .012 * np.exp(-t * 30)) * t) for f, a in ((622, 1), (740, .9), (932, .8), (1244, .35), (1480, .3)))
    return (y / 3 + .45 * bp(nz(d), 700, 3800)) * g
S['whistle'] = pfeife
def hupe(noten, dauer, p, d): return lambda: inst([(0 if len(noten) == 1 else i * (dauer + .05), dauer, m, 114, q) for i, n in enumerate(noten) for m, q in ((n, p), (n + (4 if p == TPT else 7), p))], d)
S['horn0'] = hupe((67, 67), .16, TPT, .55); S['horn1'] = hupe((60, 65), .2, TBN, .7); S['horn2'] = hupe((79, 76), .15, PICC, .55); S['horn3'] = lambda: pfeife()[: int(.8 * SR)] * env(.8, .01, .2)
def gockel():
    d = .85; t = T(d); u = t / d; f = np.interp(u, (0, .12, .2, .42, .55, .8, 1), (520, 760, 640, 1050, 1120, 980, 620)); ph = 2 * np.pi * np.cumsum(f * (1 + .02 * np.sin(2 * np.pi * 26 * t))) / SR; g = np.interp(u, (0, .03, .14, .19, .24, .8, 1), (0, 1, .8, .1, 1, .9, 0))
    return sum(a * np.sin(ph * (i + 1)) for i, a in enumerate((1, .8, .6, .35, .2, .1))) * g + .15 * bp(nz(d), 1200, 4000) * g
S['horn4'] = gockel
S['levelup'] = lambda: inst(arp((60, 64, 67, 72, 76, 79), .075, .16, XYL, 104) + arp((72, 76, 79, 84), .075, .5, GLO, 92, .2) + [(.48, .6, n, 108, BRS) for n in (60, 67, 72, 76)], 1.15)
S['unlock'] = lambda: inst(arp((76, 83, 88), .08, .35, CEL, 110), .65)
def riesen():  # Stampf-Schleife fuer den Riesenpilz: 16 Schlaege in 6.857 s (140 bpm), nahtlos
    D = 16 * 60 / 140; b = D / 16; ev = []
    B = (43, 43, 50, 43, 48, 48, 43, 43, 50, 50, 43, 43, 45, 47, 48, 50); M = ((0, 67, 1), (1, 71, .5), (1.5, 74, .5), (2, 79, 1), (3, 74, 1), (4, 76, 1), (5, 72, .5), (5.5, 76, .5), (6, 74, 2), (8, 72, 1), (9, 69, .5), (9.5, 72, .5), (10, 71, 1), (11, 67, 1), (12, 69, .5), (12.5, 71, .5), (13, 72, .5), (13.5, 74, .5), (14, 74, 1.5))
    for i, n in enumerate(B): ev += [(i * b, b * .6, n, 118, TUBA), (i * b + b / 2, b * .3, n + 19, 92, TBN), (i * b + b / 2, b * .3, n + 24, 88, TBN), (i * b, .1, 36, 118, -1), (i * b + b / 2, .1, 38, 84, -1)]
    for s, n, l in M: ev += [(s * b, l * b * .85, n, 112, TPT), (s * b, l * b * .85, n + 12, 78, PICC)]
    x = render(ev, D + 1.2, '-'); n = int(D * SR); y = x[:n].copy(); z = x[n:n + int(1.1 * SR)]; y[:len(z)] += z; return y
S['megaloop'] = riesen
S['whirl'] = lambda: sweep(1.0, 500, 2600, .8) * (.55 + .45 * np.sin(2 * np.pi * 7 * T(1.0))) * env(1.0, .06, .5)
if __name__ == '__main__':
    for n, f in S.items():
        if want(n): out(n, f(), 24000, .84, 1.35)
