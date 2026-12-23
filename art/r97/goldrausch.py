"""R101 Musik fuer Strecke 2: "Goldrausch-Ritt" - eigene Komposition: Wueste trifft Blaskapelle (gezupftes Gitarrenriff, Banjo, Pfeife, Trompeten, Tuba, Hufschlag, dazu verzerrte Rocker-Gitarren).
Form (148 bpm, 80 Takte, d-Moll/F-Dur): Riff 4 - Strophe 16 - Refrain 16 - Lagerfeuer 8 - Riff 4 - Strophe mit Fiedel 16 - Refrain einen Ganzton hoeher 16.
Aufruf: python3 art/r97/goldrausch.py ausgabe/"""
import sys, os, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import band as B
from band import ACC, TUBA, TPT, TBN, HORN, BRASS, GLOCK, STR, CHOIR, STEEL, CLEAN, MUTEG, OVER, DIST, NYL, PBASS, WHISTLE, FIDDLE, BANJO, TUBULAR
E8 = 60 / 148 / 2; BAR = 8 * E8; BARS = 80
MAJ, MIN, DOM = (0, 4, 7), (0, 3, 7), (0, 4, 7, 10)
CH = dict(Dm=(2, MIN), F=(5, MAJ), C=(0, MAJ), Gm=(7, MIN), A7=(9, DOM), B=(10, MAJ), Am=(9, MIN), C7=(0, DOM), D7=(2, DOM))
P = lambda s: [[(0 if n == '-' else int(n), float(l)) for n, l in (x.split(':') for x in b.split())] for b in s.split('|')]
RIFF = 'Dm Dm C A7'.split(), P('50:1 57:1 53:1 57:1 60:1 57:1 55:1 53:1|50:1 57:1 53:1 57:1 62:2 60:1 57:1|48:1 55:1 52:1 55:1 60:2 55:1 52:1|49:1 52:1 55:1 57:1 61:2 57:2')
VERSE = 'Dm Dm F C Gm Dm A7 A7 Dm Dm F C B Gm A7 Dm'.split(), P(
 '69:2 -:1 65:1 67:1 69:1 62:2|62:1 64:1 65:2 64:1 62:1 57:2|65:2 -:1 69:1 72:2 70:1 69:1|67:5 -:3|'
 '70:2 -:1 67:1 69:1 70:1 74:2|69:1 67:1 65:2 69:3 -:1|64:1 65:1 67:2 70:1 69:1 67:1 65:1|64:4 -:2 61:1 64:1|'
 '69:2 -:1 65:1 67:1 69:1 74:2|74:1 72:1 69:2 72:1 69:1 65:2|65:1 69:1 72:3 74:1 72:1 69:1|67:2 72:2 76:3 -:1|'
 '77:2 -:1 74:1 70:2 74:2|75:1 74:1 70:2 67:3 -:1|69:1 67:1 64:1 67:1 73:2 76:2|74:5 -:3')
REFR = 'F F C C B B F C7 F F C Dm Gm B C7 F'.split(), P(
 '77:2 72:1 77:2 79:1 81:2|81:1 79:1 77:2 72:3 -:1|79:2 76:1 79:2 81:1 82:2|82:1 81:1 79:2 76:3 -:1|'
 '82:2 77:1 82:2 84:1 86:2|86:1 84:1 82:1 81:1 82:2 77:2|81:3 77:3 72:2|79:3 76:1 72:4|'
 '77:2 72:1 77:2 79:1 81:2|84:3 81:1 77:3 -:1|84:2 79:1 84:2 86:1 88:2|89:3 86:1 81:3 -:1|'
 '86:2 82:1 79:2 82:1 86:2|86:1 84:1 82:2 86:1 84:1 82:2|84:2 82:1 79:1 76:2 79:2|77:4 -:4')
FEUER = 'B B F F Gm Gm A7 A7'.split(), P('74:3 70:1 77:4|77:1 74:1 70:2 74:3 -:1|72:3 69:1 77:4|81:1 77:1 72:2 69:3 -:1|70:3 74:1 79:4|79:1 77:1 74:2 70:3 -:1|73:2 76:2 79:2 81:2|82:1 81:1 79:1 76:1 73:2 69:2')
FORM = [('r', RIFF, 0), ('a', VERSE, 0), ('b', REFR, 0), ('j', FEUER, 0), ('r', RIFF, 0), ('v', VERSE, 0), ('c', REFR, 2)]

def build(key, S):
    rnd = random.Random(4901); st = {k: [] for k in ('lead', 'harm', 'ctr', 'comp', 'bass', 'drums', 'spark')}
    def N(g, t, d, m, v, p, h=.004): st[g].append((max(0, t + rnd.gauss(0, h)), d, int(m), max(1, min(127, int(v + rnd.gauss(0, 4)))), p))
    D = lambda t, n, v, h=.003: N('drums', t, .12, n, v, -1, h)
    bar0 = 0
    for part, (chs, mel), up in FORM:
        nb = len(chs)
        for b in range(nb):
            tb = (bar0 + b) * BAR; root, iv = CH[chs[b]]; root += up; tones = [(root + i) % 12 for i in iv]; big = part in 'bc'; stop = big and b == 15; assert abs(sum(l for _, l in mel[b]) - 8) < 1e-6, (part, b)
            def third(m):
                h = m - 3
                while h % 12 not in tones and h > m - 9: h -= 1
                return h
            e = 0
            for m, l in mel[b]:
                if m:
                    m += up; t = tb + e * E8; d = l * E8 * (.62 if l <= 1 else .88); v = 100 + (12 if e % 4 == 0 else 4 if e % 2 == 0 else 0)
                    if part == 'r': N('lead', t, d * 1.5, m, v + 10, OVER); N('lead', t, d * 1.5, m, v, CLEAN); N('lead', t, d * 1.4, m + 12, v - 14, MUTEG); N('harm', t, d, m + 12, 80, BANJO)
                    elif part in 'av':
                        if part == 'a': N('lead', t, d, m + 12, v, WHISTLE); N('lead', t, d * 1.2, m, v - 4, CLEAN)
                        else: N('lead', t, d * 1.08, m + 12, v, FIDDLE); N('lead', t, d, m, v - 6, TPT); N('harm', t, d, third(m), v - 8, TPT)
                        if part == 'a' and b >= 8: N('harm', t, d, third(m), v - 10, STEEL)
                    elif part == 'j': N('lead', t, d * 1.1, m, v - 4, ACC); N('lead', t, d, m + 12, v - 20, WHISTLE); N('harm', t, d, third(m), v - 20, STEEL)
                    else:
                        N('lead', t, d, m, v + 6, TPT); N('lead', t, d, m - 12, v - 8, TBN); N('harm', t, d, third(m), v - 2, TPT); N('spark', t, d, m, 82, GLOCK)
                        if part == 'c': N('ctr', t, d, m - 12, 94, CHOIR); N('spark', t, d, m, 70, FIDDLE)
                    if l >= 2 and part in 'bcv': N('lead', t - .04, .04, m - 1, 78, TPT, 0)
                e += l
            low = 24 + root % 12 + (12 if root % 12 < 4 else 0); fi = low + 7 if low + 7 <= 43 else low - 5; nx = CH[chs[(b + 1) % nb]][0] + up; nl = 24 + nx % 12 + (12 if nx % 12 < 4 else 0)
            voic = sorted(48 + x if x >= 5 else 60 + x for x in tones)
            if stop:
                for q in (0, 3, 4, 6):
                    for m in voic: N('comp', tb + q * E8, E8 * .6, m + 12, 112, BRASS)
                    N('bass', tb + q * E8, E8 * .6, low, 114, TUBA); D(tb + q * E8, 36, 116); D(tb + q * E8, 38, 106); D(tb + q * E8, 57, 80)
            else:
                for q, m, v in ((0, low, 116), (2, low, 84), (3, low, 92), (4, fi, 108), (6, fi, 86), (7, nl + (1 if nl < fi else -1), 96)) if part != 'j' else ((0, low, 108), (4, fi, 100)):
                    N('bass', tb + q * E8, E8 * (.7 if part != 'j' else 2.6), m, v, TUBA); N('bass', tb + q * E8, E8 * .8, m, v - 14, PBASS)
                for q in range(8):                                                                    # Galopp: Achtel plus zwei Sechzehntel
                    for off, vv in ((0, 78 if q % 2 == 0 else 60),) + (((.5, 52),) if q % 2 == 1 and part != 'j' else ()):
                        for j, m in enumerate(voic): N('comp', tb + (q + off) * E8 + j * .005, E8 * .42, m + (12 if m < 53 else 0), vv, STEEL if part != 'j' else NYL, .003)
                roll = [voic[0] + 12, voic[1] + 12, voic[2] + 12, voic[1] + 12, voic[2] + 12, voic[0] + 12, voic[1] + 12, voic[2] + 12]
                if part in 'vbc' or (part == 'a' and b >= 8):
                    for q in range(16 if big else 8): N('comp', tb + q * E8 * (.5 if big else 1), E8 * .4, roll[(q * 3) % 8], 62, BANJO)
                if part in 'bcvr' or (part == 'a' and b >= 8):                                          # Strassenrocker: Powerchords, im Refrain offen, sonst abgedaempft
                    pw = 36 + root % 12 + (12 if root % 12 < 4 else 0)
                    for q in ((0, 3, 4, 6, 7) if big else (0, 1, 2, 3, 4, 5, 6, 7)):
                        for m in (pw, pw + 7, pw + 12): N('comp', tb + q * E8, E8 * ((1.6 if q in (0, 4) else .8) if big else .42), m, 104 if big and q in (0, 4) else 88 if big else 74, DIST if big else MUTEG)
                if part == 'c' and b % 4 == 3:                                                         # kurzes Gitarren-Lick als Antwort
                    for k, m in enumerate((tones[0], tones[1], tones[2], tones[0] + 12, tones[2], tones[1])): N('ctr', tb + (5 + k * .5) * E8, E8 * .6, (60 if m >= 3 else 72) + m, 104, OVER)
                if big:
                    for q in (2, 6):
                        for m in voic: N('comp', tb + q * E8, E8 * .5, m + 12, 88, BRASS)
                    if b % 2 == 1:
                        for q in (5, 6, 7): N('ctr', tb + q * E8, E8 * .7, voic[(q - 5) % len(voic)] + 12, 104, TPT)
                    for m in voic: N('ctr', tb, E8 * 7.6, m, 70, STR)
                if part in 'jv' or (part == 'a' and b >= 8):
                    for m in voic: N('ctr', tb, E8 * 7.7, m, 66, STR)
                if part == 'r' and b % 2 == 0: N('spark', tb, 2.2, 62 + (up), 104, TUBULAR)
                if part == 'a' and b in (3, 7, 11): [N('ctr', tb + (5 + k) * E8, E8 * .8, 12 + voic[k % len(voic)], 100, TPT) for k in range(3)]
            if part == 'j':                                                                         # Lagerfeuer: nur Rassel, Klatschen, Hufe
                for q in range(8): D(tb + q * E8, 70, 70 if q % 2 == 0 else 48)
                for q in (0, 1.5, 2, 4, 5.5, 6): D(tb + q * E8, 76 if q % 2 == 0 else 77, 74)
                for q in (2, 6): D(tb + q * E8, 39, 84)
                D(tb, 36, 92); D(tb + 4 * E8, 36, 80)
            elif not stop:
                for q in ((0, 4) if part in 'r' else (0, 3, 4, 7) if not big else (0, 2, 4, 6)): D(tb + q * E8, 36, 116 if q in (0, 4) else 92)
                for q in (2, 6): D(tb + q * E8, 38, 112); D(tb + q * E8, 40, 60)
                for q in range(8):                                                                    # Zugbesen-Galopp auf der kleinen Trommel
                    D(tb + q * E8, 38, 42 if q % 2 == 0 else 34)
                    if q % 2 == 1: D(tb + (q + .5) * E8, 38, 46)
                    D(tb + q * E8, 46 if big and q % 2 == 1 else 42, 76 if q % 2 == 0 else 58)
                for q in (0, 1.5, 2, 4, 5.5, 6): D(tb + q * E8, 76 if q in (0, 4) else 77, 56)
                if big:
                    for q in range(8): D(tb + q * E8, 54, 60 if q in (2, 6) else 38)
            if b == 0 and part != 'r': D(tb, 49, 112)
            if big and b == 8: D(tb, 57, 100)
            if (b == nb - 1 and not stop) or (nb == 16 and b == 7):
                for k in range(8): D(tb + (4 + k * .5) * E8, (38, 38, 48, 48, 47, 45, 43, 41)[k], 74 + k * 6)
        bar0 += nb
    assert bar0 == BARS; return st, BARS * BAR

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); B.build = build; B.BOOST = dict(drums=1.5, lead=1.16, bass=1.12, ctr=.95, comp=.92); _r = B.room; B.room = lambda sec, seed=3: _r(1.2, seed)
    total, f = B.mix('canyon', {}, out)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14.2 - float(r.split('I:')[-1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'treble=g=1.5:f=6000,volume={g - .2:.2f}dB,alimiter=limit=0.9:level=0:attack=3:release=60', '-c:a', 'libmp3lame', '-q:a', '3', f'{out}/bgm_canyon.mp3'], check=True); print('alm', round(total, 6))
