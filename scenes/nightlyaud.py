import os; os.environ.setdefault('FT', '30')
from ascore import *
from nightly import SEGS, HIS_SAY, WHISPER, BRIGHT, FLARE
# Original lullaby in 3/4 (own melody + chords). Music box / celesta, piano, strings, choir.
B = 0.42                     # beat
ev = [('room', 0, 0, 300), ('clock', 0.4, 0.5, 0.7, 7), ('rustle', 0.2, -0.2, 0.6)]
for (t0, _) in SEGS[1:]: ev.append(('whoosh', t0 - 0.25, 0.0, 0.5))
ev += [('clock', 16.4, 0.5, 0.5, 4), ('whoosh', BRIGHT - 0.1, -0.2, 0.9), ('chime', BRIGHT, -0.2, 1.0), ('chime', FLARE, 0.2, 0.9)]
foley(ev)
def ff(t, v=42):   # a firefly leaves a word: tiny celesta sparkle
    for j, n_ in enumerate([91, 96]): nf(t + j * 0.06, 4, n_, v, 0.35)
for t in (3.0, 5.3): ff(t)
for (t0, _) in SEGS[1:6]: ff(t0 + 0.45, 34); ff(t0 + 0.95, 34)
ff(18.7)
# 1) 1958 – music-box lullaby, own tune (C major, 3/4)
TUNE = [(67, 1), (64, 1), (65, 1), (67, 2), (72, 1), (71, 1), (69, 1), (67, 1), (65, 3),
        (64, 1), (65, 1), (67, 1), (69, 2), (67, 1), (65, 1), (64, 1), (62, 1), (60, 3)]
t = 0.3
for n_, b in TUNE:
    if t < 7.2: nf(t, 0, n_ + 12, 58, b * B * 0.95)
    t += b * B
prog = ['C', 'C', 'F', 'G', 'Am', 'F', 'G', 'C']
for k, c in enumerate(prog):
    a = 0.3 + k * 3 * B
    if a < 7.2: arp(a, c, B / 2, ch=1, v=34, n=6); chord(a, c, 3 * B, ch=2, v=18)
# 2) montage – same tune a bit fuller, moving with the years
section(7.4, 16.0, ['F', 'C', 'Am', 'G', 'F', 'C', 'Dm', 'G'], beat=B * 1.1, arp_ch=6, arp_v=44, pad_v=30, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
t = 7.5
for n_, b in TUNE[:9] + TUNE[9:]:
    if t < 15.8: nf(t, 4, n_ + 12, 50, b * B * 1.05 * 0.95)
    t += b * B * 1.05
# 3) 2026 – sparse, hushed piano
section(16.2, 21.0, ['Am', 'F', 'C', 'G'], beat=0.6, arp_ch=1, arp_v=32, pad_v=16, pattern=(0, 2, 3, 2))
nf(20.0, 0, 76, 40, 0.8); nf(20.6, 0, 74, 36, 1.0)
# 4) her word – the swell
t0 = BRIGHT
section(t0, 29.8, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.62, arp_ch=6, arp_v=52, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
t = t0 + 0.2
for n_, b in TUNE:
    if t < 29.5: nf(t, 0, n_ + 12, 66, b * 0.5 * 0.95); nf(t, 3, n_, 30, b * 0.5)
    t += b * 0.5
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
