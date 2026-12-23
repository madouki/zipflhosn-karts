"""R100 Musik fuer Strecke 1: "Almdorf-Galopp" - eigene Komposition, moderner Blaskapellen-Groove (Tuba-Riff, Schlagzeug, Ziach, Gitarre).
Form (152 bpm, 80 Takte): Riff 4 - Strophe 16 - Refrain 16 - Jodler-Teil 8 - Riff 4 - Strophe mit Oberstimme 16 - Refrain einen Ganzton hoeher 16.
Aufruf: python3 art/r97/almdorf.py ausgabe/"""
import sys, os, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import band as B
from band import ACC, TUBA, TPT, TBN, HORN, BRASS, CLAR, PICC, FLUTE, GLOCK, CHOIR, TSAX, STEEL, FBASS
E8 = 60 / 152 / 2; BAR = 8 * E8; BARS = 80
MAJ, MIN, DOM = (0, 4, 7), (0, 3, 7), (0, 4, 7, 10)
CH = dict(G=(7, MAJ), C=(0, MAJ), D=(2, MAJ), D7=(2, DOM), Em=(4, MIN), Am=(9, MIN), G7=(7, DOM), E7=(4, DOM), F=(5, MAJ))
P = lambda s: [[(0 if n == '-' else int(n), float(l)) for n, l in (x.split(':') for x in b.split())] for b in s.split('|')]
RIFF = 'G F C G'.split(), P('-:8|-:8|-:8|-:6 69:1 71:1')
VERSE = 'G G C G Em Am D7 D7 G G C G Am D7 G G'.split(), P(
 '67:1 71:1 74:1 -:1 74:1 76:1 74:2|71:1 74:1 79:2 78:1 76:1 74:2|76:1 -:1 76:1 79:1 -:1 76:1 72:2|74:3 71:1 74:2 -:2|'
 '71:1 -:1 71:1 76:1 -:1 74:1 71:2|72:1 71:1 69:2 72:1 76:1 -:2|78:1 -:1 78:1 76:1 74:1 72:1 69:2|74:4 -:1 69:1 71:1 72:1|'
 '67:1 71:1 74:1 -:1 74:1 76:1 74:2|71:1 74:1 79:2 81:1 79:1 78:2|79:1 -:1 76:1 79:1 -:1 84:1 79:2|83:3 79:1 74:2 -:2|'
 '84:1 -:1 83:1 81:1 -:1 79:1 76:2|78:1 76:1 74:1 72:1 69:1 72:1 78:2|79:1 -:1 74:1 71:1 -:1 74:1 79:2|79:2 -:3 74:1 76:1 78:1')
REFR = 'C C G G D D7 G G7 C C G E7 Am D7 G G'.split(), P(
 '79:3 76:3 79:2|84:3 83:1 81:2 79:2|83:3 79:3 74:2|71:1 74:1 79:4 -:2|78:3 74:3 78:2|81:3 79:1 78:2 76:2|74:3 71:3 74:2|79:4 77:2 74:2|'
 '79:3 76:3 79:2|84:3 86:1 88:2 84:2|83:3 79:3 83:2|80:3 83:1 86:2 88:2|88:3 84:3 81:2|78:1 79:1 81:1 84:1 83:1 81:1 78:2|79:3 74:3 71:2|79:4 -:4')
JODL = 'Em Em C C Am Am D D7'.split(), P(
 '64:1 71:1 76:2 71:1 79:1 76:2|76:1 71:1 79:2 78:1 76:1 71:2|67:1 72:1 76:2 72:1 79:1 76:2|76:1 79:1 84:2 83:1 79:1 76:2|'
 '69:1 72:1 76:2 72:1 81:1 76:2|81:1 79:1 76:1 72:1 76:2 69:2|66:1 69:1 74:2 78:1 74:1 81:2|81:1 78:1 74:1 78:1 81:1 84:1 83:1 81:1')
FORM = [('r', RIFF, 0), ('a', VERSE, 0), ('b', REFR, 0), ('j', JODL, 0), ('r', RIFF, 0), ('v', VERSE, 0), ('c', REFR, 2)]
TR = [(0, 7), (1.5, 7), (3, 10), (4, 12), (5.5, 7), (6, 5), (7, 6)]                                 # Tuba-Riff: Achtel, Halbton ueber dem Grundton -12

def build(key, S):
    rnd = random.Random(2412); st = {k: [] for k in ('lead', 'harm', 'ctr', 'comp', 'bass', 'drums', 'spark')}
    def N(g, t, d, m, v, p, h=.004): st[g].append((max(0, t + rnd.gauss(0, h)), d, int(m), max(1, min(127, int(v + rnd.gauss(0, 4)))), p))
    D = lambda t, n, v, h=.003: N('drums', t, .12, n, v, -1, h)
    bar0 = 0
    for sec, (part, (chs, mel), up) in enumerate(FORM):
        nb = len(chs)
        for b in range(nb):
            tb = (bar0 + b) * BAR; root, iv = CH[chs[b]]; root += up; tones = [(root + i) % 12 for i in iv]; big = part in 'bc'; stop = big and b == 15
            def third(m):
                h = m - 3
                while h % 12 not in tones and h > m - 9: h -= 1
                return h
            e = 0
            for i, (m, l) in enumerate(mel[b]):
                if m:
                    m += up; t = tb + e * E8; d = l * E8 * (.58 if l <= 1 else .86 if l < 4 else .93); v = 102 + (12 if e % 4 == 0 else 5 if e % 2 == 0 else 0)
                    if part in 'av':
                        N('lead', t, d, m, v, CLAR); N('lead', t, d, m, v - 16, ACC)
                        if part == 'v' or b >= 8: N('harm', t, d, third(m), v - 14, CLAR)
                        if part == 'v': N('spark', t, d, m + 12 if m < 82 else m, 80, PICC)
                    elif part == 'j':
                        N('lead', t, d, m, v, FLUTE); N('lead', t, d, m, v - 22, ACC)
                        if b >= 4: N('harm', t, d, third(m), v - 18, CLAR)
                    elif part == 'r': N('lead', t, d, m, v, TPT)
                    else:
                        N('lead', t, d, m, v + 4, TPT); N('lead', t, d, m - 12, v - 14, TSAX); N('harm', t, d, third(m), v - 6, TPT); N('spark', t, d, m, 84, GLOCK)
                        if part == 'c': N('ctr', t, d, m - 12, 92, CHOIR)
                    if l >= 3 and part != 'j':                                                       # Vorschlag und Triller auf langen Toenen
                        N('lead', t - .045, .04, m - 1, 80, CLAR if part in 'avr' else TPT, 0)
                e += l
            low = 24 + root % 12 + (12 if root % 12 < 4 else 0)
            if stop:                                                                                # Schluss-Schlaege mit der ganzen Kapelle
                for q in (4, 5.5, 7):
                    for m in tones: N('comp', tb + q * E8, E8 * .6, 60 + m if m < 8 else 48 + m, 112, BRASS)
                    N('bass', tb + q * E8, E8 * .6, low, 114, TUBA); D(tb + q * E8, 36, 116); D(tb + q * E8, 38, 108); D(tb + q * E8, 57, 84)
            # Tuba und E-Bass: Riff im Vorspiel und in der Strophe, Lauf im Refrain
            if part in 'rav':
                for i, (q, o) in enumerate(TR):
                    n = TR[i + 1][0] if i + 1 < len(TR) else 8; m = low + o - 7
                    if m < 26: m += 12
                    N('bass', tb + q * E8, (n - q) * E8 * .72, m, 116 if q in (0, 4) else 100, TUBA); N('bass', tb + q * E8, (n - q) * E8 * .7, m, 92, FBASS)
            elif not stop:
                fi = low + 7 if low + 7 <= 43 else low - 5; nx = CH[chs[(b + 1) % nb]][0] + up; nl = 24 + nx % 12 + (12 if nx % 12 < 4 else 0)
                for q, m, v in ((0, low, 116), (2, low, 90), (3, fi, 98), (4, low, 110), (6, fi, 100), (7, nl + (1 if nl < fi else -1), 96)):
                    N('bass', tb + q * E8, E8 * .8, m, v, TUBA); N('bass', tb + q * E8, E8 * .8, m, v - 20, FBASS)
            voic = sorted(48 + x if x >= 6 else 60 + x for x in tones)
            if not stop:
                for q in (1, 3, 5, 7) if part != 'j' else (2, 6):                                    # Ziach und Hoerner nachschlagend
                    for m in voic: N('comp', tb + q * E8, E8 * .42, m, 88 if q in (3, 7) else 98, ACC); N('comp', tb + q * E8, E8 * .4, m, 74, HORN)
                for q in range(8):                                                                  # Gitarre laeuft in Achteln durch
                    for j, m in enumerate(voic): N('comp', tb + q * E8 + j * .006, E8 * (.8 if q % 2 == 0 else .4), m + (12 if m < 55 else 0), 74 if q % 2 == 0 else 54, STEEL, .003)
                if big and b % 2 == 1:                                                              # Blechsatz antwortet
                    for q, l in ((5, .7), (6, 1.6)):
                        for m in voic: N('ctr', tb + q * E8, l * E8, m + 12, 96, BRASS)
                if part == 'v' and b % 4 == 3:
                    for k, m in enumerate((tones[0], tones[1], tones[2], tones[0] + 12)): N('ctr', tb + (4 + k) * E8, E8 * .7, 60 + m if 60 + m < 84 else 48 + m, 98, TBN)
                if big: g = [48 + x if x >= 4 else 60 + x for x in tones]; N('ctr', tb, E8 * 3.6, g[1], 84, TBN); N('ctr', tb + 4 * E8, E8 * 3.4, g[2 if b % 2 else 0], 84, TBN)
                if part == 'j':
                    for m in voic: N('ctr', tb, E8 * 7.6, m, 62, CHOIR)
            # Schlagzeug
            if stop: bar_last = True
            elif part == 'j':
                for q in range(8): D(tb + q * E8, 42, 74 if q % 2 == 0 else 52)
                D(tb, 36, 104); D(tb + 3 * E8, 36, 78); D(tb + 4 * E8, 36, 96)
                for q in (2, 6): D(tb + q * E8, 37, 100); D(tb + q * E8 + .01, 39, 74)
            else:
                kick = (0, 2, 4, 6) if big else (0, 3, 4, 7)
                for q in kick: D(tb + q * E8, 36, 116 if q in (0, 4) else 94)
                for q in (2, 6): D(tb + q * E8, 38, 112); D(tb + q * E8, 40, 58)
                for q in range(8): D(tb + q * E8, 46 if big and q % 2 == 1 else 42, (66 if q % 2 == 1 else 80) if not big else (84 if q % 2 == 1 else 58))
                for q, v in ((1.5, 34), (3.5, 40), (5.5, 32)): D(tb + q * E8, 38, v)
                if big or (part == 'v' and b >= 8): D(tb + 2 * E8 + .012, 39, 72); D(tb + 6 * E8 + .012, 39, 78)
                for q in range(16): D(tb + q * E8 / 2, 54 if big else 70, 44 if q % 4 == 2 else 26)
            if b == 0 and part != 'r': D(tb, 49, 112); D(tb, 57, 70)
            if big and b == 8: D(tb, 49, 100)
            if b == nb - 1 and not stop or (nb == 16 and b == 7):
                for k in range(8): D(tb + (4 + k * .5) * E8, (38, 38, 48, 48, 47, 45, 43, 41)[k], 74 + k * 6)
        bar0 += nb
    assert bar0 == BARS; return st, BARS * BAR

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); B.build = build; B.BOOST = dict(drums=1.5, lead=1.16, bass=1.12, ctr=.95, comp=.92); _r = B.room; B.room = lambda sec, seed=3: _r(.7, seed)
    total, f = B.mix('alm', {}, out)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14.2 - float(r.split('I:')[-1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'treble=g=1.5:f=6000,volume={g - .2:.2f}dB,alimiter=limit=0.9:level=0:attack=3:release=60', '-c:a', 'libmp3lame', '-q:a', '3', f'{out}/bgm_alm.mp3'], check=True); print('alm', round(total, 6))
