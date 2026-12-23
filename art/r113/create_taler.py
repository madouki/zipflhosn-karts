"""Zipflhosn Karts R113: grosser Wiesn-Taler (Sammelmuenze) in HD statt aus Kloetzchen: gerippter Rand, Perlkranz, Masskrug mit Schaum zwischen Gerstenaehren,
blaue Emailrauten. Eigener Entwurf. Aufruf: python3 art/r113/create_taler.py [Ziel] [Rundung]"""
import os, sys, math
H9 = os.path.dirname(os.path.abspath(__file__)); s9 = open(os.path.join(H9, '../r108/create_spuk.py')).read(); __file__ = os.path.join(H9, '../r108/create_spuk.py'); exec(s9[:s9.index('# ---- Ballvilla')])
mat('TGold', (1, .62, .08), .24, .6, (.30, .14, .0), .35); mat('TGoldD', (.80, .36, .05), .38, .6, (.2, .07, .0), .3); mat('TGoldH', (1, .84, .36), .2, .45, (.40, .24, .04), .45); mat('TBlau', (.04, .22, .72), .18, .1, (.01, .05, .2), .4); mat('TSchaum', (1, .97, .90), .5, 0, (.35, .3, .2), .3)
K = (pi / 2, 0, 0); lathe('TGold', [(.79, -.09), (.80, -.10), (.83, -.17), (.98, -.17), (1.03, -.12), (1.03, .12), (.98, .17), (.83, .17), (.80, .10), (.79, .09)], (0, 0, 0), 56, ro=K)
for k in range(48): a = 2 * pi * k / 48; box('TGoldD', (cos(a) * 1.03, sin(a) * 1.03, 0), (.05, .055, .22), (0, 0, a), .015)
for s in (-1, 1):
    Z = s * .115; lathe('TGoldD', [(0, 0), (.80, 0)] if s > 0 else [(.80, 0), (0, 0)], (0, 0, s * .092), 48, ro=K)
    for k in range(24): a = 2 * pi * k / 24; ball('TGoldH', (cos(a) * .725, sin(a) * .725, Z), (.036, .036, .03), 8, 5)
    # Masskrug: Henkel zeigt auf beiden Seiten nach rechts
    box('TGoldH', (-s * .05, -.12, Z), (.40, .52, .12), None, .05); [box('TGold', (-s * .05 + x, -.13, Z + s * .055), (.05, .42, .04), None, .02) for x in (-.11, 0, .11)]
    tube('TGoldH', [(s * .14, .06, Z), (s * .30, .06, Z), (s * .33, -.10, Z), (s * .30, -.27, Z), (s * .14, -.28, Z)], .045, 8, 5)
    [ball('TSchaum', (-s * .05 + x, .19 + y, Z), (r, r * .9, .085), 11, 8) for x, y, r in ((-.17, 0, .11), (0, .03, .13), (.17, 0, .11), (-.08, .10, .10), (.09, .11, .09), (-.2, -.13, .06))]
    for q in (-1, 1): # Aehren
        tube('TGoldH', [(q * .16, -.60, Z), (q * .46, -.42, Z), (q * .57, -.08, Z), (q * .50, .26, Z)], [.028, .026, .022, .014], 6, 6)
        for k in range(7): t = k / 6; a = -1.0 + 1.55 * t; x, y = q * .555 * cos(a), .555 * sin(a) + .02; [ball('TGoldH', (x + q * d * cos(a), y + d * sin(a), Z), (.036, .078, .04), 7, 5, (0, 0, q * (a + (.5 if d > 0 else -.5)))) for d in (-.055, .055)]
    for x in (-.17, 0, .17): c = (x, .50 - abs(x) * .28, Z); mesh([(c[0] + dx, c[1] + dy, Z + s * .022) for dx, dy in ((-.07, 0), (0, -.10), (.07, 0), (0, .10))], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'TBlau', False); tube('TGoldH', [(c[0] + dx, c[1] + dy, Z + s * .018) for dx, dy in ((-.075, 0), (0, -.107), (.075, 0), (0, .107), (-.075, 0))], .016, 5, 1)
finish('TL_Taler'); export('taler.glb')
