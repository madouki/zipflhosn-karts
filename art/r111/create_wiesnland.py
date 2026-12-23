"""Zipflhosn Karts R111: Wiesnland (offene Welt) - Traktor mit Heuwagen, Schafe, Windmuehle, Almhuette, Eiche, Heuballen, Wegweiser, Zaun, Blumen,
Rallye-Tor und Berge fuer den Horizont. Eigene Entwuerfe. y oben, Fahrzeuge schauen nach +z. Aufruf: python3 art/r111/create_wiesnland.py [Ziel] [Rundung]"""
import os, sys, math, random
H9 = os.path.dirname(os.path.abspath(__file__)); s9 = open(os.path.join(H9, '../r108/create_spuk.py')).read(); __file__ = os.path.join(H9, '../r108/create_spuk.py'); exec(s9[:s9.index('# ---- Ballvilla')])
mat('Lack', (.06, .34, .16), .35, .1); mat('LackR', (.72, .07, .05), .35, .1); mat('Creme', (.93, .84, .62), .55); mat('Reifen', (.045, .045, .055), .85); mat('Metall', (.46, .49, .54), .4, .6); mat('HolzW', (.46, .26, .12), .8); mat('HolzWH', (.66, .42, .21), .8)
mat('Heu', (.90, .66, .20), .95); mat('HeuD', (.70, .47, .11), .95); mat('Wolle', (.95, .93, .86), .95); mat('Fell', (.10, .085, .10), .8); mat('Weiss', (.96, .95, .92), .6); mat('Putz', (.93, .87, .74), .85); mat('Ziegel', (.70, .20, .10), .75); mat('Stein', (.47, .47, .52), .9); mat('SteinH', (.63, .63, .68), .9)
mat('Schnee', (.95, .97, 1.0), .7); mat('Fels', (.40, .43, .55), .95); mat('FelsH', (.53, .56, .68), .95); mat('Alm', (.22, .50, .24), .95); mat('Laub', (.17, .47, .13), .9); mat('LaubH', (.32, .62, .18), .9); mat('Stamm', (.33, .19, .10), .9); mat('Blau', (.05, .25, .68), .5)
mat('Haut2', (.92, .62, .44), .6); mat('Glas2', (.35, .62, .80), .15); mat('BlR', (.90, .12, .16), .7); mat('BlG', (1, .78, .12), .7); mat('BlB', (.30, .34, .92), .7); mat('Halm', (.22, .55, .14), .9)
klotz = lambda m, c, s, ro=None, b=.1: box(m, c, s, ro, b)
def reif(x, y, z, R, w, nab='LackR', st=14):
    lathe('Reifen', [(R * .56, -w), (R * .92, -w), (R, -w * .6), (R, w * .6), (R * .92, w), (R * .56, w), (R * .56, -w)], (x, y, z), 22, ro=(0, 0, pi / 2)); s = 1 if x > 0 else -1
    lathe(nab, [(R * .6, -w * .5), (R * .6, w * .55), (R * .42, w * .3), (R * .2, w * .75), (0, w * .8)], (x, y, z), 18, ro=(0, 0, -s * pi / 2))
    for k in range(st): a = 2 * pi * k / st; klotz('Reifen', (x, y + cos(a) * R, z + sin(a) * R), (w * 1.9, R * .1, R * .16), (a, 0, 0), .03)
# ---- Traktor: rundliche Haube, grosse Hinterraeder, Bauer mit Hut
klotz('Lack', (0, 1.55, 1.15), (1.15, 1.05, 2.3), None, .36); klotz('Creme', (0, 1.52, 2.28), (.86, .82, .14), None, .06); [klotz('Metall', (0, 1.24 + k * .19, 2.36), (.7, .06, .06), None, .02) for k in range(4)]; klotz('Metall', (0, .92, .9), (.8, .5, 2.6), None, .1); klotz('Creme', (0, 1.72, 1.15), (1.19, .1, 2.0), None, .04)
for s in (-1, 1):
    lathe('Creme', [(0, -.1), (.22, -.06), (.24, .1), (.2, .14), (0, .16)], (s * .66, 1.9, 2.05), 16, ro=(pi / 2, 0, 0)); reif(s * 1.12, 1.15, -.75, 1.15, .32); reif(s * .92, .66, 1.75, .64, .2, 'LackR', 10)
    P = [(cos(a) * 1.38, sin(a) * 1.38) for a in [pi * (.1 + .8 * i / 10) for i in range(11)]]; mesh([(s * x, 1.15 + y, -.75 + z) for x in (.72, 1.5) for z, y in P], [(i, i + 1, i + 12, i + 11) for i in range(10)], 'Lack', True); tube('Lack', [(s * 1.5, 1.15 + y, -.75 + z) for z, y in P], .07, 6, 1)
tube('Metall', [(.32, 2.0, 1.5), (.32, 3.2, 1.5), (.32, 3.4, 1.38)], [.09, .09, .12], 9, 3); klotz('HolzW', (0, 1.75, -.75), (.85, .16, .75), None, .07); klotz('HolzW', (0, 2.1, -1.12), (.85, .6, .14), (.15, 0, 0), .06); tube('Metall', [(0, 1.9, .1), (0, 2.25, -.12)], .05, 6, 1); torus('Reifen', (0, 2.28, -.14), .27, .045, (-.9, 0, 0), 18, 6)
lathe('Blau', [(0, 0), (.38, .03), (.42, .3), (.33, .7), (0, .78)], (0, 1.85, -.72), 18); ball('Haut2', (0, 2.92, -.68), (.31, .33, .3), 16, 11); ball('Haut2', (0, 2.88, -.36), (.09, .08, .1), 8, 6); lathe('Lack', [(.48, 0), (.5, .05), (.3, .09), (.25, .34), (.1, .4), (0, .38)], (0, 3.12, -.7), 18); torus('LackR', (0, 3.22, -.7), .29, .035, None, 18, 5)
[ball('Fell', (s * .12, 2.99, -.41), (.04, .055, .03), 7, 5) for s in (-1, 1)]; [ball('HolzW', (s * .1, 2.79, -.39), (.12, .06, .07), 8, 5, (0, 0, -s * .3)) for s in (-1, 1)]; [tube('Blau', [(s * .36, 2.45, -.68), (s * .44, 2.2, -.45), (s * .2, 2.3, -.18)], [.12, .1, .08], 8, 4) for s in (-1, 1)]; finish('OL_Traktor')
# ---- Heuwagen: Leiterwagen, Heu als weiches Polster (darueber huepft man)
klotz('HolzW', (0, .98, 0), (2.1, .22, 4.4), None, .06); tube('Metall', [(0, .8, 2.1), (0, .85, 3.5)], .08, 7, 1)
for s in (-1, 1):
    [reif(s * 1.08, .62, z, .6, .15, 'Creme', 0) for z in (-1.35, 1.35)]; [tube('HolzWH', [(s * 1.05, 1.05, z), (s * 1.35, 2.1, z * 1.03)], .07, 6, 1) for z in (-2.0, -1.2, -.4, .4, 1.2, 2.0)]; [tube('HolzWH', [(s * (1.12 + k * .16), 1.32 + k * .55, -2.25), (s * (1.12 + k * .16), 1.32 + k * .55, 2.25)], .08, 6, 1) for k in (0, 1)]
fh = lambda x, y, z: (x * (1 + .05 * sin(z * 9 + y * 7)), y * (1 + .05 * sin(x * 8 + z * 5)), z * (1 + .03 * sin(y * 11)))
ball('Heu', (0, 1.85, 0), (1.32, 1.05, 2.3), 26, 15, fn=fh); [tube('HeuD', [(x, 2.0 + .75 * (1 - abs(x)), z), (x * 1.5 + .1, 2.35 + .3 * (1 - abs(x)), z + .4)], [.05, .01], 4, 1) for x, z in ((.5, .3), (-.6, -.7), (.2, -1.4), (-.3, 1.2), (.8, 1.1), (-.9, .5))]; finish('OL_Wagen')
# ---- Schaf
random.seed(4); [ball('Wolle', (cos(a) * .36 * e, .92 + y, sin(a) * .58 * e), r, 16, 11) for a, y, r, e in [(k * 1.05, .0, .4, 1) for k in range(6)] + [(k * 1.26 + .5, .34, .34, .7) for k in range(5)] + [(0, .1, .55, 0)]]
ball('Fell', (0, 1.32, .92), (.22, .27, .3), 14, 10); ball('Wolle', (0, 1.56, .8), (.25, .17, .22), 10, 7); [ball('Fell', (s * .3, 1.36, .82), (.17, .07, .1), 8, 6, (0, 0, -s * .35)) for s in (-1, 1)]; [ball('Weiss', (s * .13, 1.4, 1.12), .065, 8, 6) for s in (-1, 1)]; [ball('Fell', (s * .13, 1.4, 1.175), .032, 6, 4) for s in (-1, 1)]
[tube('Fell', [(s * .25, .62, z), (s * .25, 0, z)], [.09, .075], 7, 1) for s in (-1, 1) for z in (-.42, .4)]; finish('OL_Schaf')
# ---- Windmuehle (Turm) und Fluegel (Ursprung Nabe, drehen um z)
lathe('Stein', [(3.7, -1), (3.6, .9), (3.4, 1.2)], (0, 0, 0), 24); lathe('Putz', [(3.35, 1.1), (2.9, 5), (2.35, 10.2), (2.5, 10.5)], (0, 0, 0), 28); lathe('HolzW', [(3.0, 5.6), (4.3, 5.6), (4.3, 5.85), (2.8, 5.85)], (0, 0, 0), 24); [tube('HolzWH', [(cos(a) * 4.15, 5.8, sin(a) * 4.15), (cos(a) * 4.15, 6.8, sin(a) * 4.15)], .08, 6, 1) for a in [2 * pi * k / 16 for k in range(16)]]; torus('HolzWH', (0, 6.8, 0), 4.15, .09, None, 32, 6)
[tube('HolzW', [(cos(a) * 3.0, 4.2, sin(a) * 3.0), (cos(a) * 4.1, 5.6, sin(a) * 4.1)], .11, 6, 1) for a in [2 * pi * k / 8 for k in range(8)]]; lathe('Ziegel', [(2.95, 10.3), (2.85, 10.7), (2.2, 12.2), (1.1, 13.4), (0, 13.9)], (0, 0, 0), 26); torus('HolzWH', (0, 10.4, 0), 2.85, .16, None, 28, 6); lathe('BlG', [(0, -.1), (.3, .2), (.1, .5), (.1, 1), (0, 1.1)], (0, 13.8, 0), 12)
klotz('HolzW', (0, 2.2, 3.05), (1.7, 2.7, .5), (-.09, 0, 0), .12); klotz('HolzWH', (0, 2.15, 3.28), (1.3, 2.3, .2), (-.09, 0, 0), .05); [(klotz('HolzWH', (0, y, z), (1.25, 1.35, .3), (-.1, 0, 0), .06), klotz('Glas2', (0, y, z + .13), (.9, 1.0, .12), (-.1, 0, 0), .03), klotz('Weiss', (0, y, z + .2), (.1, 1.0, .06), (-.1, 0, 0), .01), klotz('Weiss', (0, y, z + .2), (.9, .1, .06), (-.1, 0, 0), .01)) for y, z in ((8.2, 2.52),)]
tube('HolzW', [(0, 11.4, 1.5), (0, 11.4, 3.6)], .32, 10, 1); finish('OL_Muehle')
lathe('BlR', [(0, -.4), (.55, -.35), (.55, .3), (.25, .6), (0, .65)], (0, 0, 0), 16, ro=(pi / 2, 0, 0))
for k in range(4):
    a = k * pi / 2 + .3; RR = lambda x, y, z: rot((x, y, z), (0, 0, a)); tube('HolzW', [RR(0, 0, 0), RR(0, 7.4, 0)], [.17, .1], 7, 1); mesh([RR(x, y, z) for x, y, z in ((.12, 1.5, .02), (1.75, 1.7, .22), (1.75, 7.2, .22), (.12, 7.2, .02))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'Weiss' if k % 2 else 'Creme', False)
    [tube('HolzWH', [RR(0, y, .06), RR(1.8, y, .26)], .05, 5, 1) for y in (1.7, 2.8, 3.9, 5.0, 6.1, 7.2)]; tube('HolzWH', [RR(1.75, 1.7, .26), RR(1.75, 7.2, .26)], .055, 5, 1)
finish('OL_Fluegel')
# ---- Almhuette
klotz('Stein', (0, .5, 0), (6.4, 1.8, 5.4), None, .15); [klotz('HolzW' if k % 2 else 'HolzWH', (0, 1.62 + k * .42, 0), (6.0, .42, 5.0), None, .1) for k in range(5)]; mesh([(x, y, z) for z in (-2.5, 2.5) for x, y in ((-3, 3.6), (3, 3.6), (0, 5.6))], [(2, 1, 0), (3, 4, 5)], 'HolzWH', False)
for s in (-1, 1): klotz('HolzW', (s * 1.95, 4.55, 0), (4.8, .26, 6.8), (0, 0, -s * .588), .08); [klotz('Stein', (s * (1 + k * 1.15), 5.35 - k * .77, z), (.6, .35, .55), (0, k, -s * .588), .14) for k in (0, 1, 2) for z in (-2.3, 0, 2.3)]
klotz('HolzW', (-1.4, 2.1, 2.5), (1.3, 2.2, .24), None, .05); klotz('Weiss', (1.3, 2.5, 2.52), (1.5, 1.2, .16), None, .04); klotz('Glas2', (1.3, 2.5, 2.6), (1.25, .95, .1), None, .02); klotz('Weiss', (1.3, 2.5, 2.67), (.09, .95, .05), None, .01); [klotz('Lack', (1.3 + s * 1.05, 2.5, 2.56), (.5, 1.25, .12), None, .04) for s in (-1, 1)]
klotz('HolzW', (1.3, 1.75, 2.72), (1.8, .28, .36), None, .05); [ball('BlR' if k % 2 else 'BlG', (.55 + k * .3, 2.0, 2.76), .19, 8, 6) for k in range(6)]; klotz('Stein', (1.7, 5.7, -1), (.85, 1.8, .85), None, .1); klotz('HolzWH', (1.4, .95, 3.35), (2.6, .14, .6), None, .04); [klotz('HolzW', (1.4 + s, .4, 3.35), (.16, 1.0, .5), None, .03) for s in (-1, 1)]; finish('OL_Huette')
# ---- Eiche
tube('Stamm', [(0, -.5, 0), (.1, 2.2, 0), (-.1, 4.6, .1)], [.85, .55, .45], 11, 4); [tube('Stamm', [(cos(a) * .4, .5, sin(a) * .4), (cos(a) * 1.4, -.25, sin(a) * 1.4)], [.36, .12], 6, 1) for a in (.3, 1.6, 2.9, 4.4)]; [tube('Stamm', [(0, 3.6, 0), p], [.3, .14], 7, 1) for p in ((2, 5.6, .4), (-1.9, 5.8, -.6), (.2, 6, 1.9))]
fl = lambda x, y, z: (x * (1 + .07 * sin(z * 5 + y * 6)), y * (1 + .07 * sin(x * 6)), z * (1 + .07 * sin(x * 5 + y * 4)))
[ball(m, c, (r, r * .82, r), 17, 11, fn=fl) for m, c, r in (('Laub', (2.1, 5.9, .5), 1.95), ('Laub', (-2.0, 6.0, -.6), 2.0), ('LaubH', (.2, 6.3, 2.0), 1.9), ('Laub', (.3, 6.1, -2.0), 1.9), ('LaubH', (0, 7.9, 0), 2.4), ('LaubH', (1.4, 7.4, -1), 1.6), ('Laub', (-1.3, 7.6, 1.1), 1.6))]; finish('OL_Eiche')
# ---- Heuballen, Zaun (4 m), Wegweiser, Blumen
lathe('Heu', [(0, -.8), (.98, -.8), (1.05, -.7), (1.05, .7), (.98, .8), (0, .8)], (0, 1.0, 0), 26, ro=(0, 0, pi / 2)); [torus('HeuD', (s * .81, 1.0, 0), r, .045, (0, 0, pi / 2), 22, 5) for s in (-1, 1) for r in (.28, .55, .82)]; [torus('Weiss', (x, 1.0, 0), 1.055, .03, (0, 0, pi / 2), 26, 5) for x in (-.4, .4)]; finish('OL_Ballen')
for x in (-2, 0): klotz('HolzW', (x, .6, 0), (.22, 1.5, .22), (0, .1 * x, .03 * (x + 1)), .06)
[tube('HolzWH', [(-2.05, y, .14), (0, y + .05, .15), (2.05, y - .03, .14)], .085, 7, 3) for y in (.55, 1.05)]; finish('OL_Zaun')
tube('HolzW', [(0, -.4, 0), (0, 4.5, 0)], [.17, .13], 9, 1); lathe('LackR', [(.2, 0), (.24, .1), (0, .4)], (0, 4.45, 0), 10)
for y, a, m in ((3.95, .25, 'BlG'), (3.2, 2.5, 'Weiss'), (2.45, -1.0, 'BlG')): P = [(-.5, -.3), (1.9, -.3), (2.35, 0), (1.9, .3), (-.5, .3)]; v = [rot((x, q, z), (0, a, 0)) for z in (.1, .24) for x, q in P]; mesh([(p[0], p[1] + y, p[2]) for p in v], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], m, False)
finish('OL_Weiser'); random.seed(9)
for k in range(11): a, r = random.random() * 6.3, random.random() ** .5 * 1.1; x, z, h = cos(a) * r, sin(a) * r, .45 + random.random() * .35; tube('Halm', [(x, -.1, z), (x * 1.08, h, z * 1.08)], [.05, .03], 4, 1); ball(('BlR', 'BlG', 'BlB', 'Weiss')[k % 4], (x * 1.08, h + .05, z * 1.08), (.17, .09, .17), 7, 4)
finish('OL_Blumen')
# ---- Rallye-Tor: zwei Stangen, Blumengirlande, Wimpel (Weite 13 m)
for s in (-1, 1): lathe('Weiss', [(.28, -.5), (.24, 5.8), (0, 5.9)], (s * 6.5, 0, 0), 12); [torus('Blau', (s * 6.5, .5 + k * .95, 0), .27, .11, None, 14, 6) for k in range(6)]; ball('BlG', (s * 6.5, 6.15, 0), .42, 14, 10); klotz('Heu', (s * 6.5, .35, 0), (1.7, .9, 1.2), None, .12)
GL = [(x, 5.55 - 1.0 * (1 - (x / 6.5) ** 2), 0) for x in [-6.5 + 13 * i / 26 for i in range(27)]]; tube('Laub', GL, .19, 7, 1); [ball(('BlR', 'BlG', 'Weiss')[i % 3], (p[0], p[1] - .06, .16 * (1 if i % 2 else -1)), .24, 8, 6) for i, p in enumerate(GL[1:-1])]; [mesh([(p[0] - .42, p[1] - .15, 0), (p[0] + .42, p[1] - .15, 0), (p[0], p[1] - 1.15, 0)], [(0, 1, 2), (2, 1, 0)], 'Blau' if i % 2 else 'Weiss', False) for i, p in enumerate(GL[2:-2:2])]; finish('OL_Tor')
# ---- Berg: gefaltete Flanken, Almwiese unten, Fels, Schneekappe (Grund r 95, Hoehe 105)
def berg(nm, seed, zwei):
    N, K = 60, 18; ph = seed * 1.7; HB = 105; idx = {'Alm': [], 'Fels': [], 'FelsH': [], 'Schnee': []}; v = []
    for i in range(K + 1):
        t = i / K
        for j in range(N): a = 2 * pi * j / N; f = 1 + (.17 * sin(a * 3 + ph) + .11 * sin(a * 7 + ph * 2 + t * 2) + .06 * sin(a * 15 + ph)) * (1 - t * .5); R = (95 * (1 - t) ** 1.12 + 4.5 * (1 if i < K else 0)) * f; v.append((cos(a) * R + (zwei * 26 * t), HB * t ** .92 + (9 * sin(a * 3 + ph + 1.2) + 5 * sin(a * 7 + ph * 2)) * t * (1.05 - t) * 2.2, sin(a) * R))
    for i in range(K):
        for j in range(N): t = (i + .5) / K; s = .60 + .09 * sin(j * .9 + seed) + .05 * sin(j * 2.3); al = .30 + .06 * sin(j * .7 + seed) + .03 * sin(j * 1.9); m = 'Schnee' if t > s else 'Alm' if t < al else 'FelsH' if sin(2 * pi * j / N * 7 + ph * 2 + t * 2.4 + .8) > .1 else 'Fels'; idx[m].append((i * N + j, (i + 1) * N + j, (i + 1) * N + (j + 1) % N, i * N + (j + 1) % N))
    for m, f in idx.items(): mesh(v, f, m, False)
berg('a', 1, 0); finish('OL_Berg0'); berg('b', 3.1, 1); finish('OL_Berg1'); export('wiesnland.glb')
