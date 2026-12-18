import os; os.environ.setdefault('FT', '30')
from ascore import *
from shoes import CUT1, CUT2
# Original score (own melody + chords), F major, bittersweet -> warm.
B = 0.5
def phrase(t0, notes, ch=0, v=60, beat=B, dbl=None):
    t = t0
    for (n_, b) in notes:
        if n_: nf(t, ch, n_, v, b * beat * 0.95)
        if n_ and dbl is not None: nf(t, dbl, n_ - 12, v - 10, b * beat * 0.95)
        t += b * beat
    return t
P1 = [(69, 1), (72, 1), (69, 1), (67, 1), (65, 2), (67, 1), (69, 1)]
P2 = [(65, 1), (69, 1), (74, 1.5), (72, .5), (69, 2), (67, 2)]
P3 = [(70, 1), (69, 1), (67, 1), (65, 1), (64, 2), (65, 2)]
P4 = [(72, 1), (74, 1), (77, 2), (76, 1), (74, 1), (72, 2), (69, 1), (70, 1), (72, 2), (65, 4)]
ev = [('room', 0, 0, 300)]
# driveway foley
ev += [('steps', 0.45, -0.3, 0.9, 4, 0.33), ('thud', 1.9, 0.2, 0.9), ('steps', 2.15, -0.1, 0.8, 3, 0.36),
       ('steps', 3.35, -0.3, 0.9, 4, 0.33), ('thud', 4.85, 0.2, 0.9), ('steps', 5.05, -0.2, 0.7, 3, 0.4),
       ('steps', 6.55, -0.2, 0.5, 3, 0.3), ('rustle', 7.7, 0.1, 0.6), ('steps', 8.05, -0.2, 0.5, 3, 0.3),
       ('steps', 9.05, -0.3, 0.9, 4, 0.32), ('thud', 10.4, 0.2, 0.8), ('steps', 10.65, 0.0, 0.7, 2, 0.3),
       ('door', 13.0, 0.4, 1.0), ('bus', 13.1, 0.5, 1.0)]
# dorm
ev += [('steps', CUT1 + 0.1, 0.2, 0.6, 4, 0.3), ('rustle', CUT1 + 2.1, 0.0, 1.0), ('chime', CUT1 + 2.35, 0.0, 1.0), ('rustle', CUT1 + 3.4, 0.0, 0.6)]
foley(ev)
# 1) morning: piano + music box, own melody
section(0.0, 6.4, ['F', 'C', 'Dm', 'Bb'], beat=0.8, arp_ch=1, arp_v=40, pad_v=20, pattern=(0, 2, 3, 2))
phrase(0.3, P1, ch=0, v=58); phrase(4.3, P2[:4], ch=0, v=56)
# 2) the secret box: lighter celesta / harp tiptoe
section(6.4, 10.4, ['Dm', 'Bb', 'F', 'C'], beat=0.5, arp_ch=6, arp_v=42, pad_v=20, pattern=(0, 2, 3, 2))
for k in range(8): nf(6.5 + k * 0.5, 4, [77, 81, 79, 76][k % 4], 40, 0.3)
# 3) goodbye: strings swell, melody descends
section(10.4, 14.7, ['Bb', 'F', 'C', 'Dm'], beat=0.6, arp_ch=1, arp_v=46, pad_v=30, strings=True, bass=True, pattern=(0, 2, 3, 2))
phrase(10.6, P3, ch=0, v=60, beat=0.55, dbl=1)
# 4) night, sparse piano
section(CUT1, CUT1 + 2.3, ['Am', 'F'], beat=0.7, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
# 5) the shoe + note: warm build
section(CUT1 + 2.3, CUT2, ['Bb', 'C', 'F', 'Dm'], beat=0.6, arp_ch=6, arp_v=46, pad_v=34, strings=True, bass=True, pattern=(0, 2, 3, 2))
phrase(CUT1 + 2.6, P2, ch=0, v=62)
# 6) split + thesis: full, choir, resolves on F
section(CUT2, 26.2, ['Bb', 'F', 'C', 'Dm'], beat=0.6, arp_ch=6, arp_v=50, pad_v=38, strings=True, bass=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
section(26.2, 30.0, ['Bb', 'C', 'F'], beat=0.6, arp_ch=6, arp_v=48, pad_v=38, strings=True, bass=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
phrase(CUT2 + 0.2, P4, ch=0, v=66, beat=0.52, dbl=1)
for j, n_ in enumerate([77, 81, 84, 89]): nf(28.6 + j * 0.12, 4, n_, 46, 1.0)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
