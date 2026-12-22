"""R97 Titelmusik: Zipflhosn-Marsch - eigene Bierzelt-Marschpolka fuer Blaskapelle (Nutzerwunsch: Blasmusik wie im Hofbraeuhaus).
Neue Melodie, kein bestehendes Lied. Form: Fanfare 4 - Strophe 16 - Refrain 16 - Trio 16 - Refrain mit Chor und Klatschen 16 Takte.
Aufruf: python3 art/r97/blasmusik.py ausgabe/"""
import sys, os, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import band as B
from band import TPT, TBN, HORN, BRASS, CLAR, PICC, TUBA, ACC, TSAX, GLOCK, CHOIR
E8 = 60 / 142 / 2; BAR = 4 * E8; BARS = 68
MAJ, MIN, DOM = (0, 4, 7), (0, 3, 7), (0, 4, 7, 10)
C = dict(F=(5, MAJ), F7=(5, DOM), Bb=(10, MAJ), Bb7=(10, DOM), C7=(0, DOM), Dm=(2, MIN), D7=(2, DOM), Gm=(7, MIN), G7=(7, DOM), Eb=(3, MAJ))
P = lambda s: [[(0 if n == '-' else int(n), float(l)) for n, l in (x.split(':') for x in b.split())] for b in s.split('|')]
INTRO = 'F F C7 C7'.split(), P('77:1 77:.5 77:.5 72:1 77:1|81:1 77:.5 81:.5 84:2|82:.5 81:.5 79:.5 77:.5 76:1 79:1|72:1 -:3')
VERSE = 'F F C7 C7 C7 C7 F F F F7 Bb Bb F C7 F F'.split(), P(
 '69:.5 70:.5 72:.5 74:.5 72:1 72:1|77:1 76:.5 77:.5 72:1 -:1|70:.5 72:.5 70:.5 69:.5 67:1 67:1|76:1 74:.5 72:.5 70:1 -:1|'
 '67:.5 69:.5 70:.5 72:.5 74:1 76:1|79:1 76:.5 74:.5 72:1 70:1|69:.5 72:.5 77:.5 76:.5 77:1 81:1|77:1 72:.5 72:.5 77:1 -:1|'
 '69:.5 70:.5 72:.5 74:.5 72:1 72:1|75:1 74:.5 75:.5 72:1 -:1|74:.5 75:.5 77:.5 75:.5 74:1 70:1|82:1 81:.5 82:.5 77:1 -:1|'
 '81:.5 79:.5 77:.5 76:.5 77:1 72:1|79:.5 77:.5 76:.5 74:.5 76:1 79:1|77:1 81:.5 79:.5 77:1 72:1|77:1 -:3')
REFR = 'F F Bb F F Dm G7 C7 F F Bb D7 Gm C7 F F'.split(), P(
 '72:1 72:.5 72:.5 77:1 81:1|81:.5 79:.5 77:1 72:1 -:1|74:1 74:.5 74:.5 77:1 82:1|81:1.5 79:.5 77:1 72:1|'
 '72:1 72:.5 72:.5 77:1 81:1|81:.5 79:.5 77:1 74:1 -:1|74:.5 76:.5 77:.5 74:.5 79:1 71:1|72:1 -:3|'
 '72:1 72:.5 72:.5 77:1 81:1|81:.5 79:.5 77:1 72:1 -:1|74:1 77:1 82:1.5 81:.5|78:1.5 79:.5 81:2|'
 '82:1 82:.5 81:.5 79:1 74:1|76:.5 77:.5 79:.5 76:.5 82:1 79:1|81:1 79:.5 77:.5 76:1 79:1|77:1 -:3')
TRIO = 'Bb Bb Eb Bb Bb Gm C7 F7 Bb Bb7 Eb Eb Bb F7 Bb C7'.split(), P(
 '65:1.5 65:.5 62:1 65:1|58:1 62:1 65:2|67:1.5 67:.5 65:1 63:1|62:1 65:1 70:2|65:1.5 65:.5 62:1 65:1|70:1.5 69:.5 67:2|67:1 64:1 67:1 72:1|65:2 69:1 72:1|'
 '70:1.5 70:.5 69:1 70:1|68:1 65:1 62:2|67:1.5 67:.5 70:1 75:1|75:1 72:1 70:1 67:1|65:1 65:.5 65:.5 70:1 74:1|72:1 69:1 65:1 69:1|70:1 70:.5 70:.5 70:1 -:1|70:1 -:1 72:1 -:1')
FORM = [('i', INTRO), ('a', VERSE), ('b', REFR), ('t', TRIO), ('c', REFR)]

def build(key, S):
    rnd = random.Random(1810); st = {k: [] for k in ('lead', 'harm', 'ctr', 'comp', 'bass', 'drums', 'spark')}
    def N(g, t, d, m, v, p, h=.003): st[g].append((max(0, t + rnd.uniform(-h, h)), d, int(m), max(1, min(127, int(v + rnd.randint(-5, 5)))), p))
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
                    t = tb + e * E8; d = l * E8 * (.62 if l <= 1 else .8); v = 104 + (16 if e == 0 else 6 if e == 2 else -6 if e % 1 else 0)
                    if part == 'a':
                        N('lead', t, d, m, v, CLAR); N('lead', t, d, third(m), v - 18, CLAR)
                        if b >= 8: N('lead', t, d, m, v - 14, TPT)
                    elif part == 't': N('lead', t, d, m, v, TBN); N('lead', t, d, m, v - 12, HORN); N('harm', t, d, third(m), v - 20, TSAX)
                    else:
                        N('lead', t, d, m, v, TPT); N('harm', t, d, third(m), v - 8, TPT); N('lead', t, d, m, v - 26, BRASS); N('spark', t, d, m + 12 if m < 80 else m, 82, PICC if part == 'c' else CLAR)
                        if part == 'c': N('ctr', t, d, m - 12, 88, CHOIR); N('ctr', t, d, third(m) - 12, 78, CHOIR)
                    if XMAS: N('spark', t, max(d, .2), m if m >= 60 else m + 12, 86, GLOCK)
                    if l >= 1.5 and part in 'abc': N('lead', t - .05, .045, m - 1, 82, CLAR if part == 'a' else TPT, 0)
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
            N('bass', tb, E8 * .85, bass, 118, TUBA, .002); N('bass', tb + 2 * E8, E8 * .85, fi, 108, TUBA, .003)
            if b % 4 == 3 and nxt != root:
                nx = 24 + nxt + (12 if nxt < 5 else 0); s = -1 if nx > fi else 1; st['bass'].pop(); N('bass', tb + 2 * E8, E8 * .8, nx + 2 * s, 100, TUBA, .003); N('bass', tb + 3 * E8, E8 * .8, nx + s, 104, TUBA, .003)
            voic = sorted(48 + x if x >= 7 else 60 + x for x in tones)
            for q in (1, 3):
                for m in voic: N('comp', tb + q * E8, E8 * .38, m, 104, HORN, .004); N('comp', tb + q * E8, E8 * .4, m, 70, ACC, .004)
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
            soft = part == 't'                                                               # Marschtrommel: scharfer Nachschlag, Sechzehntel, Wirbel vor der Vier
            for q in (1, 3): D(tb + q * E8 - .022, 38, 44); D(tb + q * E8, 38, 112 if not soft else 80); D(tb + q * E8, 40, 70 if not soft else 30)
            for q, v in ((.5, 46), (1.5, 62), (2.5, 50), (3.5, 74)): D(tb + q * E8, 38, v if not soft else v - 16)
            if b % 4 == 3:
                for k in range(8): D(tb + (2 + k * .25) * E8, 38, 58 + k * 7)
            if part == 'c':
                for q in (1, 3): D(tb + q * E8, 39, 84); D(tb + q * E8 + .012, 39, 58)   # Zelt klatscht mit
            if b == 0: D(tb, 49, 108)
            if XMAS:                                                                         # Schellenkranz in Achteln, Glockenspiel doppelt die Melodie
                for q in range(4): D(tb + q * E8, 83, 92 if q % 2 == 0 else 72); D(tb + (q + .5) * E8, 83, 50)
            if b == nb - 1:
                for k in range(6): D(tb + (1 + k * .5) * E8, 38, 66 + k * 9)
        bar0 += nb
    assert bar0 == BARS; return st, BARS * BAR

XMAS = '--xmas' in sys.argv                      # Weihnachtsfassung: gleiche Laenge, gleiche Schleife

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); B.build = build; B.BOOST = dict(drums=1.35, lead=1.12, bass=1.05, ctr=.9); _r = B.room; B.room = lambda sec, seed=3: _r(.65, seed)
    total, f = B.mix('menu8', {}, out)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14.2 - float(r.split('I:')[-1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'treble=g=2.5:f=5000,volume={g - .3:.2f}dB,alimiter=limit=0.9:level=0:attack=3:release=60', '-c:a', 'libmp3lame', '-q:a', '3', f'{out}/bgm_menu8{"_xmas" if XMAS else ""}.mp3'], check=True); print('Schleife', total)
