"""R97 Titelmusik: Zipflhosn-Marsch - eigene Bierzelt-Marschpolka fuer Blaskapelle (Nutzerwunsch: Blasmusik wie im Hofbraeuhaus).
Neue Melodie, kein bestehendes Lied. Form: Fanfare 4 - Strophe 16 - Refrain 16 - Trio 16 - Refrain mit Chor und Klatschen 16 Takte.
Aufruf: python3 art/r97/blasmusik.py ausgabe/"""
import sys, os, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import band as B
from band import TPT, TBN, HORN, BRASS, CLAR, PICC, TUBA, ACC, TSAX, GLOCK, CHOIR
E8 = 60 / 118 / 2; BAR = 4 * E8; BARS = 68
MAJ, MIN, DOM = (0, 4, 7), (0, 3, 7), (0, 4, 7, 10)
C = dict(F=(5, MAJ), F7=(5, DOM), Bb=(10, MAJ), Bb7=(10, DOM), C7=(0, DOM), Dm=(2, MIN), D7=(2, DOM), Gm=(7, MIN), G7=(7, DOM), Eb=(3, MAJ))
P = lambda s: [[(0 if n == '-' else int(n), int(l)) for n, l in (x.split(':') for x in b.split())] for b in s.split('|')]
INTRO = 'F F C7 C7'.split(), P('77:1 72:1 69:1 72:1|77:2 81:2|79:1 79:1 76:1 72:1|72:1 -:3')
VERSE = 'F F C7 C7 C7 C7 F F F F7 Bb Bb F C7 F F'.split(), P(
 '69:1 70:1 72:2|77:2 72:2|70:1 69:1 67:2|67:1 69:1 70:2|70:1 72:1 74:2|76:2 74:1 72:1|69:3 72:1|69:2 -:2|'
 '69:1 70:1 72:2|75:2 72:2|74:1 72:1 70:2|74:2 77:2|72:1 77:1 81:2|79:1 76:1 72:2|77:2 72:2|77:2 -:2')
REFR = 'F F Bb F F Dm G7 C7 F F Bb D7 Gm C7 F F'.split(), P(
 '72:4|69:2 72:2|74:3 77:1|72:4|69:2 72:2|77:3 76:1|74:2 71:2|72:1 -:3|'
 '72:4|81:3 79:1|77:2 74:2|78:4|79:2 82:2|81:1 79:1 76:2|77:4|77:1 -:3')
TRIO = 'Bb Bb Eb Bb Bb Gm C7 F7 Bb Bb7 Eb Eb Bb F7 Bb C7'.split(), P(
 '65:3 62:1|58:2 62:2|67:3 65:1|62:4|65:3 62:1|70:2 69:1 67:1|67:2 64:2|65:4|'
 '70:3 69:1|68:2 65:2|67:3 68:1|70:2 67:2|65:2 62:2|63:1 65:1 69:2|70:4|70:2 72:2')
FORM = [('i', INTRO), ('a', VERSE), ('b', REFR), ('t', TRIO), ('c', REFR)]

def build(key, S):
    rnd = random.Random(1810); st = {k: [] for k in ('lead', 'harm', 'ctr', 'comp', 'bass', 'drums', 'spark')}
    def N(g, t, d, m, v, p, h=.007): st[g].append((max(0, t + rnd.uniform(-h, h)), d, int(m), max(1, min(127, int(v + rnd.randint(-5, 5)))), p))
    D = lambda t, n, v: N('drums', t, .12, n, v, -1, .003)
    bar0 = 0
    for part, (chs, mel) in FORM:
        nb = len(chs)
        for b in range(nb):
            tb = (bar0 + b) * BAR; root, iv = C[chs[b]]; tones = [(root + i) % 12 for i in iv]
            stop = (part in 'bc' and b in (7, 15)) or (part == 'i' and b == 3)          # Tutti-Pause: drei Schlaege wie beim Zuprosten
            def third(m):
                h = m - 3
                while h % 12 not in tones and h > m - 9: h -= 1
                return h
            e = 0
            for m, l in mel[b]:
                if m:
                    t = tb + e * E8; d = l * E8 * (.7 if l == 1 else .92); v = 100 + (10 if e == 0 else 0)
                    if part == 'a':
                        N('lead', t, d, m, v, CLAR); N('lead', t, d, third(m), v - 18, CLAR)
                        if b >= 8: N('lead', t, d, m, v - 14, TPT)
                    elif part == 't': N('lead', t, d, m, v, TBN); N('lead', t, d, m, v - 12, HORN); N('harm', t, d, third(m), v - 20, TSAX)
                    else:
                        N('lead', t, d, m, v, TPT); N('harm', t, d, third(m), v - 8, TPT); N('lead', t, d, m, v - 26, BRASS); N('spark', t, d, m + 12 if m < 80 else m, 82, PICC if part == 'c' else CLAR)
                        if part == 'c': N('ctr', t, d, m - 12, 88, CHOIR); N('ctr', t, d, third(m) - 12, 78, CHOIR)
                    if l >= 3 and part in 'abc' and rnd.random() < .5: N('lead', t - .06, .055, m - 1, 82, CLAR if part == 'a' else TPT, 0)
                e += l
            bass = 24 + root + (12 if root < 5 else 0)                                   # Tuba: F1 .. D2, darueber Quinte
            if stop:
                for q, v in ((1, 108), (2, 112)) if part != 'i' else ((0, 112), (2, 100)):
                    t = tb + q * E8
                    for m in tones[:3]: N('comp', t, E8 * .6, 60 + m if m < 8 else 48 + m, v, BRASS)
                    N('bass', t, E8 * .7, bass, 112, TUBA); D(t, 36, 116); D(t, 57, 80); D(t, 38, 96)
                for k in range(4): D(tb + 3 * E8 + k * E8 / 4, 38, 62 + k * 14)          # Wirbel in den naechsten Teil
                continue
            # Humpta: Tuba auf die Schlaege, Hoerner und Ziach nachschlagend
            nxt = C[chs[b + 1]][0] if b + 1 < nb else root; fi = bass + 7 if bass + 7 <= 43 else bass - 5
            N('bass', tb, E8 * 1.25, bass, 112, TUBA, .003); N('bass', tb + 2 * E8, E8 * 1.25, fi, 100, TUBA, .003)
            if b % 4 == 3 and nxt != root:
                nx = 24 + nxt + (12 if nxt < 5 else 0); s = -1 if nx > fi else 1; st['bass'].pop(); N('bass', tb + 2 * E8, E8 * .8, nx + 2 * s, 100, TUBA, .003); N('bass', tb + 3 * E8, E8 * .8, nx + s, 104, TUBA, .003)
            voic = sorted(48 + x if x >= 7 else 60 + x for x in tones)
            for q in (1, 3):
                for m in voic: N('comp', tb + q * E8, E8 * .5, m, 92, HORN, .004); N('comp', tb + q * E8, E8 * .55, m, 66, ACC, .004)
            # Gegenstimme: Tenorhorn-Linie im Refrain, Klarinettengirlanden im Trio
            if part in 'bc':
                g = [48 + tones[1] if tones[1] >= 4 else 60 + tones[1], 48 + tones[2] if tones[2] >= 4 else 60 + tones[2]]
                seq = [(g[0], 2), (g[1], 1), (g[0], 1)] if b % 2 == 0 else [(g[1], 1), (g[0], 1), (48 + tones[0] if tones[0] >= 4 else 60 + tones[0], 2)]
                q = 0
                for m, l in seq: N('ctr', tb + q * E8, l * E8 * .85, m, 90, TBN); q += l
            if part == 't':
                sc = sorted([72 + x for x in tones] + [84 + x for x in tones if x < 6]); pat = [0, 1, 2, 1, 3, 2, 1, 2] if b % 2 == 0 else [3, 2, 1, 2, 0, 1, 2, 1]
                for k, i in enumerate(pat): N('spark', tb + k * E8 / 2, E8 * .4, sc[min(i, len(sc) - 1)], 76 if k % 2 else 88, CLAR, .003)
            # Grosse Trommel mit Becken auf die Schlaege, kleine Trommel nachschlagend
            for q in (0, 2): D(tb + q * E8, 36, 114 if q == 0 else 100); D(tb + q * E8, 57 if part in 'bc' and q == 0 and b % 2 == 0 else 46, 64 if part != 't' else 40)
            for q in (1, 3): D(tb + q * E8, 38, 82 if part != 't' else 54)
            if b % 2 == 1: D(tb + 2.5 * E8, 38, 50); D(tb + 3.5 * E8, 38, 58)
            if part == 'c':
                for q in (1, 3): D(tb + q * E8, 39, 84); D(tb + q * E8 + .012, 39, 58)   # Zelt klatscht mit
            if b == 0: D(tb, 49, 108)
            if b == nb - 1:
                for k in range(6): D(tb + (1 + k * .5) * E8, 38, 66 + k * 9)
        bar0 += nb
    assert bar0 == BARS; return st, BARS * BAR

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); B.build = build
    total, f = B.mix('menu8', {}, out)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14.2 - float(r.split('I:')[-1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'volume={g:.2f}dB,alimiter=limit=0.9:level=0:attack=3:release=60', '-c:a', 'libmp3lame', '-q:a', '3', f'{out}/bgm_menu8.mp3'], check=True); print('Schleife', total)
