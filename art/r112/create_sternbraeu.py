"""Zipflhosn Karts R112: Sternenbraeu (Bierstrasse) - Sudkessel zum Durchfahren, Prost-Tor, Zapfhaehne, Masskrug-Monde, Hopfenplaneten, Brezn-Ringplanet,
Gersten-Inseln auf Schaumwolken, Sternlaternen. Eigene Entwuerfe. y oben, +z zur Strasse. Aufruf: python3 art/r112/create_sternbraeu.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); s9 = open(os.path.join(H9, '../r108/create_spuk.py')).read(); __file__ = os.path.join(H9, '../r108/create_spuk.py'); exec(s9[:s9.index('# ---- Ballvilla')])
mat('Kupfer', (.86, .36, .15), .28, .75); mat('KupferD', (.52, .19, .08), .4, .7); mat('Messing', (.95, .66, .20), .25, .75); mat('Holz', (.44, .23, .10), .75); mat('HolzH', (.64, .38, .17), .75); mat('Eisen', (.25, .26, .34), .45, .6); mat('Schaum', (1, .955, .86), .8, 0, (.55, .42, .26), .35)
mat('SchaumD', (.98, .82, .62), .85, 0, (.5, .28, .12), .3); mat('Porzellan', (.95, .95, .98), .25); mat('BlauP', (.05, .25, .72), .3); mat('Glas3', (.80, .90, 1.0), .12, 0, (.25, .32, .4), .3); mat('Hopf', (.36, .64, .16), .7, 0, (.10, .22, .02), .4); mat('HopfH', (.62, .84, .28), .7, 0, (.20, .34, .04), .5); mat('Blatt', (.13, .42, .16), .8)
mat('Teig', (.66, .29, .08), .5); mat('Salz', (1, .98, .94), .5); mat('Gerste', (.95, .68, .22), .8, 0, (.35, .18, .02), .3); mat('Halm', (.66, .60, .22), .85); mat('Erde', (.40, .22, .20), .9); mat('Band1', (.96, .58, .16), .6, 0, (.4, .17, .02), .5); mat('Band2', (.80, .36, .12), .6, 0, (.3, .09, .02), .5)
mat('GlutBier', (.95, .38, .02), .25, 0, (1, .30, .01), .42); mat('GlutStern', (1, .82, .36), .3, 0, (1, .68, .2), 1.5); mat('GlutFen', (1, .70, .30), .4, 0, (1, .50, .12), 1.1)
klotz = lambda m, c, s, ro=None, b=.1: box(m, c, s, ro, b)
def puff(o, R, n, seed, flach=.62, m='Schaum'):
    r = random.Random(seed); ball(m, o, (R * .72, R * .72 * flach, R * .72), 18, 12)
    for k in range(n): a = 2 * pi * k / n + r.uniform(-.2, .2); q = R * r.uniform(.34, .48); ball('SchaumD' if k % 4 == 3 else m, Vector(o) + Vector((cos(a) * R * .62, r.uniform(-.12, .10) * R, sin(a) * R * .62)), (q, q * .85, q), 14, 9)
def krug(o, g, V=None, henkel=1, voll=True): # Masskrug: Hoehe 2.6*g, Radius 1*g, Augen im Glas
    P = V or (lambda x, y, z: Vector(o) + Vector((x, y, z)) * g); lathe('Glas3', [(0, 0), (1.08 * g, 0), (1.12 * g, .12 * g), (1.0 * g, .28 * g)], P(0, 0, 0), 28); lathe('GlutBier', [(1.0 * g, .22 * g), (.985 * g, 2.1 * g), (0, 2.12 * g)], P(0, 0, 0), 28)
    for k in range(10):
        a = 2 * pi * (k + .5) / 10; tube('Glas3', [P(cos(a) * 1.0, .25, sin(a) * 1.0), P(cos(a) * .99, 2.3, sin(a) * .99)], .075 * g, 6, 1)
    [torus('Glas3', P(0, y, 0), 1.0 * g, .075 * g, None, 28, 6) for y in (.3, 1.2, 2.3)]
    r = random.Random(3); ball('Schaum', P(0, 2.32, 0), (1.05 * g, .42 * g, 1.05 * g), 22, 12); [ball('Schaum', P(cos(a) * .72, 2.5 + r.uniform(-.05, .14), sin(a) * .72), .42 * g, 13, 9) for a in [2 * pi * k / 7 for k in range(7)]]; ball('Schaum', P(.1, 2.75, 0), .5 * g, 14, 10)
    [ball('Schaum', P(cos(a) * 1.0, 2.05 - q * .35, sin(a) * 1.0), (.2 * g, (.34 + q * .3) * g, .2 * g), 10, 8) for a, q in ((.5, .6), (2.4, 1), (4.0, .4), (5.3, .9))]
    tube('Glas3', [P(henkel * .95, 2.0, 0), P(henkel * 1.6, 2.02, 0), P(henkel * 1.85, 1.6, 0), P(henkel * 1.82, .95, 0), P(henkel * 1.5, .55, 0), P(henkel * .98, .55, 0)], .16 * g, 10, 12)
krug((0, 0, 0), 1.0); finish('SB_Krug')
# ---- Hopfenplanet: Doldenschuppen in Reihen
for i in range(9):
    t = i / 8; R = .98 * sin(pi * (.12 + .80 * t)) ** .8; y = 1.15 - 2.3 * t; n = max(4, int(10 * R + 1))
    for k in range(n): a = 2 * pi * (k + .5 * (i % 2)) / n; ball('HopfH' if (i + k) % 3 == 0 else 'Hopf', (cos(a) * R * .86, y, sin(a) * R * .86), (.36, .42, .16), 10, 7, (.35, pi / 2 - a, 0), fn=lambda x, yy, z: (x * (1 if yy > 0 else max(.15, 1 + yy * 1.0)), yy, z))
ball('Hopf', (0, 0, 0), (.82, 1.15, .82), 16, 11); tube('Blatt', [(0, 1.1, 0), (.05, 1.6, 0), (.3, 1.95, .1)], .07, 7, 4)
for a in (0.4, 2.5, 4.6): mesh([rot(p, (0, a, 0)) for p in ((0, 1.35, 0), (.55, 1.62, .34), (1.25, 1.28, 0), (.55, 1.62, -.34), (.62, 1.42, 0))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (4, 1, 0), (4, 2, 1), (4, 3, 2), (4, 0, 3)], 'Blatt', False)
finish('SB_Hopfen')
# ---- Ringplanet: Bernsteinbaender, Schaumkappe, Ring aus Laugenteig mit Salz
N, K = 40, 22; v = [(cos(2 * pi * j / N) * sin(pi * i / K), cos(pi * i / K), sin(2 * pi * j / N) * sin(pi * i / K)) for i in range(K + 1) for j in range(N)]
for q, m in ((0, 'Band1'), (1, 'Band2')): mesh(v, [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(K) for j in range(N) if ((i * 5 // 7) % 2 == q)], m, True)
lathe('Schaum', [(.62, .80), (.5, .95), (.25, 1.06), (0, 1.08)], (0, 0, 0), 26); [ball('Schaum', (cos(a) * .6, .80 - .07 * (k % 3), sin(a) * .6), .17 + .03 * (k % 2), 11, 8) for k, a in enumerate([2 * pi * k / 13 for k in range(13)])]
RG = lambda a: rot((cos(a) * 1.75, .06 * sin(a * 3), sin(a) * 1.75), (.38, 0, .22)); tube('Teig', [RG(2 * pi * k / 48) for k in range(49)], .17, 10, 1); [ball('Salz', RG(a) + rot((cos(a) * .06, .15, sin(a) * .06), (.38, 0, .22)), (.05, .035, .04), 6, 4) for a in [k * .37 for k in range(17)]]; finish('SB_Planet')
# ---- Sudkessel: Durchfahrt 23 m breit, 13 m hoch; Kupferglocke mit Schwanenhals, Bullaugen, Nieten
R0, NN, HH = 18.0, 72, 26; W0, HB = 11.7, 6.2; yy = lambda i: 15.0 * i / HH; hoch = lambda x: HB + 6.6 * math.sqrt(max(0, 1 - (x / W0) ** 2)) if abs(x) < W0 else -1
for r, m in ((R0, 'Kupfer'), (R0 - .5, 'GlutFen')):
    m = m if r == R0 else 'KupferD'; vv = [(sin(2 * pi * j / NN) * r, yy(i), cos(2 * pi * j / NN) * r) for i in range(HH + 1) for j in range(NN)]; fc = []
    for i in range(HH):
        for j in range(NN):
            a = 2 * pi * (j + .5) / NN
            if yy(i + .5) < hoch(sin(a) * R0): continue
            q = (i * NN + j, i * NN + (j + 1) % NN, (i + 1) * NN + (j + 1) % NN, (i + 1) * NN + j); fc.append(q if r == R0 else q[::-1])
    mesh(vv, fc, m, True)
for s in (-1, 1): # Torrahmen aus Messing folgt der Kesselwand
    B = [(x, hoch(x) if abs(x) < W0 else 0) for x in [-W0 * cos(pi * k / 24) for k in range(25)]]; B[0] = (-W0, HB); B[-1] = (W0, HB); B = [(-W0, -.4)] + B + [(W0, -.4)]; tube('Messing', [(x, y, s * math.sqrt(R0 * R0 - x * x)) for x, y in B], .62, 9, 1); [ball('Porzellan', (x * 1.0, y, s * (math.sqrt(R0 * R0 - x * x) + .55)), .24, 8, 6) for x, y in B[3:-3:3]]
lathe('Kupfer', [(18.0, 14.9), (18.6, 15.6), (18.2, 17.2), (15.6, 20.2), (11.0, 23.0), (7.0, 25.4), (4.6, 28.6), (3.4, 32.5), (3.0, 34.5)], (0, 0, 0), 48); lathe('KupferD', [(17.6, 15.0), (14.5, 19.6), (9, 22.2), (0, 23)], (0, 0, 0), 40)
[torus('Messing', (0, y, 0), r, w, None, 56, 7) for y, r, w in ((15.2, 18.45, .5), (20.3, 15.6, .34), (25.6, 6.95, .3), (32.4, 3.5, .3))]; [ball('Messing', (cos(a) * 18.75, 16.2, sin(a) * 18.75), .26, 7, 5) for a in [2 * pi * k / 40 for k in range(40)]]
tube('Kupfer', [(0, 34, 0), (.6, 38, 0), (4, 41, 0), (10, 40.5, 0), (15.5, 36, 0), (18.5, 28, 0), (19.6, 18, 0), (19.4, 6, 0)], [3.0, 2.7, 2.4, 2.1, 1.8, 1.6, 1.5, 1.5], 14, 24); [torus('Messing', p, r, .22, ro, 20, 6) for p, r, ro in (((19.55, 19, 0), 1.62, None), ((19.5, 9, 0), 1.6, None))]
for s in (-1, 1):
    for a in (-.5, 0, .5): x, z = s * cos(a) * R0, sin(a) * R0; ro = (pi / 2, 0, 0); torus('Messing', (x * 1.012, 8.4, z * 1.012), 1.75, .34, (pi / 2, pi / 2 - (a if s > 0 else pi - a), 0), 24, 8); ball('GlutFen', (x, 8.4, z), (.5, 1.65, 1.65), 16, 10, (0, -(a if s > 0 else pi - a), 0)); ball('GlutFen', (x * .97, 8.4, z * .97), (.5, 1.65, 1.65), 14, 9, (0, -(a if s > 0 else pi - a), 0))
    klotz('Holz', (s * 16.2, .9, 0), (6.5, 2.4, 20), None, .3); [lathe('HolzH', [(0, 0), (1.05, 0), (1.35, 1.2), (1.35, 1.6), (1.05, 2.8), (0, 2.8)], (s * 14.1, 2.1, z), 18) for z in (-7, 7)]; [torus('Eisen', (s * 14.1, 2.1 + y, z), 1.32, .07, None, 20, 5) for z in (-7, 7) for y in (.8, 2.0)]
for s in (-1, 1): puff((s * 17, -.6, 0), 8.5, 11, 5 + s, .42); puff((s * 15.5, -.5, 13.2 * s), 4.2, 8, 9, .5); puff((s * 15.5, -.5, -13.2 * s), 4.2, 8, 12, .5)
lathe('Porzellan', [(0, 0), (2.3, 0), (2.3, .35), (0, .4)], (0, 18.2, 17.6), 28, ro=(1.05, 0, 0)); torus('Messing', (0, 18.3, 17.75), 2.3, .28, (1.05, 0, 0), 28, 8); tube('LackR' if 'LackR' in globals().get('M', {}) else 'BlauP', [Vector((0, 18.3, 17.9)), Vector((1.1, 19.3, 17.5))], .14, 6, 1); finish('SB_Kessel')
# ---- Prost-Tor: Schaumsockel; die Kruege (SB_Krug) kippen im Spiel gegeneinander
for s in (-1, 1): puff((s * 15.5, -.8, 0), 5.2, 10, 20 + s, .55); lathe('Holz', [(2.3, 1), (2.7, 2.6), (2.7, 3.4), (2.3, 5), (0, 5)], (s * 15.5, 0, 0), 22); [torus('Messing', (s * 15.5, y, 0), r, .13, None, 26, 6) for y, r in ((1.7, 2.52), (4.3, 2.52))]
finish('SB_Tor')
# ---- Zapfanlage: zwei Fass-Pfosten, Kupferbalken; Hahn faehrt am Balken (eigenes Teil, Ursprung Auslauf)
for s in (-1, 1):
    puff((s * 12.6, -.6, 0), 3.2, 8, 30 + s, .55); [lathe('HolzH', [(0, 0), (1.15, 0), (1.5, 1.3), (1.5, 1.7), (1.15, 3), (0, 3)], (s * 12.6, y, 0), 20) for y in (.4, 3.4)]; [torus('Messing', (s * 12.6, y, 0), 1.44, .1, None, 24, 6) for y in (1.3, 2.5, 4.3, 5.5)]; tube('Kupfer', [(s * 12.6, 6.3, 0), (s * 12.6, 9.6, 0), (s * 11.6, 10.6, 0), (0, 10.9, 0)], .42, 10, 10); torus('Messing', (s * 12.6, 6.5, 0), .55, .16, None, 16, 6)
    krug((s * 12.6, 6.4, 1.6), .55)
finish('SB_Zapf'); klotz('Messing', (0, 2.0, 0), (1.5, .9, 1.3), None, .25); tube('Messing', [(0, 1.7, 0), (0, 1.1, 0), (0, .5, 0), (0, 0, 0)], [.5, .42, .36, .42], 12, 4); lathe('Porzellan', [(.16, 0), (.2, .4), (.34, 1.3), (.3, 1.7), (0, 1.85)], (0, 2.4, 0), 14); [torus('BlauP', (0, y, 0), r, .06, None, 16, 5) for y, r in ((3.0, .26), (3.5, .34))]; ball('Messing', (0, 4.35, 0), .22, 10, 8); finish('SB_Hahn')
# ---- Schwebende Gersteninsel mit Sudhaeuschen
puff((0, -.5, 0), 8.2, 13, 41, .42); lathe('Erde', [(0, -7), (1.6, -5.4), (4.4, -2.6), (6.0, -.6)], (0, 0, 0), 14); lathe('Halm', [(6.0, 1.0), (4.0, 1.5), (0, 1.75)], (0, 0, 0), 24); random.seed(6)
def aehre(x, z, y, h, k): tube('Halm', [(x, y - .3, z), (x + k * .15, y + h, z + .1)], .045, 4, 1); ball('Gerste', (x + k * .17, y + h + .3, z + .1), (.13, .42, .13), 7, 6, (0, 0, -k * .3)); [tube('Gerste', [(x + k * .17, y + h + .5, z + .1), (x + k * .17 + d, y + h + 1.25, z + .1)], .018, 3, 1) for d in (-.12, .12)]
for k in range(64): a, r = random.random() * 6.28, 1.2 + 4.2 * random.random() ** .6; x, z = cos(a) * r, sin(a) * r; (None if x > 0 and abs(z) < 2.6 and x < 4.8 else aehre(x, z, 1.35, .9 + random.random() * .5, random.uniform(-1, 1)))
klotz('Porzellan', (2.6, 2.6, 0), (3, 2.4, 3.2), None, .12); mesh([(2.6 + x, y, z) for z in (-1.9, 1.9) for x, y in ((-2, 3.7), (2, 3.7), (0, 5.4))], [(0, 2, 5, 3), (2, 1, 4, 5), (0, 1, 2), (4, 3, 5), (0, 3, 4, 1)], 'Kupfer', False); klotz('GlutFen', (2.6, 2.7, 1.62), (.9, 1.1, .1), None, .03); klotz('GlutFen', (1.08, 2.7, 0), (.1, 1.0, .9), None, .03); lathe('Kupfer', [(.5, 0), (.45, 1.6), (.62, 1.8), (0, 1.9)], (3.5, 4.4, -.6), 12); finish('SB_Insel')
# ---- Sternlaterne auf Schaumtupfer, Schaumwolke
puff((0, -.3, 0), 1.5, 7, 50, .6); tube('Eisen', [(0, 0, 0), (0, 3.8, 0), (0, 4.7, .5), (0, 4.75, 1.2)], [.15, .12, .1, .09], 8, 4); S5 = [((.72 if k % 2 == 0 else .33) * sin(pi * k / 5), (.72 if k % 2 == 0 else .33) * cos(pi * k / 5)) for k in range(10)]; c = Vector((0, 3.95, 1.25))
mesh([c + Vector((x, y, 0)) for x, y in S5] + [c + Vector((0, 0, .3)), c - Vector((0, 0, .3))], [(k, 10, (k + 1) % 10) for k in range(10)] + [((k + 1) % 10, 11, k) for k in range(10)], 'GlutStern', False); tube('Messing', [(0, 4.75, 1.2), (0, 4.6, 1.25)], .05, 5, 1); finish('SB_Laterne')
puff((0, 0, 0), 1.0, 7, 61, .6); ball('Schaum', (.25, .38, .1), .42, 13, 9); ball('Schaum', (-.3, .32, -.12), .36, 13, 9); finish('SB_Wolke'); export('sternbraeu.glb')
