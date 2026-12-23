"""Zipflhosn Karts R101: Starttor - Holzportal mit geschnitzten Pfosten, Zwiebelhauben, Girlande und grosser Brezn. Pfosten ausserhalb der Fahrbahn (|x| 12,6). Material CapPaint wird je Strecke gefaerbt.
Aufruf: python3 art/r101/create_starttor.py [Ziel] [Rundung]"""
import os, sys, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .7 * F; LOW = F < .8
reset(); mat('CapPaint', (.7, .05, .04), .35, .15); mat('Holz', (.36, .18, .075), .8); mat('HolzD', (.17, .075, .03), .85); mat('Weiss', (.93, .90, .84), .7); mat('Blau', (.04, .20, .62), .6); mat('Gold', (1, .62, .12), .25, .85); mat('Teig', (.45, .17, .035), .35); mat('Laub', (.06, .26, .05), .9); mat('Bluete', (.95, .95, .92), .7); mat('Lampe', (1, .88, .55), .3, 0, (1, .70, .28), 2.2); mat('Stein', (.50, .47, .42), .95)
X = 12.6
for s in (-1, 1):
    box('Stein', (s * X, .5, 0), (2.5, 1.0, 2.5), None, .12); box('Stein', (s * X, 1.15, 0), (2.0, .4, 2.0), None, .08); box('Holz', (s * X, 5.0, 0), (1.25, 7.4, 1.25), None, .10)
    n = 14 # blau-weisses Band spiralig um den Pfosten
    for i in range(n):
        for f in range(4): a = f * math.pi / 2; y = 2.0 + (i + f / 4) * .46; box('Blau' if i % 2 else 'Weiss', (s * X + math.sin(a) * .65, y, math.cos(a) * .65), (1.27, .40, .06), (0, a, .0), .01)
    box('HolzD', (s * X, 8.9, 0), (1.9, .45, 1.9), None, .08); lathe('CapPaint', [(.75, 0), (.98, .35), (1.05, .8), (.85, 1.35), (.45, 1.8), (.25, 2.2), (.32, 2.45), (.14, 2.85), (0, 3.2)], (s * X, 9.1, 0), 22); ball('Gold', (s * X, 12.4, 0), .24, 10, 7)
    tube('HolzD', [(s * (X - .5), 6.0, 0), (s * (X - 2.6), 8.0, 0)], .28, 8, 1); tube('Holz', [(s * (X - .7), 4.6, .75), (s * (X - .7), 4.9, 1.35)], .08, 6, 1); lathe('Lampe', [(0, 0), (.24, .1), (.32, .7), (0, .75)], (s * (X - .7), 4.1, 1.35), 8); lathe('HolzD', [(.44, 0), (0, .42)], (s * (X - .7), 4.8, 1.35), 8)
box('Holz', (0, 8.0, 0), (2 * X - 1.0, 2.1, .5), None, .10); [box('HolzD', (0, y, 0), (2 * X - .8, .3, .78), None, .06) for y in (6.95, 9.05)]
[box('CapPaint' if i % 2 else 'Weiss', (-X + 1.3 + i * 1.04, 6.55, 0), (.98, .62, .10), None, .02) for i in range(23)] # Zackenbord
L = [(-.40, .20, .16), (-.12, .70, .14), (.22, 1.02, .10), (.62, 1.10, 0), (.92, .70, 0), (.80, .14, 0), (.40, -.10, 0), (0, .10, 0)]; [tube('Teig', [(q * x * 2.2, 11.2 + (y - .52) * 2.2, z * q * 2) for x, y, z in L], [.20, .28, .32, .38, .42, .44, .46, .48], 12, 6) for q in (-1, 1)]; [box('Weiss', (x, y, .42), (.17, .17, .1), (x, y, 0), .01) for x, y in ((-1.7, 12.0), (1.6, 12.2), (-1.1, 9.95), (1.2, 10.0), (0, 10.2), (-1.9, 11.0), (1.9, 11.1))]
for i in range(41): # Girlande auf dem Balken, Glueh-Birnen darunter
    x = -X + 1.2 + i * (2 * X - 2.4) / 40; y = 9.35 + .22 * math.sin(i * math.pi / 5) ** 2; ball('Laub', (x, y, .28), (.42, .32, .34), 7, 5); ball('Laub', (x, y, -.28), (.42, .32, .34), 7, 5)
    if i % 2 == 0: ball(('Bluete', 'Gold', 'CapPaint')[i // 2 % 3], (x, y + .1, .58), .17, 7, 5); ball(('Gold', 'CapPaint', 'Bluete')[i // 2 % 3], (x, y + .1, -.58), .17, 7, 5)
    if i % 2: ball('Lampe', (x, 6.98, .46), .13, 7, 5); ball('Lampe', (x, 6.98, -.46), .13, 7, 5)
finish('Gate'); export('gate.glb')
