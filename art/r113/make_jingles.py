"""R113: Unbesiegbar-Musik (Schleife), Letzte-Runde-Fanfare und Muenzklang. Eigene Melodien. Instrumente: MuseScore General (MIT) ueber fluidsynth.
Aufruf: python3 art/r113/make_jingles.py"""
import mido, subprocess, os, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
SF = '/usr/share/sounds/sf3/MuseScore_General_Full.sf3'; OUT = 'assets/audio/sfx/chip/'; TPT, TBN, TUBA, ACC, GLO, XYL, PICC, BRS, CEL, STR = 56, 57, 58, 21, 9, 13, 72, 61, 8, 48
def render(ev, dur, name):  # ev: (Zeit s, Laenge s, Note, Staerke, Programm | -1 Schlagzeug)
    chs = {}; L = []
    for t, d, n, v, p in ev:
        c = 9 if p < 0 else chs.setdefault(p, [x for x in range(16) if x != 9][len(chs)]); L += [(t, 1, c, n, v), (t + d, 0, c, n, 0)]
    m = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); [tr.append(mido.Message('program_change', channel=c, program=p, time=0)) for p, c in chs.items()]; [tr.append(mido.Message('control_change', channel=c, control=k, value=w, time=0)) for c in list(chs.values()) + [9] for k, w in ((91, 28), (93, 0))]; last = 0
    for t, on, c, n, v in sorted(L): k = round(t * 1920); tr.append(mido.Message('note_on' if on else 'note_off', channel=c, note=int(n), velocity=int(v), time=k - last)); last = k
    m.save('/tmp/j.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', '48000', '-F', '/tmp/j.wav', SF, '/tmp/j.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); r, x = wavfile.read('/tmp/j.wav'); x = x.astype(float) / 32768; x = x.mean(1); n = int(dur * r); return np.pad(x, (0, max(0, n - len(x))))
def save(x, name, sr, peak=.86): x = resample_poly(x, sr // 1000, 48); x = np.tanh(x / np.abs(x).max() * 1.5) / np.tanh(1.5); wavfile.write(OUT + name + '.wav', sr, (x * peak * 32767).astype(np.int16)); print(name, round(len(x) / sr, 3), 's')
MAJ = (0, 4, 7); MIN = (0, 3, 7)
# ---- Unbesiegbar: 8 Takte 2/4, 192 Schlaege je Minute; C - Am - F - G | Ab - B - C - G: hochfahrende Dreiklaenge, Heldenwendung ueber As und B
B = 60 / 192; E = B / 2; S = B / 4; ev = []
CH = [(0, MAJ), (9, MIN), (5, MAJ), (7, MAJ), (8, MAJ), (10, MAJ), (0, MAJ), (7, MAJ)]
ME = [[(67, 1), (72, 1), (76, 1), (79, 1)], [(81, 1.5), (79, .5), (76, 1), (72, 1)], [(77, 1), (81, 1), (84, 1), (81, 1)], [(79, 1.5), (77, .5), (74, 1), (79, 1)], [(80, 1), (84, 1), (87, 1), (84, 1)], [(82, 1), (86, 1), (89, 1), (86, 1)], [(88, 1.5), (86, .5), (84, 1), (79, 1)], [(83, .5), (81, .5), (79, .5), (77, .5), (74, 1), (71, 1)]]
for b in range(8):
    t = b * 2 * B; r, iv = CH[b]; e = 0
    for m, l in ME[b]:
        acc = 118 if e == 0 else 104; d = l * E * .8; ev += [(t + e * E, d, m, acc, TPT), (t + e * E, d, m - 12, acc - 14, TBN), (t + e * E, d, m + 12, 88, XYL), (t + e * E, d, m, 80, ACC)]
        h = m - 3
        while (h - r) % 12 not in iv: h -= 1
        ev.append((t + e * E, d, h, acc - 16, TPT)); e += l
    ar = [r + i + 72 for i in iv] + [r + 84]
    for k in range(8): n = ar[(k * 3 + b) % 4] + (12 if k % 4 == 3 else 0); ev.append((t + k * S, S * .9, min(n, 103), 62 + 10 * (k % 2 == 0), GLO)); ev.append((t + k * S, S * .7, min(n, 103), 50, CEL))
    base = 36 + r if r < 8 else 24 + r
    for k in range(4): ev.append((t + k * E, E * .75, base + (12 if k % 2 else 0) + (7 if k == 2 else 0), 104 if k % 2 == 0 else 82, TUBA)); ev += [(t + k * E + 0, E * .5, r + i + (60 if r < 7 else 48), 74 if k % 2 else 52, ACC) for i in iv]
    for k in range(4): ev.append((t + k * E, .1, 36 if k % 2 == 0 else 38, 108 if k % 2 == 0 else 98, -1))
    for k in range(8): ev.append((t + k * S, .05, 42 if k % 4 != 2 else 46, 66 if k % 2 == 0 else 46, -1))
    ev += [(t + E, .1, 39, 84, -1), (t + 3 * E, .1, 39, 84, -1)]
    if b in (0, 4): ev.append((t, .8, 49, 92, -1))
    if b == 7: ev += [(t + 2 * E + k * S / 2, .05, 38, 78 + k * 5, -1) for k in range(8)]
D = 16 * B; x = render(ev + [(t + D, *q) for t, *q in ev] + [(t + 2 * D, *q) for t, *q in ev], 3 * D, 'star'); n = int(D * 48000); save(x[n:2 * n], 'star', 32000)
# ---- Letzte Runde: zwei Glockenschlaege, Trommelwirbel, Fanfare steigt in drei Stufen, Tusch
Q = 60 / 176; ev = [(0, 1.6, 84, 112, 14), (0, 1.6, 91, 80, 14), (Q, 1.6, 84, 118, 14), (Q, 1.6, 91, 84, 14)]; ev += [(k * .038, .04, 38, 44 + k * 1.6, -1) for k in range(int(2 * Q / .038))]; T0 = 2 * Q
def stoss(t, d, m, v): return [(t, d, m, v, TPT), (t, d, m - 5, v - 10, TPT), (t, d, m - 8, v - 12, BRS), (t, d, m - 12, v - 8, TBN), (t, d, m + 12, v - 34, GLO)]
for k, r in enumerate((67, 69, 72)):
    t = T0 + k * Q * 1.5
    for i in range(3): ev += stoss(t + i * Q / 3, Q / 3 * .7, r, 100 + i * 4)
    ev += stoss(t + Q, Q * .42, r + (5 if k < 2 else 4), 118); ev += [(t, Q * .8, r - 31, 100, TUBA), (t + Q, Q * .4, r - 31 + 12, 108, TUBA), (t, .1, 36, 110, -1), (t + Q, .1, 38, 112, -1)]
t = T0 + 4.5 * Q; ev += [(t + i * Q / 6, Q / 6 * .8, n, 104 + 3 * i, p) for i, n in enumerate((72, 76, 79)) for p in (TPT, XYL)]; t += Q / 2
for m in (84, 79, 76, 72): ev.append((t, Q * 2.6, m, 120, TPT if m > 75 else BRS))
ev += [(t, Q * 2.6, 60, 116, TBN), (t, Q * 2.6, 64, 108, TBN), (t, Q * 2.4, 36, 116, TUBA), (t, 1.6, 49, 118, -1), (t, .2, 36, 120, -1), (t, 1.4, 96, 90, 14)] + [(t + k * .045, .3, n, 84, GLO) for k, n in enumerate((84, 88, 91, 96, 100, 103))] + [(t + Q * 1.0 + k * .05, .05, 38, 60 + k * 5, -1) for k in range(8)] + [(t + Q * 2.4, .15, 38, 122, -1), (t + Q * 2.4, .15, 36, 122, -1), (t + Q * 2.4, 1.2, 57, 104, -1)]
DU = t + Q * 2.4 + 1.1; x = render(ev, DU, 'glock')[:int(DU * 48000)]; f = int(.7 * 48000); x[-f:] *= np.linspace(1, 0, f) ** 1.5; save(x, 'glock', 32000)
# ---- Muenze: heller Metallklang (verstimmte Teiltoene) mit kurzem Vorschlag eine Quinte tiefer und feinem Klirren
sr = 48000; N = int(.52 * sr); tt = np.arange(N) / sr; x = np.zeros(N); rn = np.random.default_rng(5)
def kling(t0, f, a, dec):
    i = int(t0 * sr); u = tt[:N - i]
    for q, g, k in ((1, 1, 1), (2.0, .34, 1.5), (2.76, .30, 2.1), (4.07, .16, 3), (5.40, .16, 3.8), (8.93, .07, 6)):
        if f * q < 15500: x[i:] += a * g * np.sin(2 * np.pi * f * q * u + .4 * q) * np.exp(-u * dec * k) * np.minimum(1, u / .0012)
kling(0, 1318.5, .55, 26); kling(.052, 1975.5, 1, 8.5); kling(.052, 1981.5, .5, 9.5); kling(.075, 3951, .16, 14)
nz = rn.standard_normal(N); nz = nz - np.convolve(nz, np.ones(6) / 6, 'same'); x += nz * .10 * np.exp(-tt * 190) + np.roll(nz, 2496) * .07 * np.exp(-np.maximum(0, tt - .052) * 160) * (tt > .052); x[-2400:] *= np.linspace(1, 0, 2400); save(x, 'coin', 32000, .8)
