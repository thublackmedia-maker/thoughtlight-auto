import os; os.environ.setdefault('FT', '30')
from ascore import *
from guitar import STRUM0, STRUM1, HAND0, PULL0, BAG0, TAKE, LEAVE, YEARS_B, CUT_C, CUT_D, GIVE, LID0, REVEAL, LIFT0, PLAY0, THESIS
# Original lullaby (own melody, own chords) – the song the dad wrote for his baby. Guitar = GM nylon (24).
LULL = [(74, 1), (71, 1), (67, 1), (69, 1), (71, 1), (72, 1), (71, 3), (74, 1), (71, 1), (67, 1), (69, 1), (66, 1), (69, 1), (67, 3)]
BARS = ['G', 'D', 'G', 'G', 'D', 'G']

def play(seq, t0, ch, v, beat, cut=None, oct_=0, dbl=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            d = b * beat * 0.95
            if cut is not None: d = min(d, cut - t)
            nf(t, ch, n_ + oct_, v, d)
            if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 10, d)
        t += b * beat
    return t

def gtr_bars(t0, beat, ch, v, cut=None):
    for i, c in enumerate(BARS):
        a = t0 + i * 3 * beat
        if cut is not None and a >= cut: break
        bass_n, up = CH[c]
        for j, n_ in enumerate([bass_n + 12, up[1], up[2]]):
            tt = a + j * beat
            if cut is None or tt < cut: nf(tt, ch, n_, v - (6 if j else 0), beat * 2.2 if cut is None else min(beat * 2.2, cut - tt))

ev = [('room', 0, 0, 300)]
ev += [('ding', BAG0 + 0.05, 0.4, 0.5), ('rustle', BAG0 + 0.1, 0.3, 0.7), ('rustle', TAKE, 0.0, 0.6), ('steps', LEAVE, -0.3, 0.8, 3, 0.22)]
ev += [('steps', YEARS_B[0][0] + 0.1, -0.4, 0.6, 5, 0.2), ('steps', YEARS_B[1][0] + 0.1, -0.4, 0.6, 3, 0.24), ('steps', YEARS_B[2][0] + 0.1, -0.4, 0.6, 3, 0.24),
       ('whoosh', YEARS_B[1][0] - 0.05, 0.0, 0.6), ('whoosh', YEARS_B[2][0] - 0.05, 0.0, 0.6), ('whoosh', CUT_C - 0.05, 0.0, 0.7)]
ev += [('ding', CUT_C + 0.15, 0.4, 0.4), ('rustle', 13.6, 0.1, 0.5), ('rustle', 14.6, 0.0, 0.7)]
ev += [('steps', CUT_D, -0.3, 0.6, 3, 0.26), ('rustle', GIVE - 0.1, 0.1, 0.7), ('rustle', LID0, 0.2, 0.9), ('rustle', LID0 + 0.35, 0.2, 0.7), ('chime', REVEAL, 0.0, 1.0)]
foley(ev)

# 1) 1996: he plays the lullaby to his baby – it stops mid-phrase when he hands it over
B1 = 0.4
play(LULL, STRUM0, 7, 70, B1, cut=STRUM1 + 0.05)
gtr_bars(STRUM0, B1, 8, 48, cut=STRUM1 + 0.05)
# the sale: sparse minor piano
section(3.0, 6.4, ['Em', 'C', 'Am', 'D'], beat=0.85, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
# 2) the window years: a music-box echo of the lullaby, slower
section(6.45, 13.1, ['G', 'Em', 'C', 'D', 'G', 'Em', 'C', 'D'], beat=0.83, arp_ch=1, arp_v=32, pad_v=20, pattern=(0, 2, 3, 2))
play(LULL[:7], 6.6, 0, 44, 0.62)
play(LULL[7:], 10.0, 0, 44, 0.62)
# 3) 2026, she buys it back: lift
section(CUT_C, CUT_D, ['C', 'D'], beat=0.6, arp_ch=1, arp_v=38, pad_v=26, pattern=(0, 2, 3, 2))
for k in range(8): nf(14.4 + k * 0.13, 4, [62, 66, 69, 74][k % 4] + 12, 30 + k * 3, 0.4)
# 4) the gift: hush, then the reveal
section(CUT_D, REVEAL, ['Em', 'C'], beat=0.75, arp_ch=1, arp_v=30, pad_v=22, pattern=(0, 2, 3, 2))
chord(REVEAL, 'G', PLAY0 - REVEAL, ch=2, v=34)
# 5) his hands remember: the same lullaby, now warm and full
B2 = 0.45
t_end = play(LULL, PLAY0, 7, 76, B2)
gtr_bars(PLAY0, B2, 8, 52)
for i, c in enumerate(BARS):
    a = PLAY0 + i * 3 * B2
    if a > PLAY0 + 1.0:
        chord(a, c, 3 * B2, ch=2, v=44); nf(a, 5, CH[c][0], 58, 3 * B2)
        if a > PLAY0 + 3.0: chord(a, c, 3 * B2, ch=3, v=30, octave=1)
play(LULL[7:], PLAY0 + 9 * B2, 0, 40, B2, oct_=12)   # the daughter hums along (music box an octave up)
# 6) thesis cadence
section(t_end, 29.4, ['C', 'D', 'G'], beat=0.7, arp_ch=1, arp_v=40, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
nf(t_end + 0.05, 7, 67, 60, 1.6); nf(t_end + 0.05, 8, 55, 50, 1.6)
for j, n_ in enumerate([86, 91, 95, 98]): nf(28.3 + j * 0.1, 4, n_, 42, 0.9)
print('lullaby ends', round(t_end, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, extra={7: 24, 8: 24})), 0.62)
