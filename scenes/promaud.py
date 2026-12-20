import os; os.environ.setdefault('FT', '30')
from ascore import *
from prom import CLOSE0, MON, NOW, KNOCK, OPEN, STANDUP, OFFER, CUT, TWIRL
# Own lullaby melody (no borrowed tune), 3/4. She hums it to the baby in 2008 on a music box;
# it thins out through the night-shift years and returns as the full prom waltz in 2026.
LULL = [(72, 2), (69, 1), (70, 2), (67, 1), (69, 2), (65, 1), (67, 3),
        (72, 2), (74, 1), (72, 2), (70, 1), (69, 2), (67, 1), (65, 3)]
BARS = ['F', 'C', 'Dm', 'C', 'F', 'Bb', 'C', 'F']
def play(seq, t0, beat, ch, v, dbl=None, cut=None):
    t = t0
    for n_, b in seq:
        if cut is None or t < cut:
            nf(t, ch, n_, v, b * beat * 0.95)
            if dbl is not None: nf(t, dbl, n_ - 12, v - 8, b * beat * 0.95)
        t += b * beat
    return t
def waltz(t0, beat, chords, ch=1, v=36, pad=22, bass=False, strings=False):
    for i, c in enumerate(chords):
        a = t0 + i * 3 * beat; b, up = CH[c]
        if bass: nf(a, 5, b, 60, 3 * beat)
        nf(a, ch, b + 12, v + 4, beat)
        for j in (1, 2): 
            for n_ in up: nf(a + j * beat, ch, n_, v - 6, beat * 0.9)
        chord(a, c, 3 * beat, ch=2, v=pad)
        if strings: chord(a, c, 3 * beat, ch=2, v=pad + 16)
# ---- foley
foley([('room', 0, 0, 300)])
for i in range(8): foley([('creak2', 0.4 + i * 1.43, -0.3, 0.25)])            # rocking chair
foley([('bus', 1.6, -0.6, 0.5), ('rustle', 4.3, -0.2, 0.6), ('steps', 4.6, -0.1, 0.5, 3, 0.3), ('door', CLOSE0 + 0.85, 0.1, 0.8)])
for m in MON:
    foley([('clock', m + 0.1, 0.3, 0.6, 2), ('steps', m + 1.15, 0.5, 0.5, 3, 0.2), ('door', m + 1.6, 0.6, 0.5)])
foley([('clock', NOW + 0.1, 0.3, 0.6, 1)])
for k in range(3): foley([('thud', KNOCK + k * 0.18, 0.5, 0.9)])
foley([('creak', OPEN - 0.05, 0.5, 0.9), ('steps', OPEN + 0.3, 0.4, 0.6, 4, 0.24), ('rustle', OPEN + 0.6, 0.3, 0.8),
       ('rustle', STANDUP, -0.1, 0.6), ('steps', STANDUP + 0.4, 0.0, 0.5, 3, 0.28), ('chime', OPEN + 0.9, 0.3, 0.7)])
foley([('whoosh', CUT - 0.3, 0.0, 0.9), ('chime', CUT + 0.05, 0.0, 1.0), ('whoosh', TWIRL, 0.0, 0.6), ('chime', TWIRL + 0.3, 0.0, 0.6)])
# ---- music
# 2008: music-box lullaby
B1 = 0.3
play(LULL, 0.3, B1, 0, 58, cut=7.3)
waltz(0.3, B1, BARS, ch=6, v=30, pad=16)
for i in range(6): nf(0.3 + i * 1.2, 5, 29 + (i % 2) * 7, 26, 0.3)     # muffled party bass through the window
# night shifts: sparse piano, the melody in fragments
section(MON[0], NOW, ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'C'], beat=0.9, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
play(LULL[:4], MON[0] + 0.3, 0.45, 4, 40); play(LULL[7:11], MON[1] + 0.3, 0.45, 4, 38); play(LULL[:3], MON[2] + 0.3, 0.5, 4, 36)
# 2026: quiet, then the knock, then a lift
section(NOW, KNOCK, ['Dm', 'Bb'], beat=0.9, arp_ch=1, arp_v=28, pad_v=16, pattern=(0, 2, 3, 2))
chord(OPEN, 'Bb', 1.2, ch=2, v=34); chord(OPEN + 1.2, 'C', 1.4, ch=2, v=38)
for k in range(8): nf(OPEN + 0.3 + k * 0.17, 6, [65, 69, 72, 77][k % 4], 34 + k * 2, 0.4)
waltz(OPEN + 2.6, 0.42, ['F', 'C'], ch=1, v=34, pad=24)
play(LULL[7:], OPEN + 2.6 + 0.42, 0.42, 4, 46, cut=CUT - 0.5)
# prom: the same lullaby as a full waltz
B2 = 0.42
t2 = play(LULL, CUT, B2, 0, 62, dbl=3)
waltz(CUT, B2, BARS, ch=6, v=48, pad=32, bass=True, strings=True)
nf(t2 - 0.6, 2, 77, 40, 1.5); print('music ends', round(t2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
