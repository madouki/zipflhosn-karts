"""Zipflhosn Karts R97: Die eigenen Kompositionen aus art/r61/chiptune.mjs, neu arrangiert fuer echte Instrumente.
Noten: songs.json (Export der SONGS-Tabelle). Klang: MuseScore General (MIT-Lizenz) ueber fluidsynth, Mischung hier.
Form je Durchgang: A (Solo) - B (Tutti) - A' (Duett in Terzen, Gegenstimme) - B' (volle Besetzung). Schleife ist exakt:
der Nachklang wird auf den Anfang gefaltet, dahinter haengt der kopierte Kopf fuer die Ueberblendung im Spiel (BGM_LOOP).
Aufruf: python3 art/r97/band.py songs.json ausgabe/ [stueck ...]"""
import json, sys, subprocess, os, random, warnings
import numpy as np, mido
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
warnings.filterwarnings('ignore'); SR = 44100; SF = '/usr/share/sounds/sf3/MuseScore_General_Full.sf3'   # MuseScore General (MIT), apt: musescore-general-soundfont
# GM-Programme (0-basiert)
ACC, TUBA, TPT, TBN, HORN, BRASS, CLAR, PICC, FLUTE, GLOCK, XYLO, STEELD, MARIMBA = 21, 58, 56, 57, 60, 61, 71, 72, 73, 9, 13, 114, 12
STR, PIZZ, CHOIR, ORGAN, REED, DRAWB, HARPSI, CELESTA, TUBULAR, TIMP, VIBES, PIANO, TSAX = 48, 45, 52, 19, 20, 16, 6, 8, 14, 47, 11, 0, 66
NYL, STEEL, CLEAN, MUTEG, OVER, DIST, FBASS, PBASS, UPR, SYBASS, SAW, SQUARE, PAD, WHISTLE, FIDDLE, BANJO = 24, 25, 27, 28, 29, 30, 33, 34, 32, 38, 81, 80, 89, 78, 110, 105
# lead1/lead2: Melodie in A bzw. B; harm: zweite Stimme; ctr: Gegenstimme (lange Toene); comp: Nachschlag; bass; drums
ARR = {
 'menu8': dict(lead1=[CLAR], lead2=[TPT, ACC], harm=TPT, ctr=HORN, comp=[(ACC, 'pah'), (NYL, 'pah')], bass=(TUBA, 'polka'), drums='polka', spark=GLOCK),
 'alm': dict(lead1=[ACC], lead2=[TPT, ACC], harm=TPT, ctr=TBN, comp=[(STEEL, 'gallop'), (BRASS, 'hits')], bass=(PBASS, 'drive'), bass2=(TUBA, 'polka'), drums='rockpolka', spark=XYLO),
 'polka': dict(lead1=[TPT], lead2=[CLAR, ACC], harm=TPT, ctr=TBN, comp=[(ACC, 'pah'), (HORN, 'pah')], bass=(TUBA, 'polka'), drums='polka', spark=PICC),
 'canyon': dict(lead1=[WHISTLE], lead2=[TPT], harm=TPT, ctr=STR, comp=[(NYL, 'gallop'), (CLEAN, 'chop')], bass=(PBASS, 'gallop'), drums='rock', spark=TUBULAR),
 'neon': dict(lead1=[TPT, ACC], lead2=[PICC, TPT, SQUARE], harm=TPT, ctr=TBN, comp=[(ACC, 'pah'), (BRASS, 'hits')], bass=(TUBA, 'polka'), bass2=(SYBASS, 'drive'), drums='rockpolka', spark=GLOCK),   # R157 Schnellpolka mit Neon-Bass statt Dance (Nutzerwunsch)
 'lobby': dict(lead1=[TSAX], lead2=[TPT, TSAX], harm=TPT, ctr=TBN, comp=[(PIANO, 'boogie'), (BRASS, 'hits')], bass=(UPR, 'walk'), drums='swing', spark=XYLO),
 'gothic8': dict(lead1=[HARPSI], lead2=[STR, ORGAN], harm=HARPSI, ctr=CHOIR, comp=[(MUTEG, 'gallop'), (ORGAN, 'pad')], bass=(PBASS, 'drive'), drums='rock', spark=TUBULAR),
 'space': dict(lead1=[SAW], lead2=[OVER, SAW], harm=SAW, ctr=STR, comp=[(MUTEG, 'gallop'), (PAD, 'pad')], bass=(SYBASS, 'drive'), drums='rock', spark=SQUARE),
 'beach': dict(lead1=[STEELD, TPT], lead2=[TPT, TSAX], harm=TPT, ctr=TBN, comp=[(CLEAN, 'offsyn'), (BRASS, 'hits')], bass=(FBASS, 'walk'), drums='ska', spark=MARIMBA),   # R144
 'ice': dict(lead1=[XYLO, CLAR], lead2=[PICC, STR], harm=CLAR, ctr=HORN, comp=[(PIZZ, 'pah'), (BRASS, 'hits')], bass=(TUBA, 'polka'), bass2=(PBASS, 'drive'), drums='schlitten', spark=GLOCK),   # R143 Schnellpolka
 'dome': dict(lead1=[TPT, ORGAN], lead2=[PICC, TPT, ORGAN], harm=TPT, ctr=CHOIR, comp=[(ACC, 'pah'), (BRASS, 'hits')], bass=(TUBA, 'polka'), bass2=(PBASS, 'drive'), drums='rockpolka', spark=TUBULAR),   # R157 Schnellpolka mit Orgel und Trompeten (Nutzerwunsch)
 'choco': dict(lead1=[TPT, CLAR], lead2=[PICC, TPT, ACC], harm=TPT, ctr=TBN, comp=[(ACC, 'pah'), (BRASS, 'hits')], bass=(TUBA, 'polka'), bass2=(PBASS, 'drive'), drums='rockpolka', spark=XYLO),   # R156 Schnellpolka statt Swing (Nutzerwunsch)
 'lava': dict(lead1=[BRASS, HORN], lead2=[TPT, STR], harm=TPT, ctr=CHOIR, comp=[(MUTEG, 'gallop'), (BRASS, 'hits')], bass=(PBASS, 'gallop'), bass2=(TUBA, 'polka'), drums='schmiede', spark=TUBULAR),   # R144
 'uhr': dict(lead1=[CLAR, XYLO], lead2=[TPT, ACC], harm=TPT, ctr=HORN, comp=[(ACC, 'pah'), (PIZZ, 'pah')], bass=(TUBA, 'polka'), drums='polka', spark=GLOCK),   # R123 Kuckucks-Galopp
 'kirmes': dict(lead1=[TPT, REED], lead2=[PICC, BRASS, REED], harm=TPT, ctr=TBN, comp=[(ACC, 'pah'), (BRASS, 'hits')], bass=(TUBA, 'polka'), bass2=(PBASS, 'drive'), drums='rockpolka', spark=GLOCK),   # R143 Galopp
}

# Schneidiger (Nutzerwunsch): schnelleres Tempo, kuerzer gestossen; bei LIFT steigt der letzte Durchgang einen Ganzton
TEMPO = dict(gothic8=168, polka=162, space=168, beach=152, ice=168, dome=176, choco=174, lava=178, kirmes=180, alm=164, canyon=168, neon=168, lobby=144)
LIFT = {'neon', 'gothic8', 'canyon', 'polka', 'alm', 'kirmes', 'lobby', 'choco', 'beach', 'space', 'lava', 'ice', 'dome'}
def build(key, S):
    S = dict(S, bpm=TEMPO.get(key, S['bpm']))
    A = ARR[key]; rnd = random.Random(key); per = S['meter']; e8 = 30 / S['bpm']; bar = per * e8; sec = 8 * bar
    reps = max(2, int(np.ceil(56 / (sec * 2)))); order = [(s, i) for i in range(reps) for s in 'AB']; total = len(order) * sec
    st = {k: [] for k in ('lead', 'harm', 'ctr', 'comp', 'bass', 'drums', 'spark')}   # (t, dauer, note, vel, prog)
    sw = 0 if key == 'choco' else S.get('swing') or 0   # R156: gerade Achtel
    def at(t0, e):
        i = int(np.floor(e)); return t0 + i * e8 + ((sw - .5) * 2 * e8 if sw and i % 2 else 0) + (e - i) * e8
    def N(g, t, d, m, v, p, hum=.005): st[g].append((max(0, t + rnd.uniform(-hum, hum)), d, int(m), int(np.clip(v + rnd.randint(-5, 5), 1, 127)), p))
    D = lambda t, n, v, hum=.003: N('drums', t, .12, n, v, -1, hum)
    for si, (s, rep) in enumerate(order):
        X = S[s]; t0 = si * sec; full = rep % 2 == 1 or s == 'B'; big = rep % 2 == 1
        leads = A['lead1'] if s == 'A' else A['lead2']
        if s == 'A' and big: leads = A['lead1'] + A['lead2'][:1]
        for b in range(8):
            tb = t0 + b * bar; c = X['ch'][b]; iv = c['iv']; root = c['root']; tones = [60 + root + i for i in iv]
            nxt = X['ch'][(b + 1) % 8]['root'] if b < 7 else S['A' if s == 'B' else 'B']['ch'][0]['root']
            # ---- Melodie mit Phrasierung: Betonung auf der Eins, kurze Achtel, gebundene lange Toene, Verzierung vor langen Noten
            for q, n in enumerate(X['mel'][b]):
                acc = 14 if n['t'] == 0 else 6 if n['t'] % 4 == 0 else 0
                dur = n['len'] * e8 * (.64 if n['len'] == 1 else .85); t = at(tb, n['t'])
                for li, p in enumerate(leads):
                    m = n['m']
                    if p in (TPT, TBN, HORN, BRASS, TSAX, OVER, ORGAN, STR) and m > 84: m -= 12
                    if p in (TSAX, HORN, BRASS): m -= 12
                    if p in (WHISTLE, PICC, GLOCK, CELESTA) and m < 72: m += 12
                    if n['len'] >= 3 and li == 0 and rnd.random() < .5 and t > .1: N('lead', t - .055, .05, m - 1 if (m - 1 - root) % 12 != 1 else m - 2, 74 + acc, p, 0)
                    N('lead', t, dur, m, (96 if li == 0 else 74) + acc, p)
                if big:                                                     # zweite Stimme: naechster Akkordton mind. eine kleine Terz darunter
                    m = n['m'] - (12 if n['m'] > 86 else 0); h = m - 3
                    while (h - root) % 12 not in [i % 12 for i in iv] and h > m - 10: h -= 1
                    N('harm', t, dur, h, 78 + acc, A['harm'])
                if s == 'B' and big and n['len'] >= 2: N('spark', t, dur, n['m'] + (12 if n['m'] < 80 else 0), 70, A['spark'])
            # Gegenstimme: Septim/Terz-Linie in langen Toenen
            if full:
                g = 55 + (root + iv[1 if b % 2 == 0 else -1]) % 12 - (12 if A['ctr'] in (TBN, HORN) and (root + iv[1]) % 12 > 8 else 0)
                half = per / 2; N('ctr', tb, half * e8 * .95, g, 72, A['ctr']); N('ctr', at(tb, int(half)), (per - int(half)) * e8 * .95, g + (2 if (g + 2 - root) % 12 in [i % 12 for i in iv] else 0), 68, A['ctr'])
            # ---- Begleitung
            for ci, (p, kind) in enumerate(A['comp']):
                if ci == 1 and not full: continue
                low = [m - 12 if m > 66 else m for m in tones]
                def ch(e, ln, v, ms=None):
                    for i, m in enumerate(ms or low): N('comp', at(tb, e) + (i * .008 if p in (NYL, STEEL, CLEAN) else 0), ln * e8, m, v, p, .003)
                if kind == 'pah':
                    for e in ((2, 6) if per == 8 else (2, 4)): ch(e, .8, 82)
                    if per == 8 and big: ch(7, .5, 62)
                elif kind == 'swingpah':
                    for e in (1, 2, 5, 6): ch(e, .6, 78 if e % 2 == 0 else 58)
                elif kind == 'gallop':
                    ms = [root + 48, root + 55] if p == MUTEG else low
                    for q in range(0, per, 2): ch(q, .7, 84, ms); ch(q + 1, .4, 60, ms); ch(q + 1.5, .4, 70, ms)
                elif kind == 'chop':
                    for e in (2, 6): ch(e, .5, 76)
                elif kind == 'offsyn':
                    for e in range(1, per, 2): ch(e, .55, 72)
                elif kind == 'hits':
                    ch(0, .5, 88); ch(3, .45, 80)
                    if b % 4 == 3: ch(6, .45, 86); ch(7, .7, 92)
                elif kind == 'boogie':
                    for e in range(per): ch(e, .5, 80 if e % 2 == 0 else 60, [root + 60, root + 67 if e % 4 < 2 else root + 69])
                elif kind == 'calypso':
                    for e in (1, 3, 4, 6, 7): ch(e, .5, 72 if e != 4 else 60)
                elif kind == 'power':
                    pw = [root + 40 + (12 if root < 0 else 0), root + 47, root + 52]
                    for q in range(0, per, 2): ch(q, .9, 88, pw); ch(q + 1, .4, 76, pw); ch(q + 1.5, .4, 80, pw)
                elif kind == 'pad': ch(0, per * .98, 58)
                elif kind == 'arp':
                    for k in range(per): N('comp', at(tb, k), e8 * .9, tones[k % len(tones)] + (12 if (k // len(tones)) % 2 else 0), 64, p)
            # ---- Bass mit Durchgangston zum naechsten Akkord
            for bp, kind in [A['bass']] + ([A['bass2']] if A.get('bass2') and full else []):
                bm = 36 + root
                if bp in (PBASS, FBASS, UPR, SYBASS) and bm < 28: bm += 12
                fi = bm + 7 if bm + 7 <= 47 else bm - 5; nb = 36 + nxt; lead_in = nb - 1 if nb > bm else nb + 1; v = 100
                B = lambda e, m, ln=1, vv=v: N('bass', at(tb, e), ln * e8 * .76, m, vv, bp, .003)
                if kind == 'polka':
                    B(0, bm, 1.5); B(4, fi, 1.5, 92)
                    if b % 2 == 1: B(6, lead_in + (2 if nb < bm else -2), .9, 80); B(7, lead_in, .9, 86)
                elif kind == 'waltz': B(0, bm if b % 2 == 0 else fi, 1.8)
                elif kind == 'drive':
                    for e in range(per): B(e, bm + 12 if e % 4 == 3 else bm, .85, 104 if e % 2 == 0 else 86)
                    if b % 4 == 3: st['bass'].pop(); B(7, lead_in, .85, 98)
                elif kind == 'gallop':
                    for q in range(0, per, 2): B(q, bm, .8, 104); B(q + 1, bm, .4, 84); B(q + 1.5, bm + (12 if q % 4 == 2 else 0), .4, 90)
                elif kind == 'walk':
                    for q, m in enumerate([bm, bm + iv[1], bm + 7, lead_in]): B(q * 2, m, 1.8, 98)
                elif kind == 'calypso': B(0, bm, 1.6); B(3, fi, .9, 90); B(4, bm + 12 if bm < 40 else bm, 1.6); B(7, lead_in, .8, 86)
                elif kind == 'long': B(0, bm, per * .98, 92)
            # ---- Schlagzeug (GM: 36 Kick, 38 Snare, 40 El.Snare, 42/46 HiHat, 49/57 Crash, 51 Ride, 54 Tamb, 56 Cowbell, 39 Clap)
            k = A['drums']; last = b == 7; mid = b == 3
            if b == 0: D(tb, 49 if si % 2 == 0 else 57, 92)
            if k in ('polka', 'rockpolka', 'schlitten'):
                rk = k != 'polka'
                if k == 'schlitten':
                    for e in range(8): D(at(tb, e), 54, 82 if e % 2 == 0 else 54)
                for e in (0, 4): D(at(tb, e), 36, 112)
                for e in (2, 6): D(at(tb, e), 38, 104 if rk else 84)
                if rk:
                    D(at(tb, 5), 36, 84)
                    for e in range(8): D(at(tb, e), 42, 78 if e % 2 == 0 else 58)
                else:
                    for e in (2, 6): D(at(tb, e), 42, 70)
                    for e in (3, 7): D(at(tb, e), 38, 40)
                if big and k != 'schlitten':
                    for e in range(1, 8, 2): D(at(tb, e), 54, 72)
            elif k == 'rock':
                for e in (0, 3, 4): D(at(tb, e), 36, 112 if e != 3 else 86)
                for e in (2, 6): D(at(tb, e), 38, 110)
                for e in range(8): D(at(tb, e), 51 if big and s == 'B' else 42, 80 if e % 2 == 0 else 60)
                D(at(tb, 7), 46, 62)
            elif k == 'ska':
                for e in (0, 4): D(at(tb, e), 36, 112)
                for e in (2, 6): D(at(tb, e), 38, 108)
                for e in range(1, 8, 2): D(at(tb, e), 42, 82)
                if full:
                    for e in range(8): D(at(tb, e), 70, 62 if e % 2 else 44)
                if big: D(at(tb, 3), 63, 80); D(at(tb, 6), 64, 84); D(at(tb, 7), 63, 88)
            elif k == 'schmiede':
                for e in (0, 3, 4): D(at(tb, e), 36, 114 if e != 3 else 90)
                for e in (2, 6): D(at(tb, e), 38, 112)
                for e in range(8): D(at(tb, e), 42, 78 if e % 2 == 0 else 54)
                for e in (0, 4) if not full else (0, 3, 4, 6): D(at(tb, e), 53, 116); D(at(tb, e), 56, 84)   # Amboss
                if b % 2: D(at(tb, 6), 47, 92); D(at(tb, 7), 43, 100)
            elif k == 'metal':
                for q in range(0, 8, 2): D(at(tb, q), 36, 112); D(at(tb, q + 1), 36, 88); D(at(tb, q + 1.5), 36, 94)
                for e in (2, 6): D(at(tb, e), 38, 116)
                for e in range(0, 8, 2): D(at(tb, e), 57 if big and s == 'B' and e % 4 == 0 else 42, 78)
            elif k == 'dance':
                for e in range(0, 8, 2): D(at(tb, e), 36, 120); D(at(tb, e + 1), 46, 78)
                for e in (2, 6): D(at(tb, e), 39, 104); D(at(tb, e), 40, 84)
                if full:
                    for e in range(16): D(at(tb, e / 2), 42, 46 if e % 2 else 34)
            elif k == 'swing':
                for e in (0, 4): D(at(tb, e), 36, 98); D(at(tb, e), 51, 84)
                for e in (2, 6): D(at(tb, e), 38, 90); D(at(tb, e), 51, 92); D(at(tb, e), 44, 70)
                for e in (3, 7): D(at(tb, e), 51, 66)
                if big: D(at(tb, 5), 38, 48)
            elif k == 'waltz':
                D(tb, 36, 104)
                for e in (2, 4): D(at(tb, e), 38, 66); D(at(tb, e), 42, 72)
                if big: D(at(tb, 5), 54, 66)
            elif k == 'sleigh':
                D(tb, 36, 84)
                for e in range(per): D(at(tb, e), 54, 74 if e % 2 == 0 else 48)
                if full:
                    for e in (2, 4): D(at(tb, e), 38, 40)
            elif k == 'calypso':
                for e in (0, 3, 4): D(at(tb, e), 36, 100 if e != 3 else 78)
                D(at(tb, 6), 38, 84)
                for e in range(8): D(at(tb, e), 70, 70 if e % 2 else 52)
                for e in (0, 3, 6): D(at(tb, e), 56, 58)
                for e, n in ((2, 63), (5, 64), (7, 63)): D(at(tb, e), n, 78)
            elif k == 'epic':
                D(tb, 36, 112); N('spark', tb, bar * .9, 36 + root if root < 8 else 24 + root, 96, TIMP)
                if b % 2: D(at(tb, 4), 36, 96); D(at(tb, 6), 41, 88)
                if full:
                    for e in (4,): D(at(tb, e), 38, 92)
                    for e in range(8): D(at(tb, e), 42, 50 if e % 2 == 0 else 34)
            if last and k not in ('sleigh',):                                # Auftakt-Fill in den naechsten Teil
                f = [38, 38, 48, 47, 45, 43] if per == 8 else [38, 47, 45, 43]; s0 = per - len(f) * .5
                for i, n in enumerate(f): D(at(tb, s0 + i * .5) if not sw else tb + (s0 + i * .5) * e8, n, 78 + i * 7)
            elif mid and big: D(at(tb, per - 1), 38, 88); D(at(tb, per - .5), 38, 96)
    if key == 'uhr':                                                             # Tick-Tack durchgehend, Kuckuck auf der Okarina an den Rufstellen
        for q in range(int(round(total / (2 * e8)))): D(q * 2 * e8, 76 if q % 2 == 0 else 77, 104 if q % 4 == 0 else 88, 0); q % 4 == 0 and D(q * 2 * e8, 75, 60, 0)
        for si, (s, rep) in enumerate(order):
            for b, a1, a2 in ((0, 86, 83), (2, 86, 84)) if s == 'A' else ((4, 83, 79), (5, 83, 80)):
                for e in (0, 4): N('spark', si * sec + b * bar + e * e8, .8 * e8, a1, 118, 79, 0); N('spark', si * sec + b * bar + (e + 1) * e8, 1.7 * e8, a2, 110, 79, 0)
    if key in LIFT:
        t1 = (reps - 1) * 2 * sec
        for g in st:
            if g != 'drums': st[g] = [(t, d, m + (2 if t > t1 - .07 else 0), v, p) for t, d, m, v, p in st[g]]
    return st, total

def synth(notes, total, name, tmp, drums=False):
    """Eine Spur: je Programm ein Kanal, fluidsynth trocken, danach eigener Raum."""
    progs = sorted({n[4] for n in notes}); mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
    ev = []; chan = {}
    for i, p in enumerate(progs):
        c = 9 if p == -1 else [x for x in range(16) if x != 9][i]; chan[p] = c
        if p != -1: ev.append((0, 0, mido.Message('program_change', channel=c, program=p)))
    for t, d, m, v, p in notes: c = chan[p]; ev.append((t, 2, mido.Message('note_on', channel=c, note=m, velocity=v))); ev.append((t + d, 1, mido.Message('note_off', channel=c, note=m)))
    last = 0
    for t, _, msg in sorted(ev, key=lambda x: (x[0], x[1])): tk = int(round(t * 960)); msg.time = tk - last; last = tk; tr.append(msg)
    tr.append(mido.MetaMessage('end_of_track', time=int(3 * 960)))
    f = f'{tmp}/{name}.mid'; mid.save(f); w = f'{tmp}/{name}.wav'
    subprocess.run(['fluidsynth', '-ni', '-R', '0', '-C', '0', '-g', '.5', '-r', str(SR), '-O', 'float', '-F', w, SF, f], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    x = wavfile.read(w)[1].astype(np.float32); n = int((total + 2.5) * SR); y = np.zeros((n, 2), np.float32); y[:min(n, len(x))] = x[:n]; return y
def hp(x, f): return sosfilt(butter(2, f, 'hp', fs=SR, output='sos'), x, axis=0)
def lp(x, f): return sosfilt(butter(2, f, 'lp', fs=SR, output='sos'), x, axis=0)
def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-9)
def width(x, pan=0., w=1.):
    m = x.mean(1); s = (x[:, 0] - x[:, 1]) / 2 * w; return np.stack([(m + s) * np.cos((pan + 1) * np.pi / 4) * 1.414, (m - s) * np.sin((pan + 1) * np.pi / 4) * 1.414], 1)
def room(sec=1.3, seed=3):
    r = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR; h = r.normal(size=(n, 2)) * np.exp(-t * 6.9 / sec)[:, None]; h[:int(.012 * SR)] = 0; h = lp(hp(h, 250), 6500); return h / np.sqrt((h ** 2).sum(0))
def comp(x, thr=-16, ratio=3, a=.008, r=.14):
    e = np.abs(x).max(1); hop = 64; e = e[:len(e) // hop * hop].reshape(-1, hop).max(1); g = np.empty(len(e)); s = 0; ka = np.exp(-hop / SR / a); kr = np.exp(-hop / SR / r)
    for i, v in enumerate(e): k = ka if v > s else kr; s = k * s + (1 - k) * v; db = 20 * np.log10(s + 1e-9); g[i] = 10 ** (-max(0, db - thr) * (1 - 1 / ratio) / 20)
    return x * np.interp(np.arange(len(x)), np.arange(len(g)) * hop, g)[:, None]
BOOST = dict(drums=1.22, lead=1.08)                                                                   # Zusatzpegel je Spur (blasmusik.py)
def mix(key, S, out):
    tmp = f'{out}/tmp_{key}'; os.makedirs(tmp, exist_ok=True); st, total = build(key, S); T = {k: synth(v, total, k, tmp) for k, v in st.items() if v}
    lev = dict(lead=.105, harm=.05, ctr=.042, comp=.06, bass=.1, drums=.1, spark=.028); pan = dict(lead=0, harm=.35, ctr=-.4, comp=-.15, bass=0, drums=0, spark=.5); hpf = dict(lead=170, harm=200, ctr=140, comp=180, bass=32, drums=28, spark=60 if key in ('dome', 'lava') else 300)
    snd = dict(lead=.22, harm=.26, ctr=.34, comp=.16, bass=.02, drums=.1, spark=.35); wet = 0; bus = 0
    long = key in ('gothic8', 'canyon', 'space'); h = room(1.7 if long else .85)
    for k, x in T.items():
        a = np.abs(x).max(1); act = x[a > a.max() * .02]; x = width(hp(x, hpf[k]), pan[k], 1.0 if k != 'bass' else .3) / rms(act) * lev[k] * BOOST.get(k, 1)
        if k == 'bass': x = np.tanh(x * 2.2) / 2.2 * 1.12
        if k == 'drums':
            x = comp(x, -14, 2.5, .004, .09) * 1.25
        bus = bus + x; wet = wet + x * snd[k] * (1.5 if long else 1)
    bus = bus + np.stack([fftconvolve(wet[:, i], h[:, i])[:len(bus)] for i in (0, 1)], 1)
    n = int(round(total * SR)); y = bus[:n].copy(); tail = bus[n:]; y[:len(tail)] += tail                 # exakte Schleife
    y3 = np.concatenate([y[-SR:], y, y[:4 * SR]]); y3 = hp(y3, 28); air = hp(y3, 7000) * .22; y3 = y3 + air
    y3 = comp(y3 / rms(y3) * .14, -13, 2.2, .02, .2); y3 = np.tanh(y3 / rms(y3) * .135); y3 *= .84 / np.abs(y3).max()
    z = y3[SR:SR + n + int(3.2 * SR)]; f = f'{out}/bgm_{key}.wav'; wavfile.write(f, SR, (z * 32767).astype(np.int16)); return total, f
if __name__ == '__main__':
    songs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); rep = {}
    for k in sys.argv[3:] or ARR:
        total, f = mix(k, songs[k], out); r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; lufs = float(r.split('I:')[-1].split('LUFS')[0]); g = -14.2 - lufs
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'treble=g=1.5:f=5500,volume={g - .15:.2f}dB,alimiter=limit=0.9:level=0:attack=3:release=60', '-c:a', 'libmp3lame', '-q:a', '3', f'{out}/bgm_{k}.mp3'], check=True); rep[k] = total; print(k, round(total, 2), 's', lufs, 'LUFS', os.path.getsize(f'{out}/bgm_{k}.mp3') // 1024, 'KB', flush=True)
    json.dump(rep, open(f'{out}/loops.json', 'w'))
