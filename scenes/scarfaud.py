import os; os.environ.setdefault('FT', '30')
from ascore import *
from scarf import ERAS, NOW, DOOR, WALK0, WALK1, SITK, LAST0, KNOT, PICK, WRAP0, WRAP1
# Own chords and own melody (no borrowed tune). A gentle music-box waltz that gains one
# instrument per generation, thins out in 2026, and blooms when the last knot is tied.
foley([('room', 0, 0, 300), ('clock', 0.5, 0.5, 0.5, 10)])
# knitting needles: soft clicks while someone knits
def needles_clicks(t0, t1, dt, w=1.0, jitter=0.0):
    t = t0; i = 0
    while t < t1:
        put(click(0.25 * w), t + (jitter * math.sin(i * 2.3)), 1.0, -0.05); t += dt; i += 1
for i in range(4):
    needles_clicks(ERAS[i] + 0.15, ERAS[i + 1] - 0.3, 0.26, 0.8)
    if i: foley([('whoosh', ERAS[i] - 0.15, 0.0, 0.6), ('chime', ERAS[i], 0.0, 0.6)])
# 2026: door, cane taps and slow steps
foley([('creak', DOOR, -0.8, 1.0), ('door', WALK1 + 0.8, -0.8, 0.6)])
t = WALK0 + 0.2
while t < WALK1:
    put(tap(0.9), t, 1.0, -0.6 + 0.6 * (t - WALK0) / (WALK1 - WALK0)); foley([('step', t + 0.3, -0.5, 0.5)]); t += 0.75
foley([('steps', WALK0 + 1.2, -0.8, 0.6, 5, 0.32), ('rustle', SITK - 0.4, -0.1, 0.8)])
needles_clicks(LAST0 + 0.2, KNOT - 0.2, 0.42, 0.9, jitter=0.05)
foley([('chime', KNOT, 0.0, 1.2), ('rustle', PICK, 0.4, 0.7), ('rustle', WRAP0, 0.2, 0.9)])
# ---- music (F major, 3/4 feel)
B = 0.48
# montage: same little theme each generation, one more layer each time
THEME = [(0, 72, 2), (2, 77, 1), (3, 76, 1.5), (4.5, 74, 0.5), (5, 72, 1), (6, 69, 2), (8, 70, 1), (9, 72, 2)]
def theme(t0, ch, v, tr=0):
    for (b, n_, d) in THEME:
        if t0 + b * B < t0 + 2.7: nf(t0 + b * B, ch, n_ + tr, v, d * B * 0.95)
CHS = [['F', 'C'], ['Dm', 'Bb'], ['F', 'C'], ['Bb', 'C']]
for i in range(4):
    a, b = ERAS[i], ERAS[i + 1]
    section(a, b, CHS[i], beat=B * 2, arp_ch=1, arp_v=34 + 3 * i, pad_v=16 + 5 * i, bass=i >= 1, strings=i >= 3, pattern=(0, 2, 3))
    theme(a + 0.05, 0, 50 + 2 * i)
    if i >= 2: theme(a + 0.05, 4, 34, -12)
# 2026: thin, waiting
section(NOW, DOOR, ['Dm', 'Bb', 'Gm', 'C'], beat=1.0, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
melody([(NOW + 0.3, 69, 0.9), (NOW + 1.3, 72, 0.9), (NOW + 2.4, 70, 1.2)], ch=0, v=40)
# she walks in: the theme returns, slow
section(DOOR, SITK, ['Bb', 'F', 'Gm', 'C'], beat=1.0, arp_ch=1, arp_v=36, pad_v=24, bass=True, pattern=(0, 2, 3, 2))
melody([(WALK0 + 0.1, 72, 1.2), (WALK0 + 1.3, 77, 0.6), (WALK0 + 1.9, 76, 0.9), (WALK0 + 2.9, 74, 1.2)], ch=0, v=48)
# the last row: suspended, very quiet, then resolve on the knot
section(SITK, KNOT, ['Dm', 'Bb', 'C'], beat=1.1, arp_ch=1, arp_v=30, pad_v=22, pattern=(0, 2, 3, 2))
melody([(LAST0 + 0.4, 72, 0.9), (LAST0 + 1.3, 74, 0.9), (LAST0 + 2.2, 76, 0.9)], ch=4, v=40)
for k in range(8): nf(KNOT - 0.6 + k * 0.1, 6, [60, 65, 69, 72][k % 4] + 12 * (k // 4), 34 + 2 * k, 0.5)
# bloom: full family, warm strings + choir
section(KNOT, 30.0, ['F', 'Dm', 'Bb', 'C', 'F', 'Bb', 'C', 'F'], beat=0.96, arp_ch=6, arp_v=46, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3))
t0 = KNOT + 0.4
for rep in range(3):
    for (b, n_, d) in THEME:
        tt = t0 + rep * 10 * B * 1.05 + b * B * 1.05
        if tt < 29.0: nf(tt, 0, n_, 60, d * B), nf(tt, 1, n_ - 12, 50, d * B)
nf(28.2, 0, 77, 56, 1.6)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
