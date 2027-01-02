import os; os.environ.setdefault('FT', '30')
from ascore import *
from fort import CUTS, BOO1, STAR_ON, BELL, DOOR_OPEN, ENTRY_T, ASK, GM_UP, GP_UP, GRAB, FLY, SHADOWS, BOO2, THESIS_T
# Original music: own chords and an own "fort" lullaby theme in F major; no borrowed melodies.
THEME = [(65, 1), (69, 1), (72, 1.5), (70, .5), (69, 1), (67, 1), (65, 2), (67, 1), (69, 1), (70, 1), (74, 1), (72, 3)]
THEME2 = [(72, 1), (74, .5), (72, .5), (70, 1), (69, 1), (67, 1.5), (69, .5), (70, 2), (69, 1), (67, 1), (65, 1), (67, 1), (65, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 300), ('rustle', 0.6, 0.2, 0.4), ('rustle', BOO1 + 0.05, 0.1, 1.0), ('thud', BOO1 + 0.1, 0.1, 0.6)]
for c in CUTS[:4]: ev.append(('whoosh', c - 0.2, 0.0, 0.7))
ev += [('clock', 10.4, 0.5, 0.8, 6), ('click', STAR_ON, 0.3, 1.0), ('chime', STAR_ON + 0.05, 0.3, 0.6),
       ('bell', BELL, -0.7, 1.2), ('creak', DOOR_OPEN - 0.05, -0.8, 1.0)]
for i, t0 in enumerate(ENTRY_T): ev += [('steps', t0 + 0.05, -0.6 + i * 0.08, 0.6, 3, 0.26), ('rustle', t0 + 0.3, -0.5, 0.5)]
ev += [('rustle', GM_UP, 0.5, 0.6), ('rustle', GP_UP, 0.3, 0.6), ('steps', GP_UP + 0.4, 0.2, 0.6, 2, 0.3), ('rustle', GRAB, 0.0, 1.0),
       ('whoosh', FLY, 0.0, 1.3), ('whoosh', CUTS[4] - 0.1, 0.0, 0.8), ('chime', SHADOWS, 0.0, 0.8),
       ('rustle', BOO2 + 0.05, 0.0, 1.0), ('thud', BOO2 + 0.1, 0.0, 0.6)]
foley(ev)
put(wind_gust(1.6, 0.6) * 0.25, DOOR_OPEN, 1.0, -0.8)
# 1) 2004: cozy fort – harp arps + music-box theme
section(0.1, 3.4, ['F', 'Dm', 'Bb', 'C'], beat=0.42, arp_ch=6, arp_v=44, pad_v=26, pattern=(0, 2, 3, 2))
play(THEME, 0.2, [(0, -4, 0)], 62, 0.3, cut=3.4)
for k, n_ in enumerate([41, 43, 45, 46, 48]): nf(3.5 + k * 0.19, 5, n_, 54, 0.18)   # tiptoe bass before the "bear"
for n_ in (53, 57, 60, 65): nf(BOO1, 4, n_ + 12, 70, 0.35)
section(BOO1 + 0.2, CUTS[0], ['F', 'C'], beat=0.42, arp_ch=6, arp_v=46, pad_v=26, pattern=(0, 3, 2, 3))
# 2) 2010-2016: the theme slows and thins out
section(CUTS[0], CUTS[2], ['F', 'Am', 'Bb', 'C'], beat=0.55, arp_ch=1, arp_v=38, pad_v=22, pattern=(0, 2, 3, 2))
play(THEME, CUTS[0] + 0.1, [(0, -10, 0)], 58, 0.36, cut=CUTS[2] - 0.2)
# 3) 2022: nobody came – sparse minor piano
section(CUTS[2], CUTS[3], ['Dm', 'Bb'], beat=0.75, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
# 4) winter 2026: star on, just in case
section(CUTS[3], BELL, ['Am', 'F', 'Dm', 'Em'], beat=0.7, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
play(THEME[:7], STAR_ON + 0.4, [(4, -20, 12)], 56, 0.42, cut=BELL - 0.1)
# 5) the doorbell: suspended, then lifting
chord(BELL + 0.6, 'F', DOOR_OPEN - BELL - 0.4, ch=2, v=30); chord(DOOR_OPEN, 'G', ASK - DOOR_OPEN, ch=2, v=34)
for k in range(8): nf(DOOR_OPEN + 0.15 + k * 0.17, 6, [55, 59, 62, 67][k % 4] + 12, 30 + k * 3, 0.4)
section(ASK, FLY, ['C', 'F', 'G'], beat=0.5, arp_ch=6, arp_v=42, pad_v=30, strings=True, pattern=(0, 2, 3, 2))
for k in range(6): nf(FLY - 0.1 + k * 0.08, 4, [72, 76, 79, 84, 88, 91][k], 50, 0.5)
# 6) the fort again: theme returns full, resolves for the thesis
b2 = 0.4
t0 = CUTS[4] + 0.1
t1 = play(THEME, t0, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 70, b2)
seg = 4 * b2
for i, c in enumerate(['F', 'Dm', 'Bb', 'C']):
    a = t0 + i * seg
    section(a, a + seg, [c], beat=b2 * 2, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
for n_ in (53, 57, 60, 65): nf(BOO2, 4, n_ + 12, 66, 0.35)
t2 = min(29.4, play(THEME2, t1, [(0, 0, 0), (3, -10, 0), (4, -12, 12)], 72, 0.36, cut=29.2))
section(t1, t2, ['Bb', 'F', 'C', 'F'], beat=0.62, arp_ch=6, arp_v=46, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
if t2 < 30: chord(t2, 'F', 30 - t2, ch=2, v=36)
for j, n_ in enumerate([77, 81, 84, 89]): nf(t2 - 0.2 + j * 0.1, 4, n_, 44, 0.9)
print('theme ends', round(t1, 2), round(t2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
