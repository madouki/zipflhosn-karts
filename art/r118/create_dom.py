"""Zipflhosn Karts R118: Riesendom - Himmelsstadt aus weissem Marmor, blauen Daechern und Gold: Dom, Glockenturm, Kapelle, Glockentor, Glocke,
Blasebalg-Platte, schwebende Inseln, Kandelaber, Kugelbaum, Rosenbogen. Eigene Entwuerfe. y oben, +z zur Strasse. Aufruf: python3 art/r118/create_dom.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
if LOW: # Handy-Fassung: Kanten ohne Fase, Rohre mit weniger Seiten
    box0, tube0, ball0 = box, tube, ball
    def box(m, c, s, ro=None, b=.08): o = box0(m, c, s, ro); o.modifiers.clear(); [setattr(f, 'use_smooth', False) for f in o.data.polygons]; return o
    def tube(m, p, r, n=6, sub=3, *a, **k): return tube0(m, p, r, 3 if n < 6 else 4, 1 if len(p) > 6 else min(sub, 2), False)
    def ball(m, c, s, n=10, h=7, *a, **k): return ball0(m, c, s, max(5, int(n * .7)), max(4, int(h * .7)), *a, **k)
mat('Marmor', (.97, .95, .92), .5, 0, (.95, .90, .86), .17); mat('MarmorS', (.82, .80, .85), .6, 0, (.80, .78, .86), .12); mat('MarmorR', (.92, .72, .68), .55); mat('Dach', (.07, .25, .62), .45); mat('DachH', (.14, .40, .80), .45); mat('Gold', (1, .68, .16), .25, .45); mat('Bronze', (.86, .52, .17), .28, .45); mat('BronzeD', (.48, .26, .08), .4, .4)
mat('Blau', (.06, .16, .52), .5); mat('Rot', (.70, .06, .14), .5); mat('Holz', (.40, .21, .10), .8); mat('Leder', (.62, .26, .12), .7); mat('LederD', (.38, .14, .07), .75); mat('Dunkel', (.10, .10, .20), .8); mat('Fels', (.55, .50, .58), .95); mat('FelsH', (.72, .66, .70), .95); mat('Rasen', (.36, .66, .26), .95); mat('Blatt', (.12, .46, .20), .9); mat('BlattH', (.24, .60, .26), .9); mat('Bluete', (1, .80, .88), .8); mat('BlueteR', (.94, .30, .46), .7); mat('Rinde', (.38, .24, .16), .95)
mat('GlutF', (1, .74, .34), .4, 0, (1, .52, .14), 1.4); mat('GlutB', (.35, .68, 1), .3, 0, (.08, .38, 1), .85); mat('GlutR', (1, .30, .38), .3, 0, (1, .08, .18), .85); mat('GlutG', (1, .80, .30), .3, 0, (1, .60, .10), .95); mat('GlutV', (.70, .42, 1), .3, 0, (.38, .12, 1), .85); mat('GlutM', (.35, .95, .70), .3, 0, (.05, .75, .40), .8)
KK = lambda n: max(4, int(round(n * (1 if not LOW else .6)))); klotz = lambda m, c, s, ro=None, b=.08: box(m, c, s, ro, b); BUNT = ('GlutB', 'GlutR', 'GlutG', 'GlutV', 'GlutM')
def spitz(w, h, n=8): # Spitzbogen-Umriss, Breite w, Hoehe h, von links unten nach rechts unten
    r = w * .92; y0 = h - math.sqrt(r * r - (r - w / 2) ** 2); L = []
    for k in range(n + 1): x = -w / 2 + w / 2 * k / n; L.append((x, y0 + math.sqrt(max(0, r * r - (x - (r - w / 2)) ** 2))))
    return [(-w / 2, 0)] + L + [(-x, y) for x, y in L[::-1][1:]] + [(w / 2, 0)]
def fenster(c, w, h, ry=0, bunt=True, rahm='Gold'):
    P = spitz(w, h, KK(7)); C9 = Vector(c); f = lambda x, y, z: C9 + rot((x, y, z), (0, ry, 0)); n = len(P)
    if bunt:
        rows = 5
        for r in range(rows): # Farbfelder als Baender
            y0, y1 = h * r / rows, h * (r + 1) / rows; B = [(max(-w / 2, min(w / 2, x)), min(y1, max(y0, y))) for x, y in P]; mesh([f(x, y, .05) for x, y in B], [tuple(range(n))[::-1]], BUNT[r % 5], False)
    else: mesh([f(x, y, .05) for x, y in P], [tuple(range(n))[::-1]], 'GlutF', False)
    tube(rahm, [f(x, y, .08) for x, y in P], .09 * w ** .5, 5, 1); tube(rahm, [f(0, 0, .1), f(0, h * .98, .1)], .05 * w ** .5, 4, 1); [tube(rahm, [f(-w / 2, h * k, .1), f(w / 2, h * k, .1)], .04 * w ** .5, 4, 1) for k in (.3, .6)]
def rose(c, R, ry=0):
    f = lambda x, y, z: Vector(c) + rot((x, y, z), (0, ry, 0)); n = 12
    for k in range(n):
        a, b = 2 * pi * k / n, 2 * pi * (k + 1) / n
        for r0, r1, o in ((.0, .38, 0), (.38, .72, 2), (.72, 1, 1)): v = [f(cos(q) * R * r, sin(q) * R * r, .06) for r in (r0, r1) for q in (a, b)]; mesh(v, [(0, 2, 3, 1)], BUNT[(k + o) % 5], False)
        tube('Marmor', [f(0, 0, .12), f(cos(a) * R, sin(a) * R, .12)], R * .035, 4, 1)
    for r, w in ((1.04, .10), (.72, .045), (.38, .05)): tube('Gold', [f(cos(2 * pi * k / KK(30)) * R * r, sin(2 * pi * k / KK(30)) * R * r, .14) for k in range(KK(30) + 1)], R * w, 6, 1)
def helm(c, R, h, n=8, m='Dach', knauf=True): # Turmhelm mit Graten
    lathe(m, [(R * 1.12, 0), (R * .92, h * .12), (R * .42, h * .55), (.02, h)], c, n); [tube('Gold', [(c[0] + cos(q) * R * r, c[1] + h * y, c[2] + sin(q) * R * r) for r, y in ((1.12, 0), (.92, .12), (.42, .55), (.03, 1))], R * .045, 4, 1) for q in [2 * pi * k / n for k in range(n)]]
    if knauf: ball('Gold', (c[0], c[1] + h + R * .1, c[2]), (R * .2,) * 3, 9, 7); tube('Gold', [(c[0], c[1] + h, c[2]), (c[0], c[1] + h + R * .75, c[2])], R * .05, 5, 1)
def turm(x, z, w, h, hh, fen=True):
    klotz('MarmorS', (x, 1, z), (w * 1.25, 2.4, w * 1.25), None, .15); klotz('Marmor', (x, h / 2 + 1, z), (w, h, w), None, .15); [klotz('Marmor', (x + sx * w * .5, h / 2 + .6, z + sz * w * .5), (w * .22, h + .8, w * .22), None, .08) for sx in (-1, 1) for sz in (-1, 1)]
    for y in (.36, .68, 1.0): klotz('MarmorS' if y < 1 else 'Gold', (x, h * y + 1, z), (w * 1.16, w * .09, w * 1.16), None, .05)
    if fen:
        for ry, dx, dz in ((0, 0, 1), (pi / 2, 1, 0), (-pi / 2, -1, 0)): [fenster((x + dx * w * .5, h * y + 1.6, z + dz * w * .5), w * .36, h * .2, ry, k != 2) for k, y in enumerate((.10, .42, .73))]
    helm((x, h + 1.1, z), w * .62, hh); [helm((x + sx * w * .5, h + 1.1, z + sz * w * .5), w * .13, w * .75, 6, 'DachH') for sx in (-1, 1) for sz in (-1, 1)]
def dachs(c, w, l, h, m='Dach'): # Satteldach laengs z, Giebel vorn/hinten
    x, y, z = c; V = [(x - w / 2, y, z - l / 2), (x + w / 2, y, z - l / 2), (x + w / 2, y, z + l / 2), (x - w / 2, y, z + l / 2), (x, y + h, z - l / 2), (x, y + h, z + l / 2)]; mesh(V, [(0, 4, 5, 3), (1, 2, 5, 4)], m, False); mesh(V, [(0, 1, 4), (3, 5, 2)], 'Marmor', False)
    tube('Gold', [V[4], V[5]], .22, 6, 1); [tube('Gold', [V[a], V[b]], .16, 5, 1) for a, b in ((3, 5), (2, 5))]
# ---- Dom: 40 m breit, 62 m hoch
klotz('MarmorS', (0, .5, -14), (42, 1.6, 50), None, .2); [klotz('Marmor', (0, .3 + .35 * k, 12.6 - .8 * k), (16 - 1.4 * k, .5, 3), None, .06) for k in range(4)]
klotz('Marmor', (0, 13, -15), (18, 24, 44)); dachs((0, 25, -15), 20.5, 45.5, 11); [klotz('Marmor', (s * 14, 7.5, -16), (10, 13, 40)) for s in (-1, 1)]; [mesh([(s * 9, 18.2, -36), (s * 9, 18.2, 4), (s * 19.6, 13.8, 4), (s * 19.6, 13.8, -36)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], 'DachH', False) for s in (-1, 1)]
for k in range(5): # Strebepfeiler, Seitenfenster
    z = 1 - 8 * k
    for s in (-1, 1): klotz('Marmor', (s * 19.6, 8, z), (1.5, 15, 1.7), None, .1); helm((s * 19.6, 15.4, z), .9, 3.4, 6, 'DachH'); tube('Marmor', [(s * 19.4, 14.4, z), (s * 14.5, 19.6, z), (s * 9.2, 21.8, z)], .55, 6, 4); fenster((s * 19.02, 3.2, z - 4), 3.4, 8, s * pi / 2); fenster((s * 9.03, 19.2, z - 4), 2.8, 4.6, s * pi / 2)
turm(-13.5, 9, 8.6, 34, 19); turm(13.5, 9, 8.6, 34, 19); klotz('Marmor', (0, 14, 7.6), (18.6, 27, 1.8)); rose((0, 19.4, 8.56), 5.0); klotz('Gold', (0, 12.6, 8.4), (18, .4, .7)); klotz('Gold', (0, 27.6, 8.0), (19, .5, 1.6))
for i, (w, h, m) in enumerate(((7.4, 11.2, 'MarmorS'), (6.2, 10, 'Marmor'), (5.0, 8.8, 'MarmorR'))): P5 = spitz(w, h, KK(8)); tube(m, [(x, y + 1.4, 8.75 - .1 * i) for x, y in P5], .5, 7, 1)
P5 = spitz(4.4, 8.2, 8); mesh([(x, y + 1.4, 8.62) for x, y in P5], [tuple(range(len(P5)))[::-1]], 'GlutF', False); [klotz('Holz', (s * 1.6, 4.4, 8.8), (1.1, 5.6, .16), (0, s * .5, 0)) for s in (-1, 1)]
lathe('Marmor', [(6.4, 0), (6.4, 7), (6.9, 7.4)], (0, 27, -24), KK(20)); lathe('DachH', [(6.8, 0), (6.5, 2.6), (5.2, 5.2), (2.8, 7.2), (.7, 8.0)], (0, 34.4, -24), KK(24)); [tube('Gold', [(cos(q) * r, 34.4 + y, -24 + sin(q) * r) for r, y in ((6.85, 0), (6.6, 2.6), (5.3, 5.2), (2.9, 7.2), (.7, 8.05))], .17, 5, 1) for q in [2 * pi * k / 10 for k in range(10)]]; [fenster((sin(q) * 6.42, 28.2, -24 + cos(q) * 6.42), 1.7, 4.6, q) for q in [2 * pi * k / 10 for k in range(10)]]; lathe('Marmor', [(1.2, 0), (1.2, 2.6)], (0, 42.2, -24), 10); helm((0, 44.8, -24), 1.3, 5, 8, 'Gold'); finish('DM_Dom')
# ---- Einzelner Glockenturm und Kapelle
turm(0, 0, 7.6, 26, 14); [klotz('Dunkel', (dx * 3.82, 22.6, dz * 3.82), (2.6 if dz else .1, 4.4, .1 if dz else 2.6), None, .02) for dx, dz in ((0, 1), (1, 0), (-1, 0))]; lathe('Bronze', [(1.2, 0), (1.0, .4), (.7, 1.5), (.5, 2.0), (0, 2.2)], (0, 21.4, 3.7), 14); finish('DM_Turm')
klotz('MarmorS', (0, .5, 0), (9.6, 1.2, 13), None, .15); klotz('Marmor', (0, 4.4, 0), (8, 7.4, 11.4)); dachs((0, 8.1, 0), 9.6, 12.6, 5.6); rose((0, 8.6, 5.74), 1.35); P5 = spitz(2.7, 4.6, 7); mesh([(x, y + 1.0, 5.76) for x, y in P5], [tuple(range(len(P5)))[::-1]], 'GlutF', False); tube('Marmor', [(x, y + 1.0, 5.85) for x, y in P5], .3, 6, 1); [fenster((s * 4.02, 2.6, z), 1.6, 3.8, s * pi / 2) for s in (-1, 1) for z in (-3.4, 0, 3.4)]; klotz('Marmor', (0, 14.6, 3.6), (2.6, 4.4, 2.6)); helm((0, 16.8, 3.6), 1.7, 6.2, 8); [klotz('Dunkel', (0, 14.9, 4.92), (1.3, 2.2, .08), None, .02)]; [ball('BlattH', (s * 5.2, 1.4, z), (1.1, 1.2, 1.1), 9, 7) for s in (-1, 1) for z in (5.2, -4.8)]; [ball('BlueteR', (s * 5.2 + dx, 2.0 + dy, 5.2 + dz), (.24,) * 3, 6, 4) for s in (-1, 1) for dx, dy, dz in ((.5, .3, .7), (-.4, .1, .9), (.1, .55, .6))]; finish('DM_Kapelle')
# ---- Glockentor: zwei Marmorpfeiler, Spitzbogen, Querjoch fuer die Glocke auf y=12.4
for s in (-1, 1):
    klotz('MarmorS', (s * 13, .8, 0), (4.0, 2.2, 4.0), None, .2); klotz('Marmor', (s * 13, 7.6, 0), (2.5, 13, 2.5), None, .15); [klotz('Marmor', (s * 13 + a * 1.2, 7.6, b * 1.2), (.6, 13.4, .6), None, .08) for a in (-1, 1) for b in (-1, 1)]; klotz('Gold', (s * 13, 14.1, 0), (3.5, .5, 3.5), None, .1); helm((s * 13, 14.4, 0), 1.7, 7.2); [fenster((s * 13, 4.0, 1.27), 1.2, 6.0, 0)]
    klotz('Blau', (s * 13, 9, 1.75), (.1, .1, .1))
tube('Marmor', [(-12 + 24 * k / 24, 13.0 + 6.2 * (1 - abs(1 - k / 12) ** 1.7), 0) for k in range(25)], .85, 8, 1); tube('Gold', [(-12 + 24 * k / 24, 13.0 + 6.2 * (1 - abs(1 - k / 12) ** 1.7) + .85, 0) for k in range(25)], .22, 6, 1); klotz('Marmor', (0, 13.4, 0), (24, .9, 1.4), None, .15); [tube('Marmor', [(x, 13.6, 0), (x, 13.0 + 6.2 * (1 - abs(x / 12) ** 1.7), 0)], .22, 6, 1) for x in (-9, -6, -3, 3, 6, 9)]; helm((0, 19.0, 0), 1.2, 4.4); rose((0, 16.3, .3), 1.75); rose((0, 16.3, -.3), 1.75, pi); klotz('Holz', (0, 12.75, 0), (8.6, .55, .8), None, .1); finish('DM_Tor')
# ---- Glocke: Aufhaengung im Ursprung, haengt nach unten (Laenge 7.6)
tube('Holz', [(0, 0, 0), (0, -3.2, 0)], .22, 7, 1); klotz('Holz', (0, -3.3, 0), (2.6, .7, .8), None, .12); [klotz('Gold', (s * .8, -3.3, 0), (.2, .8, .9), None, .04) for s in (-1, 1)]
lathe('Bronze', [(2.55, -8.0), (2.62, -7.75), (2.3, -7.2), (1.85, -6.2), (1.62, -5.0), (1.42, -4.3), (.9, -3.85), (0, -3.7)], (0, 0, 0), KK(34)); lathe('BronzeD', [(0, -4.6), (1.3, -4.8), (1.6, -6.0), (2.05, -7.2), (2.5, -7.98)], (0, 0, 0), KK(26)); [torus('Gold', (0, y, 0), r, .09, None, KK(32), 6) for y, r in ((-7.35, 2.40), (-7.05, 2.25), (-4.75, 1.60), (-4.45, 1.50))]
[ball('Gold', (cos(q) * 1.86, -6.0, sin(q) * 1.86), (.26, .34, .26), 7, 5) for q in [2 * pi * k / 8 for k in range(8)]]; tube('BronzeD', [(0, -4.4, 0), (0, -7.6, 0)], .14, 6, 1); ball('BronzeD', (0, -8.0, 0), (.55, .62, .55), 12, 8); finish('DM_Glocke')
# ---- Blasebalg-Platte (r 3.5): Falten, Goldrand, Pfeile
lathe('Holz', [(3.5, 0), (3.5, .16), (0, .16)], (0, 0, 0), KK(34)); lathe('Leder', [(3.25, .16), (3.4, .24), (3.15, .32), (3.3, .40)], (0, 0, 0), KK(34)); lathe('Blau', [(3.3, .40), (3.3, .48), (0, .48)], (0, 0, 0), KK(34)); torus('Gold', (0, .46, 0), 3.25, .14, None, KK(38), 7); torus('Gold', (0, .49, 0), 1.9, .07, None, KK(28), 5)
[mesh([(-1.25, .52, z), (0, .52, z + 1.0), (1.25, .52, z), (1.25, .52, z - .5), (0, .52, z + .5), (-1.25, .52, z - .5)], [(0, 1, 4, 5), (1, 2, 3, 4)], 'GlutG', False) for z in (-.9, .2, 1.3)]; [ball('GlutF', (cos(q) * 2.6, .5, sin(q) * 2.6), (.16, .1, .16), 7, 4) for q in [2 * pi * k / 12 for k in range(12)]]; finish('DM_Balg')
# ---- Schwebende Inseln: Rasen oben, Fels nach unten, kleiner Tempel / Turm
def insel(R, H, seed):
    r = random.Random(seed); n = KK(18); k = 6; V = []; ph = r.uniform(0, 6)
    for i in range(k + 1):
        t = i / k; q = R * (1 - t ** 1.5 * .96)
        for j in range(n): a = 2 * pi * j / n; w = 1 + .10 * sin(3 * a + ph) + .06 * sin(5 * a) + r.uniform(-.07, .07); V.append((cos(a) * q * w, -H * t + (0 if i == 0 else r.uniform(-.04, .04) * H), sin(a) * q * w))
    F0 = []; F1 = []
    for i in range(k):
        for j in range(n): (F1 if (i + j * 7 % 5 // 4) % 3 == 1 else F0).append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n)[::-1])
    mesh(V, F0, 'Fels', False); mesh(V, F1, 'FelsH', False); W = [(x * 1.03, .5 + r.uniform(-.1, .2), z * 1.03) for x, _, z in V[:n]]; mesh([(0, 1.0, 0)] + W + [(x * 1.05, -.7, z * 1.05) for x, _, z in V[:n]], [(0, 1 + (j + 1) % n, 1 + j) for j in range(n)] + [(1 + j, 1 + (j + 1) % n, 1 + n + (j + 1) % n, 1 + n + j) for j in range(n)], 'Rasen', False)
insel(15, 22, 4); lathe('Marmor', [(7.4, .6), (7.4, 1.4), (6.6, 1.5), (6.6, 2.1), (0, 2.1)], (0, 0, 0), KK(26)); [(tube('Marmor', [(cos(q) * 5.4, 2.0, sin(q) * 5.4), (cos(q) * 5.4, 9, sin(q) * 5.4)], .48, 9, 1), torus('Gold', (cos(q) * 5.4, 8.8, sin(q) * 5.4), .5, .12, None, 9, 5)) for q in [2 * pi * k / 8 for k in range(8)]]; lathe('Marmor', [(6.4, 9), (6.4, 10.2), (5.8, 10.3)], (0, 0, 0), KK(26)); lathe('DachH', [(6.0, 10.2), (5.6, 12), (4.2, 13.8), (2, 15), (0, 15.3)], (0, 0, 0), KK(26)); ball('Gold', (0, 15.9, 0), (.8,) * 3, 10, 7); ball('GlutG', (0, 5, 0), (1.3,) * 3, 14, 10); [ball(m, (x, y, z), (q, q * .85, q), 10, 7) for m, x, y, z, q in (('Blatt', 11, 2, 3, 2.2), ('Bluete', -10.5, 2.2, 4, 2.3), ('BlattH', -9, 1.6, -7, 1.9), ('Bluete', 8, 1.8, -8, 2))]; finish('DM_InselA')
insel(11, 18, 9); turm(0, 0, 5.2, 16, 10); [ball(m, (x, y, z), (q, q * .85, q), 10, 7) for m, x, y, z, q in (('Bluete', 6.8, 2, 3, 2.1), ('BlattH', -6.6, 1.8, 3.6, 2.0), ('Blatt', -4, 1.6, -7, 1.8))]; finish('DM_InselB')
# ---- Kandelaber, Kugelbaum bluehend, Rosenbeet
lathe('Marmor', [(0, 0), (.62, 0), (.62, .4), (.34, .7), (0, .7)], (0, 0, 0), 12); lathe('Gold', [(.2, .6), (.12, 1.2), (.2, 1.5), (.1, 2.0), (.1, 3.6), (.2, 3.7), (0, 3.7)], (0, 0, 0), 10); [tube('Gold', [(0, 3.0, 0), (s * .45, 2.85, 0), (s * .85, 3.1, 0), (s * .9, 3.5, 0)], .07, 6, 4) for s in (-1, 1)]; [(lathe('Marmor', [(.13, 0), (.13, .55), (0, .55)], (x, y, 0), 8), ball('GlutF', (x, y + .82, 0), (.17, .32, .17), 8, 6), lathe('Gold', [(.05, -.08), (.26, .04), (0, .05)], (x, y, 0), 9)) for x, y in ((-.9, 3.5), (0, 3.75), (.9, 3.5))]; finish('DM_Leuchter')
r = random.Random(6); tube('Rinde', [(0, -.3, 0), (.1, 1.6, 0), (0, 3.0, 0)], [.34, .26, .2], 8, 3); ball('BlattH', (0, 4.6, 0), (2.1, 1.95, 2.1), 16, 11); [ball('Bluete' if k % 4 else 'BlueteR', (cos(a) * cos(b) * 2.0, 4.6 + sin(b) * 1.86, sin(a) * cos(b) * 2.0), (.40, .34, .40), 6, 5) for k, (a, b) in enumerate([(r.uniform(0, 6.28), r.uniform(-.7, 1.45)) for _ in range(34 if not LOW else 18)])]; finish('DM_Baum')
# ---- Kirchenschiff um den Tunnel (60 m lang, wird in z gestreckt): zwei Portalfassaden, Strebewerk, Dach, Kuppel. Oeffnung 25 m breit, 12.4 m hoch
def portal(z, s): # s=+1 Fassade schaut nach +z
    P7 = [(-12.6, -.5)] + [(-cos(pi * k / 18) * 12.6, 1.2 + sin(pi * k / 18) * 11.4) for k in range(19)] + [(12.6, -.5)]; n = len(P7); A7 = [(-21, -.5)] + [(-21 + 42 * k / 18, 25) for k in range(19)] + [(21, -.5)]
    for q in (0, 1): zz = z - s * 1.4 * q; V = [(x, y, zz) for x, y in P7] + [(x, y, zz) for x, y in A7]; f = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; mesh(V, f + [g[::-1] for g in f], 'Marmor', False)
    [tube(m, [(x * k, y * k - (k - 1) * 1.2, z + s * o) for x, y in P7], w, 7, 1) for k, o, w, m in ((1.0, .1, .55, 'Gold'), (1.06, .45, .5, 'Marmor'), (1.12, .75, .5, 'MarmorS'), (1.18, 1.0, .5, 'Marmor'))]
    [ball(BUNT[k % 5], (-cos(pi * (k + .5) / 15) * 12.6 * 1.09, 1.0 + sin(pi * (k + .5) / 15) * 11.4 * 1.09, z + s * 1.15), (.42,) * 3, 8, 6) for k in range(15)]
    ry = 0 if s > 0 else pi; rose((0, 20.2, z + s * .1), 3.7, ry); klotz('Gold', (0, 25.2, z), (42, .6, 2.2)); mesh([(-12, 25.4, z), (12, 25.4, z), (0, 36, z)], [(0, 1, 2), (2, 1, 0)], 'Marmor', False); [tube('Gold', [(a * 12.4, 25.4, z + s * .1), (0, 36.4, z + s * .1)], .3, 6, 1) for a in (-1, 1)]; helm((0, 36.2, z), .9, 4.5); fenster((0, 26.6, z + s * .1), 3.4, 5.6, ry, False)
    [fenster((a * 7.6, 15.6, z + s * .1), 2.2, 6.2, ry) for a in (-1, 1)]
    for a in (-1, 1):
        x = a * 21; klotz('MarmorS', (x, 1, z), (8.6, 2.6, 8.6), None, .15); klotz('Marmor', (x, 16, z), (7, 32, 7), None, .15); [klotz('Marmor', (x + sx * 3.5, 16.2, z + sz * 3.5), (1.5, 33, 1.5), None, .08) for sx in (-1, 1) for sz in (-1, 1)]; [klotz('MarmorS' if y < 32 else 'Gold', (x, y, z), (8, .6, 8), None, .05) for y in (11, 21.5, 32.2)]
        [fenster((x, y, z + s * 3.52), 2.5, 6.6, ry, k < 2) for k, y in enumerate((3.2, 13.2, 23.6))]; [fenster((x + a * 3.52, y, z), 2.5, 6.6, a * pi / 2, k < 2) for k, y in enumerate((3.2, 13.2, 23.6))]; helm((x, 32.4, z), 4.4, 17); [helm((x + sx * 3.5, 32.4, z + sz * 3.5), .95, 5, 6, 'DachH') for sx in (-1, 1) for sz in (-1, 1)]
portal(30, 1); portal(-30, -1)
# R121: Schmuck fuer die Fassaden - Posaunenengel auf Saeulen, Blendarkade, Sternenfries, Krabben am Giebel, Banner
def engel(c, g=1, ry=0): # etwa 5 g hoch, Blick nach +z
    f = lambda x, y, z: tuple(Vector(c) + rot((x * g, y * g, z * g), (0, ry, 0))); lathe('Marmor', [(1.05, 0), (.95, .5), (.62, 1.9), (.7, 2.7), (.5, 3.2), (.16, 3.45), (0, 3.5)], tuple(c), KK(14)) if g == 1 else lathe('Marmor', [(r * g, y * g) for r, y in ((1.05, 0), (.95, .5), (.62, 1.9), (.7, 2.7), (.5, 3.2), (.16, 3.45), (0, 3.5))], tuple(c), KK(14))
    ball('Marmor', f(0, 3.95, 0), (.46 * g,) * 3, 12, 9); torus('Gold', f(0, 4.62, 0), .42 * g, .06 * g, (0, 0, 0)) if False else tube('Gold', [f(cos(q) * .42, 4.65, sin(q) * .42) for q in [2 * pi * k / 12 for k in range(13)]], .06 * g, 4, 1)
    tube('Gold', [f(cos(q) * .66, 1.95, sin(q) * .66) for q in [2 * pi * k / 12 for k in range(13)]], .07 * g, 4, 1); [tube('Marmor', [f(a * .5, 2.95, 0), f(a * .75, 2.7, .5), f(a * .12, 3.45, .95)], .17 * g, 6, 2) for a in (-1, 1)]; tube('Gold', [f(0, 3.75, .42), f(0, 4.25, 1.9)], .07 * g, 6, 1); lathe('Gold', [(.05 * g, 0), (.12 * g, .3 * g), (.36 * g, .6 * g)], f(0, 4.2, 1.95), 8)
    for a in (-1, 1): [tube('Gold' if k % 2 else 'Marmor', [f(a * .25, 2.75 + .1 * k, -.45), f(a * (1.0 + .16 * k), 3.2 + .42 * k, -.7), f(a * (1.9 + .1 * k), 2.0 + .78 * k, -.75)], .2 * g, 5, 3) for k in range(4)]
def schmuck(z, s):
    ry = 0 if s > 0 else pi; o = z + s * .14
    for a in (-1, 1):
        x = a * 15.2; lathe('MarmorS', [(1.5, 0), (1.5, .5), (1.1, .9), (.86, 1.4), (.86, 6.6), (1.15, 7.0), (1.5, 7.3), (1.5, 7.8), (0, 7.8)], (x, 0, z + s * 2.2), KK(14)); tube('Gold', [(x + cos(q) * .95, 1.4, z + s * 2.2 + sin(q) * .95) for q in [2 * pi * k / 14 for k in range(15)]], .13, 5, 1); engel((x, 7.8, z + s * 2.2), 1.25, ry)
        q = [(x - 1.25, 23.6), (x + 1.25, 23.6), (x + 1.25, 15.6), (x, 14.3), (x - 1.25, 15.6)]; mesh([(u, v, o + s * .12) for u, v in q], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 'Blau', False); tube('Gold', [(u, v, o + s * .16) for u, v in q + q[:1]], .11, 5, 1); tube('Gold', [(x - 1.6, 23.8, o + s * .3), (x + 1.6, 23.8, o + s * .3)], .16, 6, 1); [ball('Gold', (x, 19.6 + dy, o + s * .16), (w, h, .08), 8, 6) for dy, w, h in ((0, .62, .62), (1.5, .28, .28), (-1.5, .28, .28))]
        X9 = a * 21
        for y in (11.6, 22.2, 30.6): klotz('Gold' if y > 30 else 'MarmorS', (X9, y, z), (8.1, .7, 8.1), None, .12); klotz('Blau' if y < 30 else 'MarmorR', (X9, y + .85, z), (7.35, .9, 7.35), None, .04)
        n = 7
        for k in range(1, n): u = k / n; ball('Gold', (a * 12.6 * (1 - u), 25.7 + 10.8 * u, z), (.5, .62, .5), 7, 5) # Krabben
    klotz('Blau', (0, 24.05, o), (26.5, 1.5, .22), None, .04); [ball('Gold', (-12.2 + 24.4 * k / 12, 24.05, o + s * .16), (.36, .36, .1), 8, 5) for k in range(13)]; tube('Gold', [(-13, 23.2, o + s * .1), (13, 23.2, o + s * .1)], .13, 5, 1)
    G9 = [(-9.4, 26.4), (9.4, 26.4), (0, 34.6)]; mesh([(x, y, z + s * .1) for x, y in G9], [(0, 1, 2), (2, 1, 0)], 'Blau', False); tube('Gold', [(x, y, z + s * .16) for x, y in G9 + G9[:1]], .16, 5, 1); fenster((0, 26.9, z + s * .16), 2.6, 5.2, ry)
    S9 = [(cos(pi / 2 + pi * k / 8) * (1 if k % 2 == 0 else .45), sin(pi / 2 + pi * k / 8) * (1 if k % 2 == 0 else .45)) for k in range(16)]
    for x, y, r9 in ((-4.2, 27.9, .95), (4.2, 27.9, .95), (-6.7, 27.2, .5), (6.7, 27.2, .5), (0, 33.1, .55)): mesh([(x, y, z + s * .2)] + [(x + u * r9, y + v * r9, z + s * .18) for u, v in S9], [(0, k + 1, (k + 1) % 16 + 1) for k in range(16)] + [(0, (k + 1) % 16 + 1, k + 1) for k in range(16)], 'Gold', False)
schmuck(30, 1); schmuck(-30, -1)
for a in (-1, 1):
    klotz('Marmor', (a * 17.6, 9, 0), (1.6, 18, 58), None, .1); V = [(a * 18.4, 18, -29), (a * 18.4, 18, 29), (a * 12, 22.5, 29), (a * 12, 22.5, -29)]; mesh(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'DachH', False); klotz('Marmor', (a * 12, 22.5, 0), (1, 6, 58), None, .1); klotz('Gold', (a * 18.5, 18.1, 0), (.5, .5, 58), None, .05)
    for k in range(7): z = -22 + 7.35 * k; klotz('Marmor', (a * 20.4, 9, z), (1.5, 18, 1.6), None, .1); helm((a * 20.4, 17.9, z), .95, 4, 6, 'DachH'); tube('Marmor', [(a * 20.2, 17, z), (a * 16, 22.4, z), (a * 12.4, 24.4, z)], .5, 6, 4)
    [fenster((a * 18.42, 4.2, -18.3 + 7.35 * k), 3.6, 10, a * pi / 2) for k in range(6)]; [fenster((a * 12.52, 20.3, -18.3 + 7.35 * k), 2.6, 4, a * pi / 2) for k in range(6)]
dachs((0, 25.4, 0), 25.5, 59, 10.6); lathe('Marmor', [(7, -4), (7, 5), (7.6, 5.5)], (0, 34, 0), KK(22)); lathe('DachH', [(7.4, 0), (7.1, 2.8), (5.7, 5.8), (3, 8), (.7, 8.8)], (0, 39.4, 0), KK(26)); [tube('Gold', [(cos(q) * r, 39.4 + y, sin(q) * r) for r, y in ((7.45, 0), (7.2, 2.8), (5.8, 5.8), (3.1, 8), (.7, 8.85))], .18, 5, 1) for q in [2 * pi * k / 10 for k in range(10)]]; [fenster((sin(q) * 7.02, 34.6, cos(q) * 7.02), 1.9, 4.2, q) for q in [2 * pi * k / 10 for k in range(10)]]; helm((0, 48.2, 0), 1.5, 6, 8, 'Gold'); finish('DM_Schiff')
# ---- Garten: Rosenbeet mit Marmorkante, Brunnen, Saeulengang
r = random.Random(12); klotz('Marmor', (0, .18, 0), (7.2, .5, 2.2), None, .12); klotz('Blatt', (0, .55, 0), (6.7, .55, 1.7), None, .22); [ball(('Bluete', 'BlueteR', 'BlueteR', 'Weisz' if False else 'GlutG' if False else 'Bluete')[k % 4], (r.uniform(-3.1, 3.1), .92 + r.uniform(0, .14), r.uniform(-.7, .7)), (.27, .24, .27), 7, 5) for k in range(34 if not LOW else 18)]; [(klotz('Marmor', (a * 3.6, .6, 0), (.8, 1.3, .8), None, .08), ball('Gold', (a * 3.6, 1.45, 0), (.34,) * 3, 9, 7)) for a in (-1, 1)]; finish('DM_Beet')
mat('Wasser', (.30, .74, .95), .08, 0, (.06, .34, .55), .35); lathe('Marmor', [(6.4, 0), (6.4, 1.1), (6.7, 1.3), (6.0, 1.4), (5.8, .7), (0, .7)], (0, 0, 0), KK(34)); lathe('Wasser', [(5.9, 1.05), (0, 1.1)], (0, 0, 0), KK(30)); lathe('Marmor', [(1.1, .7), (.7, 2.0), (.6, 3.4), (3.0, 4.2), (3.2, 4.5), (2.8, 4.5), (.5, 4.0), (.4, 6.0), (1.5, 6.6), (1.6, 6.85), (0, 6.6)], (0, 0, 0), KK(26)); lathe('Wasser', [(2.9, 4.42), (0, 4.46)], (0, 0, 0), KK(24)); [tube('Wasser', [(cos(q) * 3.0, 4.45, sin(q) * 3.0), (cos(q) * 3.7, 3.9, sin(q) * 3.7), (cos(q) * 4.2, 1.1, sin(q) * 4.2)], [.16, .22, .30], 6, 4) for q in [2 * pi * k / 10 for k in range(10)]]; tube('Wasser', [(0, 6.6, 0), (0, 8.8, 0)], [.5, .12], 8, 2); ball('Gold', (0, 6.9, 0), (.55,) * 3, 10, 7); finish('DM_Brunnen')
klotz('MarmorS', (0, .25, 0), (17, .7, 3.6), None, .12); [lathe('Marmor', [(.72, .5), (.72, .9), (.5, 1.1), (.44, 6.2), (.7, 6.5), (.7, 6.9), (0, 6.9)], (-7 + 3.5 * k, 0, 0), 12) for k in range(5)]; klotz('Marmor', (0, 7.3, 0), (16.6, .9, 2.4), None, .1); klotz('Gold', (0, 7.9, 0), (17, .3, 2.8), None, .05); klotz('Dach', (0, 8.25, 0), (16.4, .5, 2.2), None, .15); [tube('BlattH', [(-7 + 3.5 * k + .5 * cos(2.2 * j), .8 + .55 * j, .5 * sin(2.2 * j)) for j in range(10)], .13, 5, 1) for k in (0, 2, 4)]; [ball('BlueteR' if (j + k) % 2 else 'Bluete', (-7 + 3.5 * k + .62 * cos(2.2 * j), .8 + .55 * j, .62 * sin(2.2 * j)), (.2,) * 3, 6, 4) for k in (0, 2, 4) for j in range(1, 10, 2)]; finish('DM_Kolonnade')
# ---- R121 Riesenwaechter: Marmorritter mit Goldkanten, blauem Umhang und Fluegelhelm. Augen (0, 12, .9) und Hellebarde baut das Spiel
klotz('MarmorS', (0, .7, 0), (4.6, 1.4, 4.6), None, .2); klotz('Gold', (0, 1.45, 0), (4.2, .16, 4.2), None, .04)
for a in (-1, 1):
    tube('Marmor', [(a * .85, 1.4, .1), (a * .9, 3.4, .15), (a * .75, 5.6, 0)], [.62, .66, .78], 10, 2); ball('Marmor', (a * .88, 1.75, .5), (.62, .42, 1.0), 12, 8); ball('Gold', (a * .92, 3.7, .55), (.42, .5, .3), 10, 7); tube('Gold', [(a * .87 + cos(q) * .68, 2.3, .12 + sin(q) * .68) for q in [2 * pi * k / 12 for k in range(13)]], .08, 5, 1)
    ball('Marmor', (a * 2.05, 10.3, 0), (1.12, .95, 1.1), 16, 11); tube('Gold', [(a * 2.05 + cos(q) * 1.1, 10.0, sin(q) * 1.08) for q in [2 * pi * k / 18 for k in range(19)]], .1, 5, 1); ball('Gold', (a * 2.3, 11.2, 0), (.22, .3, .22), 8, 6)
    [tube('Gold' if k % 2 else 'Marmor', [(a * .85, 12.3 + .12 * k, -.1), (a * (1.35 + .06 * k), 13.0 + .28 * k, -.35), (a * (1.5 + .02 * k), 13.5 + .5 * k, -.6)], .17, 5, 3) for k in range(4)]
lathe('Blau', [(2.15, 4.3), (1.75, 5.4), (1.45, 6.5), (1.3, 7.0)], (0, 0, 0), KK(20)); tube('Gold', [(cos(q) * 2.15, 4.35, sin(q) * 2.15) for q in [2 * pi * k / 20 for k in range(21)]], .12, 5, 1); lathe('Gold', [(1.36, 6.7), (1.46, 6.95), (1.36, 7.25)], (0, 0, 0), KK(20))
lathe('Marmor', [(1.25, 7.1), (1.5, 8.2), (1.75, 9.4), (1.6, 10.5), (.8, 11.1), (.5, 11.3)], (0, 0, 0), KK(20)); [mesh([(0, 9.3, 1.92)] + [(cos(pi / 2 + pi * k / 8) * r9, 9.3 + sin(pi / 2 + pi * k / 8) * r9, 1.84) for k in range(16) for r9 in [(1.0 if k % 2 == 0 else .42)]], [(0, k + 1, (k + 1) % 16 + 1) for k in range(16)] + [(0, (k + 1) % 16 + 1, k + 1) for k in range(16)], 'Gold', False)]
lathe('Marmor', [(.62, 11.1), (.92, 11.5), (.95, 12.4), (.82, 13.0), (.42, 13.45), (0, 13.6)], (0, 0, 0), KK(18)); lathe('Gold', [(.97, 12.55), (1.02, 12.7), (.95, 12.85)], (0, 0, 0), KK(18)); klotz('Dunkel', (0, 12.0, .84), (1.05, .34, .14), None, .02); tube('Gold', [(0, 11.2, .93), (0, 12.6, .98), (0, 13.75, .1), (0, 13.2, -.85)], .12, 6, 4); [ball('Rot', (0, 13.9 - .1 * k * k * .5, -.1 - .34 * k), (.24, .46, .3), 8, 6) for k in range(5)]
tube('Marmor', [(-2.2, 10.0, 0), (-2.7, 8.6, .2), (-2.55, 7.3, .8)], [.5, .44, .4], 8, 2); tube('Marmor', [(2.2, 10.0, 0), (2.9, 9.0, .5), (2.7, 8.2, 1.4)], [.5, .44, .4], 8, 2)
for m, r9, w9 in (('Gold', 1.75, .16), ('Blau', 1.5, .24)): V = [(-3.0 - w9, 7.6, .3)] + [(-3.0 - w9 * .6, 7.6 + sin(2 * pi * k / 24) * r9 * 1.3, .3 + cos(2 * pi * k / 24) * r9) for k in range(24)]; mesh(V, [(0, k + 1, (k + 1) % 24 + 1) for k in range(24)] + [(0, (k + 1) % 24 + 1, k + 1) for k in range(24)], m, False)
ball('Gold', (-3.3, 7.6, .3), (.2, .5, .5), 10, 7)
V = [(x * (1.5 + .75 * (1 - y)), 3.0 + 7.6 * y, -1.05 - .75 * (1 - y) - .22 * cos(x * 7)) for y in (0, .33, .66, 1) for x in [-1 + 2 * k / 8 for k in range(9)]]; f = [(j * 9 + k, j * 9 + k + 1, j * 9 + k + 10, j * 9 + k + 9) for j in range(3) for k in range(8)]; mesh(V, f + [q[::-1] for q in f], 'Blau', True); tube('Gold', V[:9], .1, 5, 1)
finish('DM_Waechter')
export('dom.glb')
