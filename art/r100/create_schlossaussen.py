"""Zipflhosn Karts R101: Aussenseiten des Schlosses (Aufsatz auf schloss.glb, gleiche Koordinaten) und die alte Dorflinde. Eigene Entwuerfe.
Aufruf: python3 art/r100/create_schlossaussen.py [Ziel] [Rundung]"""
import os, sys, math, random
import bpy
from mathutils import noise, Vector

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_karts.py')).read(); src = src.replace("os.path.join(os.path.dirname(os.path.abspath(__file__)), 'create_drivers.py')", "os.path.join(os.path.dirname(os.path.abspath(__file__)), '../r97/create_drivers.py')")
exec(src[:src.index('# ================================================================== Fass:')]); Q = .55 * F; LOW = F < .8; rnd = random.Random(8); _box = box
def box(m, c, s, ro=None, bev=.04): o = _box(m, c, s, ro, bev); o.modifiers.clear() if LOW or max(s) < 2 or min(s) < .12 else setattr(o.modifiers['b'], 'segments', 1); return o
reset()
mat('Ziegel', (.52, .17, .10), .9); mat('ZiegelH', (.66, .26, .15), .9); mat('Quader', (.66, .60, .50), .95); mat('QuaderH', (.80, .75, .64), .95); mat('Putz', (.90, .84, .70), .9); mat('Balken', (.17, .07, .03), .85); mat('Holz', (.32, .15, .06), .8); mat('Licht', (1, .82, .48), .3, 0, (1, .62, .24), .8); mat('Weiss', (.95, .93, .88), .7)
mat('Laden', (.04, .20, .46), .65); mat('LadenG', (.05, .24, .11), .65); mat('Geranie', (.85, .03, .05), .7); mat('Rosa', (.95, .25, .42), .7); mat('Laub', (.06, .25, .05), .9); mat('Gold', (1, .62, .14), .28, .85); mat('Blau', (.03, .16, .55), .7); mat('Schiefer', (.13, .19, .30), .6); mat('Lampe', (1, .88, .55), .3, 0, (1, .70, .28), 2.4)
class Wand: # Wandflaeche: Ursprung unten Mitte, n = Blickrichtung (Winkel um y)
    def __init__(s, x, z, a): s.o = Vector((x, 0, z)); s.r = (0, a, 0); s.d = 0
    def p(s, u, y, d=0): return tuple(rot((u, y, d + s.d), s.r) + s.o)
    def box(s, m, u, y, d, w, h, t, tilt=0): return box(m, s.p(u, y, d), (w, h, t), (0, s.r[1], 0) if not tilt else None, .04) if not tilt else tube(m, [s.p(u - math.sin(tilt) * h / 2, y - math.cos(tilt) * h / 2, d), s.p(u + math.sin(tilt) * h / 2, y + math.cos(tilt) * h / 2, d)], w / 2, 4, 1)
    def fenster(s, u, y, w=1.5, h=2.4, laden='Laden', blumen=True, bogen=True):
        if laden == 'LadenG': s.d = .22                                          # im Fachwerk: vor Putz und Balken
        s.box('QuaderH', u, y, .10, w + .5, h + .4, .22); s.box('Licht', u, y, .20, w, h, .08); s.box('Weiss', u, y, .25, .1, h, .06); s.box('Weiss', u, y + h * .12, .25, w, .1, .06)
        if bogen: v = [s.p(u + math.cos(a) * (w / 2 + .25), y + h / 2 + .15 + math.sin(a) * (w / 2 + .1), .16) for a in [i * math.pi / 8 for i in range(9)]]; tube('QuaderH', v, .16, 5, 1); f = tuple(range(9)); mesh([s.p(u + math.cos(a) * w / 2, y + h / 2 + math.sin(a) * w / 2, .19) for a in [i * math.pi / 8 for i in range(9)]], [f], 'Licht', False)
        if laden: [s.box(laden, u + q * (w * .5 + .62), y, .16, .72, h + .1, .12) for q in (-1, 1)]; [s.box('Weiss', u + q * (w * .5 + .62), y + k * h * .28, .24, .46, .09, .04) for q in (-1, 1) for k in (-1, 0, 1)]
        s.box('QuaderH', u, y - h / 2 - .3, .26, w + .9, .22, .5)
        if blumen:
            s.box('Balken', u, y - h / 2 - .05, .46, w + .3, .3, .34); n = int((w + .3) / .32)
            for i in range(n): c = s.p(u - (w + .3) / 2 + .16 + i * .32, y - h / 2 + .2 + rnd.random() * .1, .5 + (i % 2) * .1); ball(('Geranie', 'Rosa', 'Geranie')[i % 3], c, .19, 6, 4); ball('Laub', (c[0], c[1] - .16, c[2]), .17, 5, 4)
        s.d = 0
    def ecken(s, w, h, y0=0):
        for q in (-1, 1): [s.box('QuaderH' if i % 2 else 'Quader', q * (w / 2 - (.45 if i % 2 else .3)), y0 + .5 + i * 1.0, .1, .9 if i % 2 else .6, .94, .28) for i in range(int((h - y0) / 1.0))]
    def ziegel(s, w, h, n, frei=0): [s.box(('Ziegel', 'ZiegelH')[rnd.random() < .5], (lambda k: k if abs(k) > frei else math.copysign(frei + .3 + rnd.random() * max(.1, (w - 2.4) / 2 - frei - .3), k))((rnd.random() - .5) * (w - 2.4)), .6 + rnd.random() * (h - 1.4), .04, .95, .34, .12) for i in range(n)]
    def fachwerk(s, u, w, y0, y1):
        s.box('Putz', u, (y0 + y1) / 2, .12, w, y1 - y0, .3); [s.box('Balken', u, y, .3, w + .3, .34, .22) for y in (y0, y1)]; n = max(2, round(w / 2.6)); [s.box('Balken', u - w / 2 + i * w / n, (y0 + y1) / 2, .3, .32, y1 - y0, .2) for i in range(n + 1)]; [s.box('Balken', u - w / 2 + (i + .5) * w / n, y0 + (y1 - y0) * .3, .28, .22, (y1 - y0) * .62, .1, (.55 if i % 2 else -.55)) for i in range(n) if i % 2 == 0 or n < 3]; s.box('Balken', u, y0 - .3, .5, w + .1, .3, .9)
    def efeu(s, u, w, h, n):
        for i in range(n // 2 if LOW else n): t = rnd.random() ** 1.5; ball('Laub', s.p(u + (rnd.random() - .5) * w * (1 - t * .7) + math.sin(t * 5) * .5, .3 + t * h, .12), (.42, .46, .2), 6, 4, (0, s.r[1], rnd.random()))
    def banner(s, u, y, h):
        tube('Gold', [s.p(u - .95, y, .5), s.p(u + .95, y, .5)], .07, 6, 1); [s.box(('Blau', 'Weiss')[i % 2], u, y - (i + .5) * h / 5, .48, 1.6, h / 5, .06) for i in range(5)]; mesh([s.p(u - .8, y - h, .48), s.p(u + .8, y - h, .48), s.p(u, y - h - .8, .48)], [(0, 1, 2), (2, 1, 0)], 'Blau', False)
        lathe('Gold', [(0, -.04), (.42, -.04), (.42, .04), (0, .04)], s.p(u, y - h * .42, .54), 16, ro=(math.pi / 2, s.r[1], 0))
# Torbau aussen (Hochstrasse blickt darauf): z=-24, Blick -z
t = Wand(0, -24.15, math.pi)
t.ziegel(33, 15, 30 if LOW else 64, 12); t.ecken(35, 15.2)
for u in (-14.1, 14.1): t.fenster(u, 5.4, 1.5, 2.4); t.banner(u, 11.2, 3.6)
t.fachwerk(0, 19.5, 11.6, 15.0); [t.fenster(u, 13.3, 1.25, 1.6, 'LadenG', True, False) for u in (-7.5, -2.6, 2.6, 7.5)]; [t.efeu(u, 4.2, 9, 46) for u in (-16.4, 16.6)]
c = [(0, 10.95, -24.75)]; v = [(a * 1.5, 11.0 + b * 1.7, -24.75) for a, b in ((-.65, .6), (.65, .6), (.62, -.2), (.35, -.7), (0, -1), (-.35, -.7), (-.62, -.2))]; mesh(v, [tuple(range(7)), tuple(range(7))[::-1]], 'Blau', False); tube('Gold', v + [v[0]], .1, 6, 1); mesh([(a * 1.5, 11 + b * 1.7, -24.82) for a, b in ((-.45, -.4), (.45, -.4), (.2, .05), (.05, -.12), (-.12, .3))], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (2, 1, 0), (3, 2, 0), (4, 3, 0)], 'Weiss', False)
for s in (-1, 1):
    a = s * math.pi / 2
    w = Wand(s * 17.6, -20, a); w.fenster(0, 5.2, 1.4, 2.2); w.fenster(0, 11, 1.4, 2.2); w.ziegel(8, 15, 24)
    w = Wand(s * 20.15, 14, a); w.ecken(16, 29.5); [w.fenster(u, y, 1.4, 2.6, 'Laden' if y > 12 else None, y < 20) for y in (6.5, 14.5, 21.5) for u in (-5.2, 0, 5.2)]; w.efeu(6.8, 4, 13, 60); w.box('QuaderH', 0, 11.0, .1, 16, .5, .5); w.box('QuaderH', 0, 26, .1, 16, .5, .5)
    for u in (-2.6, 2.6): # Strebepfeiler
        w.box('Quader', u, 4.6, .7, 1.1, 9.2, 1.5); w.box('Schiefer', u, 9.4, .7, 1.4, .4, 1.8)
w = Wand(27.65, -6, math.pi / 2); w.fachwerk(0, 13.6, 12.6, 19.4); [w.fenster(u, 16, 1.3, 2.2, 'LadenG', True, False) for u in (-4.4, 0, 4.4)]; [w.fenster(u, 7.5, 1.5, 2.6) for u in (-4.4, 0, 4.4)]; w.ecken(14, 12); w.efeu(-6, 3, 10, 40)
w = Wand(21.5, -13.15, math.pi); w.fachwerk(0, 11.6, 12.6, 19.4); [w.fenster(u, 16, 1.3, 2.2, 'LadenG', True, False) for u in (-3.2, 3.2)]; w.fenster(0, 7.4, 1.5, 2.6); w.banner(-3.6, 11, 3)
w = Wand(-27.15, 2.5, -math.pi / 2); w.ecken(7, 16); [w.fenster(0, y, 1.5, 2.4) for y in (6, 12)]
w = Wand(-21, -1.15, math.pi); w.fachwerk(1.5, 8.6, 9.6, 15.4); w.fenster(1.5, 12.6, 1.4, 2.2, 'LadenG', True, False); w.fenster(1.5, 5.4, 1.5, 2.4)
w = Wand(-18.6, -10.15, math.pi); w.ecken(7, 35); [w.fenster(0, y, 1.3, 2.4, None, False) for y in (8, 15, 22, 29)]; w.banner(0, 34, 4)
for x, z, y in ((-17.2, -26.3, 6), (17.2, -26.3, 6)): tube('Balken', [(x, y + 1, z + .4), (x, y + 1.2, z - .5), (x, y + .8, z - .5)], .07, 5, 2); lathe('Lampe', [(0, 0), (.22, .08), (.3, .7), (0, .74)], (x, y, z - .5), 7); lathe('Balken', [(.4, 0), (0, .4)], (x, y + .7, z - .5), 7)
finish('SA_Aussen')
# ------------------------------------------------------------------ Alte Dorflinde: knorriger Stamm, Aeste, Laubkissen mit Blattbuescheln, Rundbank, Laternen
mat('Rinde', (.23, .13, .07), .95); mat('RindeH', (.36, .22, .12), .95); [mat(n, c, .9) for n, c in (('Blatt0', (.035, .16, .025)), ('Blatt1', (.075, .28, .035)), ('Blatt2', (.17, .42, .05)), ('Blatt3', (.34, .56, .08)))]
S_ = 24 if not LOW else 14; v = []; f = []; prof = [(0, 2.5), (.5, 1.75), (1.4, 1.35), (3, 1.15), (5, 1.05), (7, 1.15), (8.4, 1.0)]
for y, r in prof: v += [(math.cos(a) * r * (1 + (.26 if y < 1 else .13) * math.sin(a * 5 + y * .5) + .07 * math.sin(a * 11 - y)) + .25 * math.sin(y * .5), y, math.sin(a) * r * (1 + (.26 if y < 1 else .13) * math.sin(a * 5 + y * .5) + .07 * math.sin(a * 11 - y))) for a in [i * math.tau / S_ for i in range(S_)]]
for i in range(len(prof) - 1): f += [(i * S_ + j, (i + 1) * S_ + j, (i + 1) * S_ + (j + 1) % S_, i * S_ + (j + 1) % S_) for j in range(S_)]
mesh(v, f, 'Rinde'); [tube('RindeH', [(math.cos(a) * .9, .9, math.sin(a) * .9), (math.cos(a) * 2.2, .35, math.sin(a) * 2.2), (math.cos(a + .2) * 3.6, -.1, math.sin(a + .2) * 3.6)], [.5, .38, .1], 7, 3) for a in (.4, 1.7, 2.9, 4.1, 5.4)]; ball('Rinde', (.3, 4.2, 1.05), (.42, .55, .2), 9, 6); ball('Balken', (.3, 4.2, 1.16), (.24, .36, .14), 9, 6)
K = [((0, 14.2, 0), 4.6), ((4.0, 11.6, .8), 3.5), ((-3.9, 11.9, -.6), 3.7), ((.6, 11.4, 4.1), 3.4), ((-.7, 11.2, -4.1), 3.5), ((2.6, 15.2, -2.0), 2.9), ((-2.4, 15.6, 1.8), 3.0), ((.2, 17.4, .2), 2.6)]
for c, r in K[1:5]: tube('Rinde', [(.3, 6.6, 0), (c[0] * .5, 8.7, c[2] * .5), (c[0] * .95, c[1] - .6, c[2] * .95)], [.62, .42, .18], 8, 4)
def blatt(n): return 'Blatt3' if n > .62 else 'Blatt2' if n > .15 else 'Blatt1' if n > -.35 else 'Blatt0'
for c, r in K: # dunkler Kern plus Blattbuescheln auf der Huelle, Farbe nach Licht von oben
    ball('Blatt0', c, (r * .86, r * .74, r * .86), 14, 9, None); n = int((26 if LOW else 78) * r / 3)
    for i in range(n):
        y = 1 - 2 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(1 - y * y); d = Vector((math.cos(a) * q, y, math.sin(a) * q)); p = Vector(c) + Vector((d.x * r, d.y * r * .84, d.z * r)) * (.86 + .14 * noise.noise(d * 3 + Vector(c)))
        if any((p - Vector(c2)).length < r2 * .74 for c2, r2 in K if c2 != c): continue
        ball(blatt(d.y + .35 * noise.noise(p * .8) + .12 * d.x), p, (.86 + rnd.random() * .35, .56 + rnd.random() * .2, .86 + rnd.random() * .35), 7, 5, (rnd.random() * .6 - .3 + d.z * .7, rnd.random() * 3, -d.x * .7))
for i in range(10): # Rundbank
    a = i * math.tau / 10; box('Holz', (math.cos(a) * 3.3, 1.0, math.sin(a) * 3.3), (.75, .14, 2.15), (0, -a, 0), .04); box('Balken', (math.cos(a) * 3.3, .5, math.sin(a) * 3.3), (.5, .95, .18), (0, -a, 0), .03)
for x, z in ((4.6, 2.2), (-4.4, 2.8), (1.4, -5.2), (2.2, 5.4), (-3.2, -3.9)): tube('Balken', [(x, 9.6, z), (x, 7.4, z)], .035, 4, 1); lathe('Lampe', [(0, 0), (.24, .1), (.32, .72), (0, .76)], (x, 6.6, z), 7); lathe('Balken', [(.44, 0), (0, .42)], (x, 7.3, z), 7)
finish('SA_Linde'); export('schlossaussen.glb')
