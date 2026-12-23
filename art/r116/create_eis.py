"""Zipflhosn Karts R116: Eisstock-See - Alpengipfel, verschneite Tannen, Almhuette mit Lichtern, Laterne, Eiskristalle, Riesen-Eisstock, Eisbaer
auf Schlittschuhen, Schneeball. Eigene Entwuerfe. y oben, +z zur Strasse. Aufruf: python3 art/r116/create_eis.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); P9 = os.path.join(H9, '../r108/create_spuk.py'); s9 = open(P9).read(); __file__ = P9; exec(s9[:s9.index('# ---- Ballvilla')])
mat('Fels', (.30, .36, .54), .95); mat('FelsH', (.43, .50, .68), .95); mat('FelsD', (.20, .25, .42), .95); mat('Schnee', (.95, .97, 1), .8); mat('SchneeS', (.70, .81, .97), .85)
mat('Nadel', (.05, .27, .22), .9); mat('NadelH', (.09, .38, .28), .9); mat('Rinde', (.26, .15, .09), .95); mat('Balken', (.36, .19, .09), .85); mat('BalkenH', (.53, .30, .15), .85); mat('Stein', (.46, .50, .60), .95)
mat('Rot', (.78, .06, .10), .5); mat('RotD', (.50, .03, .08), .6); mat('Blau', (.06, .22, .70), .5); mat('Gold', (.95, .66, .18), .3, .4); mat('Stahl', (.70, .76, .86), .25, .35); mat('Eisen', (.10, .12, .20), .5, .3); mat('Fell', (.96, .95, .92), .95); mat('FellS', (.80, .83, .90), .95); mat('Schwarz', (.03, .03, .05), .3); mat('Weiss', (1, 1, 1), .3); mat('Rosa', (.95, .55, .60), .7)
mat('GlutF', (1, .72, .32), .4, 0, (1, .50, .12), 1.35); mat('GlutE', (.34, .74, 1), .12, 0, (.06, .42, .95), .75); mat('GlutE2', (.62, .90, 1), .12, 0, (.16, .55, .9), .6)
KK = lambda n: max(4, int(round(n * (1 if not LOW else .62)))); klotz = lambda m, c, s, ro=None, b=.08: box(m, c, s, ro, b)
# ---- Alpengipfel: Hoehenfeld mit Graten; Schnee nach Hoehe und Neigung
def berg(seed, R, H, gipfel, n=26):
    n = n if not LOW else 18; r = random.Random(seed); g = [(x, z, h, w) for x, z, h, w in gipfel]
    def h(x, z):
        best = 0
        for gx, gz, gh, gw in g:
            dx, dz = x - gx, z - gz; a = math.atan2(dz, dx); d = math.hypot(dx, dz); grat = 1 + .24 * math.cos(a * 5 + gx) + .12 * math.cos(a * 9 + gz * 2); best = max(best, gh * max(0, 1 - d / (gw * grat)) ** 1.12)
        return best
    V = []; F1 = {'Fels': [], 'FelsH': [], 'FelsD': [], 'Schnee': [], 'SchneeS': []}; rr = [[(r.uniform(-.32, .32), r.uniform(-.32, .32), r.uniform(-.04, .04)) for _ in range(n + 1)] for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1): dx, dz, dy = rr[i][j]; x = (i + dx) / n * 2 - 1; z = (j + dz) / n * 2 - 1; y = h(x, z); V.append((x * R, y * H + (dy * H if y > .12 else 0) - 2, z * R))
    for i in range(n):
        for j in range(n):
            for t in (((i, j), (i, j + 1), (i + 1, j)), ((i + 1, j), (i, j + 1), (i + 1, j + 1))):
                k = [a * (n + 1) + b for a, b in t]; p = [Vector(V[q]) for q in k]; y = sum(q.y for q in p) / 3 / H
                if y < .012: continue
                nn = (p[1] - p[0]).cross(p[2] - p[0]).normalized(); st = nn.y; m = ('Schnee' if nn.x + nn.z * .5 > -.25 else 'SchneeS') if y > .60 - .1 * nn.z + r.uniform(-.05, .05) or (st > .74 and y > .22) or y < .07 else ('FelsH' if nn.x > .30 else 'FelsD' if nn.x < -.35 else 'Fels'); F1[m].append(tuple(k))
    [mesh(V, f, m, False) for m, f in F1.items() if f]
berg(4, 46, 84, [(0, 0, 1, .78), (.42, .22, .62, .5), (-.44, -.1, .70, .5), (-.1, .5, .42, .42)]); finish('ES_BergA')
berg(9, 52, 62, [(-.34, 0, .92, .58), (.30, .08, 1, .62), (.0, .45, .5, .45), (.62, -.2, .55, .36)]); finish('ES_BergB')
# ---- Tanne: vier gezackte Schuerzen, Schneepolster folgen den Aesten
def tanne(seed, h=8.4, name='ES_TanneA'):
    r = random.Random(seed); tube('Rinde', [(0, -.3, 0), (0, 1.9, 0)], [.42, .34], 8, 1); L = 4
    for l in range(L):
        t = l / L; y0 = 1.2 + (h - 2.2) * t; ro = 2.65 * (1 - t * .74); hh = 2.75 * (1 - t * .3); n = 14 if not LOW else 10; P = [(0, y0 + hh, 0)]; S1 = [(0, y0 + hh + .12, 0)]; f = []; fs = []
        for j in range(n): a = 2 * pi * (j + .5 * (l % 2)) / n; z = j % 2; q = ro * (1 if z == 0 else .74) * r.uniform(.94, 1.06); P.append((cos(a) * q, y0 - (.28 if z == 0 else -.12), sin(a) * q)); q2 = q * (.70 if z == 0 else .50); S1.append((cos(a) * q2, y0 + hh * (.30 if z == 0 else .50) + .10, sin(a) * q2))
        for j in range(n): f.append((0, 1 + (j + 1) % n, 1 + j)); fs.append((0, 1 + (j + 1) % n, 1 + j))
        mesh(P, f + [tuple(range(1, n + 1))], 'NadelH' if l % 2 else 'Nadel', False); mesh(S1, fs, 'Schnee', False)
    finish(name)
tanne(1); tanne(5, 6.6, 'ES_TanneB')
# ---- Almhuette
klotz('Stein', (0, .7, 0), (9.6, 1.5, 7.4), None, .15); klotz('BalkenH', (0, 3.1, 0), (9, 3.5, 6.8)); [tube('Balken', [(-4.7, 1.7 + .58 * k, s * 3.42), (4.7, 1.7 + .58 * k, s * 3.42)], .26, 7, 1) for k in range(6) for s in (-1, 1)]; [tube('Balken', [(s * 4.52, 1.95 + .58 * k, -3.6), (s * 4.52, 1.95 + .58 * k, 3.6)], .26, 7, 1) for k in range(5) for s in (-1, 1)]
for s in (-1, 1): mesh([(s * 4.4, 4.7, -3.3), (s * 4.4, 4.7, 3.3), (s * 4.4, 7.4, 0)], [(0, 1, 2), (2, 1, 0)], 'BalkenH', False)
for s in (-1, 1):
    ro = (s * .69, 0, 0); klotz('Balken', (0, 6.05, s * 2.35), (11.2, .3, 5.9), ro); klotz('Schnee', (0, 6.42, s * 2.32), (11.4, .62, 5.7), ro, .28); [ball('Schnee', (-5 + 1.12 * k, 4.35 + .06 * (k % 3), s * 4.75), (.72, .34, .4), 9, 6) for k in range(10)]
    [lathe('GlutE2', [(.11, 0), (0, -.55 - .3 * (k % 3))], (-4.8 + 1.05 * k, 4.15, 4.78), 5) for k in range(10)] if s > 0 else None
for x in (-2.9, 2.9): klotz('GlutF', (x, 3.35, 3.5), (1.5, 1.5, .3), None, .04); klotz('Balken', (x, 3.35, 3.72), (.12, 1.5, .1), None, .02); klotz('Balken', (x, 3.35, 3.72), (1.5, .12, .1), None, .02); [klotz('Rot', (x + s * 1.12, 3.35, 3.62), (.62, 1.65, .12), None, .04) for s in (-1, 1)]; klotz('Schnee', (x, 2.5, 3.9), (1.9, .3, .5), None, .12)
klotz('RotD', (0, 2.75, 3.6), (1.6, 2.9, .3)); ball('Gold', (.5, 2.7, 3.82), (.1,) * 3, 6, 5); torus('NadelH', (0, 3.35, 3.85), .48, .13, (pi / 2, 0, 0), 14, 6); ball('Rot', (0, 2.92, 3.98), (.14,) * 3, 6, 5); klotz('Stein', (2.6, 7.3, -1.4), (1.3, 3.2, 1.3), None, .1); klotz('Schnee', (2.6, 9.0, -1.4), (1.6, .45, 1.6), None, .2); klotz('Stein', (0, .5, 4.4), (2.6, .5, 1.6), None, .1); [ball('Schnee', (x, .1, z), (q, q * .42, q * .8), 11, 6) for x, z, q in ((-4.6, 4.2, 2.0), (4.8, 4.0, 1.8), (-5.2, -2, 2.2), (5.2, -2.4, 2.2))]; finish('ES_Huette')
# ---- Laterne mit Schneehaube, Eiskristalle
lathe('Eisen', [(0, 0), (.4, 0), (.34, .45), (.14, .75), (.12, 3.7), (.34, 3.9), (0, 3.9)], (0, 0, 0), 9); klotz('GlutF', (0, 4.35, 0), (.56, .8, .56), None, .05); [tube('Eisen', [(sx * .34, 3.9, sz * .34), (sx * .34, 4.8, sz * .34)], .045, 5, 1) for sx in (-1, 1) for sz in (-1, 1)]; lathe('Eisen', [(.56, 0), (0, .5)], (0, 4.78, 0), 8); lathe('Schnee', [(.6, .02), (.52, .24), (.2, .54), (0, .6)], (0, 4.8, 0), 9); ball('Schnee', (0, 0, 0), (.75, .24, .75), 10, 5); torus('Rot', (0, 3.2, 0), .16, .09, None, 10, 5); finish('ES_Laterne')
def kristall(c, h, w, neig, a, m): # Sechskant mit Spitze
    P = lambda x, y, z: Vector(c) + rot((x, y, z), (sin(a) * neig, a, cos(a) * neig)); b = [(cos(pi * k / 3), sin(pi * k / 3)) for k in range(6)]; V = [P(x * w * .82, -.3, z * w * .82) for x, z in b] + [P(x * w, h * .68, z * w) for x, z in b] + [P(0, h, 0)]; mesh(V, [(k, 6 + k, 6 + (k + 1) % 6, (k + 1) % 6) for k in range(6)] + [(6 + k, 12, 6 + (k + 1) % 6) for k in range(6)], m, False)
r = random.Random(3); kristall((0, 0, 0), 5.2, .95, .06, 1, 'GlutE'); [kristall((cos(a) * 1.25, 0, sin(a) * 1.05), r.uniform(1.8, 3.6), r.uniform(.42, .68), r.uniform(.22, .5), -a + pi / 2, 'GlutE2' if k % 2 else 'GlutE') for k, a in enumerate([2 * pi * k / 7 for k in range(7)])]; ball('Schnee', (0, -.1, 0), (2.7, .55, 2.3), 14, 6); finish('ES_Kristall')
# ---- Riesen-Eisstock (Durchmesser 4.2): Stahlring, Holzglocke, geschwungener Stiel
lathe('Stahl', [(0, 0), (2.0, 0), (2.12, .14), (2.12, .5), (1.95, .62)], (0, 0, 0), KK(34)); lathe('Rot', [(1.98, .5), (1.9, .95), (1.5, 1.32), (.75, 1.55), (.42, 1.95), (.36, 2.2)], (0, 0, 0), KK(30)); torus('Gold', (0, .98, 0), 1.86, .1, None, KK(34), 6); torus('Gold', (0, 1.62, 0), .66, .09, None, KK(22), 6)
tube('BalkenH', [(0, 2.0, 0), (0, 3.2, 0), (.12, 4.2, 0), (.62, 4.85, 0), (1.35, 4.95, 0)], [.3, .27, .28, .3, .3], 10, 6); [torus('Balken', (0, y, 0), .31, .06, None, 12, 5) for y in (2.4, 2.8, 3.2)]; ball('Balken', (1.45, 4.95, 0), (.36,) * 3, 10, 7); finish('ES_Stock')
# ---- Eisbaer auf Schlittschuhen: Bommelmuetze, Schal; Arme ausgebreitet
ball('Fell', (0, 2.5, 0), (1.15, 1.45, 1.0), 18, 13); ball('Weiss', (0, 2.3, .38), (.82, 1.05, .72), 14, 10); ball('Fell', (0, 4.35, .1), (.92, .82, .84), 18, 13); ball('FellS', (0, 4.12, .82), (.44, .34, .42), 12, 8); ball('Schwarz', (0, 4.26, 1.2), (.17, .13, .1), 8, 6)
for s in (-1, 1):
    ball('Schwarz', (s * .34, 4.55, .82), (.11, .14, .08), 8, 6); ball('Weiss', (s * .31, 4.60, .89), (.035,) * 3, 5, 4); ball('Rosa', (s * .56, 4.22, .72), (.15, .1, .08), 7, 5); ball('Fell', (s * .72, 5.0, 0), (.27, .27, .18), 9, 7); tube('Fell', [(s * .85, 3.2, 0), (s * 1.6, 3.15, .15), (s * 2.25, 3.5, .25)], [.42, .36, .3], 10, 5); ball('Rot', (s * 2.4, 3.6, .28), (.36,) * 3, 10, 7)
    tube('Fell', [(s * .5, 1.6, 0), (s * .58, .75, .05)], [.5, .42], 10, 3); ball('Blau', (s * .58, .52, .16), (.4, .3, .62), 11, 8); klotz('Stahl', (s * .58, .1, .16), (.07, .2, 1.5), None, .03); [klotz('Stahl', (s * .58, .24, .16 + z), (.09, .16, .09), None, .02) for z in (-.35, .35)]
lathe('Rot', [(.95, 0), (.98, .26), (.84, .62), (.45, .95), (0, 1.02)], (0, 4.72, 0), 20, ro=(-.12, 0, 0)); torus('Weiss', (0, 4.78, 0), .94, .16, (-.12, 0, 0), 20, 7); ball('Weiss', (0, 5.86, -.12), (.3,) * 3, 10, 7); torus('Rot', (0, 3.62, .05), .72, .22, (.1, 0, 0), 20, 8); tube('Rot', [(.4, 3.55, .7), (.62, 2.9, 1.0), (.55, 2.2, 1.05)], [.2, .19, .17], 7, 4); ball('FellS', (0, 2.1, -1.0), (.26,) * 3, 8, 6); finish('ES_Baer')
# ---- Schneeball Radius 1 mit Brocken
r = random.Random(8); N1, M1 = KK(18), KK(12); V1 = [(0, 1, 0)] + [(cos(2 * pi * j / N1) * sin(pi * i / M1) * w, cos(pi * i / M1) * w, sin(2 * pi * j / N1) * sin(pi * i / M1) * w) for i in range(1, M1) for j in range(N1) for w in (r.uniform(.9, 1.05),)] + [(0, -1, 0)]
mesh(V1, [(0, 1 + (j + 1) % N1, 1 + j) for j in range(N1)] + [(1 + i * N1 + j, 1 + i * N1 + (j + 1) % N1, 1 + (i + 1) * N1 + (j + 1) % N1, 1 + (i + 1) * N1 + j) for i in range(M1 - 2) for j in range(N1)] + [(len(V1) - 1, 1 + (M1 - 2) * N1 + j, 1 + (M1 - 2) * N1 + (j + 1) % N1) for j in range(N1)], 'Schnee', True)
for k in range(9): a, b = r.uniform(0, 6.28), r.uniform(-1.2, 1.2); ball('SchneeS' if k % 3 == 0 else 'Schnee', (cos(a) * cos(b) * .9, sin(b) * .9, sin(a) * cos(b) * .9), (.24, .2, .24), 7, 5)
finish('ES_Ball'); export('eis.glb')
