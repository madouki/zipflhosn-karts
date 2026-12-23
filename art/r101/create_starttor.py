"""Zipflhosn Karts R102: Festportal am Start - geschwungener, geschindelter Holzbogen auf gedrechselten Saeulen mit Blumenkraenzen, Zwiebelhauben, Alphoernern und grosser Brezn.
Eigener Entwurf. Pfosten ausserhalb der Fahrbahn (|x| 12,6). Material CapPaint (Dach, Hauben) wird je Strecke gefaerbt. Das Namensschild legt das Spiel in den Goldrahmen (gleicher Bogen: bow()).
Aufruf: python3 art/r101/create_starttor.py [Ziel] [Rundung]"""
import os, sys, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .75 * F; LOW = F < .8; rnd = random.Random(6)
reset(); mat('CapPaint', (.7, .05, .04), .4, .1); mat('Holz', (.40, .20, .085), .7); mat('HolzH', (.60, .36, .17), .7); mat('HolzD', (.15, .065, .028), .8); mat('Weiss', (.94, .91, .85), .6); mat('Blau', (.03, .16, .55), .5); mat('Gold', (1, .62, .12), .22, .9); mat('Teig', (.45, .17, .035), .3); mat('Laub', (.05, .24, .045), .9); mat('LaubH', (.12, .38, .07), .9); mat('Rot', (.85, .03, .05), .6); mat('Gelb', (1, .72, .06), .6); mat('Lampe', (1, .88, .55), .3, 0, (1, .70, .28), 2.2); mat('Stein', (.55, .51, .45), .95); mat('SteinH', (.70, .66, .58), .95)
X = 12.6; bow = lambda x: 1.75 * (1 - (x / X) ** 2)                                   # Bogenhoehe ueber den Saeulen
def flower(m, c, r, z=1):
    for k in range(5): a = k * math.tau / 5; ball(m, (c[0] + math.cos(a) * r * .62, c[1] + math.sin(a) * r * .62, c[2]), (r * .46, r * .46, r * .26), 7, 5)
    ball('Gelb' if m != 'Gelb' else 'Weiss', (c[0], c[1], c[2] + z * r * .18), r * .34, 7, 5)
for s in (-1, 1): # Saeule: Steinsockel, Fass, gedrechselter Schaft mit Rautenband, Kapitell, Zwiebelhaube
    lathe('Stein', [(0, 0), (1.55, 0), (1.55, .35), (1.40, .5), (0, .5)], (s * X, 0, 0), 8); lathe('SteinH', [(0, .5), (1.28, .5), (1.28, .72), (1.15, .85), (0, .85)], (s * X, 0, 0), 8)
    lathe('HolzH', [(.88, .85), (1.10, 1.45), (1.13, 1.75), (1.10, 2.05), (.88, 2.65), (0, 2.66)], (s * X, 0, 0), 20); [torus('Gold', (s * X, y, 0), r, .055, None, 26, 6) for y, r in ((1.15, 1.03), (2.35, 1.03))]; box('Weiss', (s * X, 1.75, 1.10), (.95, .55, .1), None, .04); L = [(-.40, .20), (-.12, .70), (.22, 1.02), (.62, 1.10), (.92, .70), (.80, .14), (.40, -.10), (0, .10)]; [tube('Teig', [(s * X + q * x * .22, 1.75 + (y - .52) * .22, 1.18) for x, y in L], .035, 6, 3) for q in (-1, 1)]
    for k in range(26): # Blumenkranz
        a = k * math.tau / 26; c = (s * X + math.cos(a) * 1.0, 2.75 + .10 * math.sin(k * 2.1), math.sin(a) * 1.0); ball(('Laub', 'LaubH')[k % 2], c, (.30, .22, .30), 7, 5)
        if k % 2 == 0: ball(('Rot', 'Weiss', 'Gelb')[k // 2 % 3], (c[0] * 1 + math.cos(a) * .22, c[1] + .10, c[2] + math.sin(a) * .22), .15, 7, 5)
    lathe('Holz', [(.62, 2.8), (.70, 3.0), (.58, 3.2), (.60, 6.2), (.72, 6.4), (.58, 6.6), (.80, 7.0), (.95, 7.2), (.95, 7.5), (0, 7.5)], (s * X, 0, 0), 20)
    for i in range(12): # Rautenwicklung blau-weiss, liegt als Reliefband um den Schaft
        for j in range(7): a = j * math.tau / 7 + i * .449; y = 3.42 + i * .235; box('Blau' if i % 2 else 'Weiss', (s * X + math.sin(a) * .60, y, math.cos(a) * .60), (.36, .36, .07), (0, a, math.pi / 4 if i >= 0 else 0), .01) if (j + i) % 1 == 0 and not LOW or i % 2 == 0 else None
    lathe('CapPaint', [(1.0, 0), (1.22, .30), (1.26, .75), (1.0, 1.35), (.52, 1.85), (.28, 2.25), (.36, 2.55), (.17, 2.95), (0, 3.35)], (s * X, 7.7, 0), 26); torus('Gold', (s * X, 7.66, 0), 1.03, .10, None, 28, 7); ball('Gold', (s * X, 11.2, 0), .27, 12, 8); torus('Gold', (s * X, 10.05, 0), .33, .06, None, 16, 6); tube('Gold', [(s * X, 11.4, 0), (s * X, 12.0, 0)], .05, 6, 1)
    for z in (-1, 1): tube('HolzD', [(s * (X - .6), 5.9, z * .3), (s * (X - 1.6), 6.7, z * .3), (s * (X - 3.4), 7.25, z * .3)], [.20, .24, .16], 9, 5) # geschwungene Streben
    tube('HolzD', [(s * (X - .5), 5.0, .5), (s * (X - .9), 5.35, 1.2), (s * (X - .9), 5.05, 1.5)], .06, 7, 4); lathe('Lampe', [(0, 0), (.20, .06), (.30, .35), (.26, .72), (0, .74)], (s * (X - .9), 4.2, 1.5), 10); lathe('HolzD', [(.42, 0), (.18, .22), (0, .38)], (s * (X - .9), 4.9, 1.5), 10); torus('Gold', (s * (X - .9), 4.25, 1.5), .2, .035, None, 12, 5)
N = 36 if not LOW else 22 # Bogen: Unterzug, Schildwand, Rahmen
def band(m, y0, y1, z0, z1, w=X - .4):
    v = []; f = []
    for i in range(N + 1): x = -w + 2 * w * i / N; b = bow(x); v += [(x, y0 + b, z0), (x, y1 + b, z0), (x, y1 + b, z1), (x, y0 + b, z1)]
    for i in range(N): a = i * 4; f += [(a, a + 1, a + 5, a + 4), (a + 1, a + 2, a + 6, a + 5), (a + 2, a + 3, a + 7, a + 6), (a + 3, a, a + 4, a + 7)]
    mesh(v, f, m, False)
band('HolzD', 6.55, 6.90, -.55, .55); band('Holz', 6.85, 9.05, -.30, .30); band('HolzD', 9.0, 9.30, -.55, .55)
for z in (-1, 1): # Goldrahmen um das Schild, geschnitzte Rosetten seitlich
    for y in (7.03, 8.87): tube('Gold', [(x, y + bow(x), z * .36) for x in [-7.6 + 15.2 * i / 24 for i in range(25)]], .085, 7, 1)
    for s in (-1, 1): tube('Gold', [(s * 7.6, 7.03 + bow(7.6), z * .36), (s * 8.05, 7.95 + bow(7.8), z * .36), (s * 7.6, 8.87 + bow(7.6), z * .36)], .085, 7, 6); [flower(('Rot', 'Weiss')[k % 2], (s * (8.95 + k * 1.15), 7.95 + bow(8.95 + k * 1.15), z * .36), .52 - k * .07, z) for k in range(2)]; [tube('LaubH', [(s * 8.95, 7.95 + bow(8.95), z * .34), (s * (9.4 + q * .1), 7.95 + bow(9.4) + q * .5, z * .36), (s * 10.0, 7.95 + bow(10) + q * .62, z * .34)], [.05, .10, .02], 6, 4) for q in (-1, 1)]
for z in (-1, 1): # Schindeldach folgt dem Bogen, drei Reihen je Seite
    for r in range(3):
        n = 34 if not LOW else 24
        for i in range(n): x = -X + .95 + (i + .5 * (r % 2)) * (2 * X - 1.9) / n; t = math.atan(-3.5 * x / X ** 2); box('CapPaint', (x, 9.42 + bow(x) + (2 - r) * .30, z * (.28 + r * .36)), ((2 * X - 1.9) / n * .94, .09, .56), (z * .70, 0, t), .02) if not LOW else (mesh([(x - .45, 9.60 + bow(x) + (2 - r) * .30, z * (.08 + r * .36)), (x + .45, 9.60 + bow(x) + (2 - r) * .30, z * (.08 + r * .36)), (x + .45, 9.24 + bow(x) + (2 - r) * .30, z * (.50 + r * .36)), (x - .45, 9.24 + bow(x) + (2 - r) * .30, z * (.50 + r * .36))], [(0, 1, 2, 3)], 'CapPaint', False))
tube('HolzD', [(x, 10.30 + bow(x), 0) for x in [-X + .9 + (2 * X - 1.8) * i / 20 for i in range(21)]], .15, 8, 1)
n = 33 # Bogengirlande unter dem Schild mit Gluehbirnen: neun Schwuenge
for b in range(9):
    x0 = -X + 1.3 + b * (2 * X - 2.6) / 9; x1 = x0 + (2 * X - 2.6) / 9
    for i in range(7): u = i / 7; x = x0 + (x1 - x0) * u; y = 6.5 + bow(x) - .62 * 4 * u * (1 - u); [ball(('Laub', 'LaubH')[i % 2], (x, y, z * .5), (.24, .20, .20), 6, 4) for z in (-1, 1)]
    for z in (-1, 1): flower(('Rot', 'Weiss', 'Gelb')[b % 3], (x0, 6.62 + bow(x0), z * .68), .30, z) if b else None; xm = (x0 + x1) / 2; ball('Lampe', (xm, 5.72 + bow(xm), z * .5), .15, 8, 6)
Y = 9.4 + 1.75 # Krone: Brezn auf Sockel zwischen zwei Alphoernern
lathe('HolzD', [(0, 0), (1.5, 0), (1.3, .35), (.7, .55), (.55, .9), (0, .9)], (0, Y + .25, 0), 18, (1, .55)); torus('Gold', (0, Y + .62, 0), .98, .07, None, 24, 6, (1, .55))
[tube('Teig', [(q * x * 1.75, Y + 1.25 + y * 1.75, z * q * 1.6) for x, y, z in ((-.40, .20, .16), (-.12, .70, .14), (.22, 1.02, .10), (.62, 1.10, 0), (.92, .70, 0), (.80, .14, 0), (.40, -.10, 0), (0, .10, 0))], [.17, .24, .27, .32, .35, .37, .39, .40], 14, 7) for q in (-1, 1)]
[box('Weiss', (x * .9, Y + 1.25 + y, z * .36), (.15, .15, .08), (x, y, x * 2), .01) for x, y in ((-1.4, 1.65), (1.35, 1.8), (-.9, -.05), (1.0, .05), (0, .16), (-1.6, .9), (1.6, .95), (.55, 1.78), (-.5, 1.72)) for z in (-1, 1)]
for s in (-1, 1): tube('HolzH', [(s * .9, Y + .55, .0), (s * 2.6, Y + 1.15, 0), (s * 4.3, Y + 1.35, 0), (s * 5.6, Y + 1.1, 0), (s * 6.4, Y + 1.65, 0)], [.07, .12, .19, .30, .48], 14, 7); [torus('Gold', (s * a, Y + b, 0), r, .035, (0, 0, math.pi / 2 + s * .2), 14, 5) for a, b, r in ((2.6, 1.15, .14), (4.3, 1.35, .21))]; lathe('Gold', [(.50, 0), (.56, .05), (.50, .1)], (s * 6.42, Y + 1.66, 0), 18, ro=(0, 0, -s * .85)); flower('Rot', (s * 3.4, Y + 1.25, .32), .30, 1); flower('Rot', (s * 3.4, Y + 1.25, -.32), .30, -1); [ball('Laub', (s * (3.4 + q * .4), Y + 1.22, z * .22), (.34, .18, .16), 7, 5) for q in (-1, 1) for z in (-1, 1)]
finish('Gate')
# Ampel: haengender Masskrug (Glas setzt das Spiel als eigenes Material, das Bier fuellt sich im Countdown) mit Holzdach und Goldreifen
mat('Glas', (.80, .92, 1), .06); mat('Schaum', (1, .98, .92), .6)
lathe('Glas', [(.50, -.62), (.56, -.60), (.58, .52), (.52, .54)], (0, 0, 0), 24); [torus('Gold', (0, y, 0), .575, .045, None, 28, 6) for y in (-.60, .50)]; [tube('Glas', [(math.cos(a) * .58, -.5, math.sin(a) * .58), (math.cos(a) * .59, .42, math.sin(a) * .59)], .035, 5, 1) for a in [i * math.tau / 10 for i in range(10)]]
tube('Glas', [(.55, .32, 0), (.92, .30, 0), (1.0, -.02, 0), (.90, -.36, 0), (.55, -.38, 0)], .085, 10, 6); lathe('Gold', [(0, -.70), (.44, -.70), (.54, -.62), (0, -.62)], (0, 0, 0), 24)
for s in (-1, 1): tube('HolzD', [(s * .66, .55, 0), (s * .66, .98, 0)], .035, 5, 1)
lathe('CapPaint', [(.98, 0), (.90, .10), (.45, .42), (.12, .72), (0, .78)], (0, .92, 0), 22); torus('Gold', (0, .93, 0), .96, .045, None, 26, 6); ball('Gold', (0, 1.72, 0), .10, 9, 6)
finish('Ampel')
[ball('Schaum', (math.cos(a) * r, .05 + (r < .2) * .10, math.sin(a) * r), .22 + (i % 3) * .03, 9, 6) for i, (a, r) in enumerate([(k * .785, .34) for k in range(8)] + [(k * 2.1, .13) for k in range(3)])]; [ball('Schaum', (x, -.13, z), (.09, .17, .07), 8, 6) for x, z in ((.30, -.46), (-.22, -.50), (-.45, .28), (.12, .54))]; finish('AmpelSchaum'); export('gate.glb')
