import os; os.environ.setdefault('FT', '30')
from ascore import *
from xmas import CALLS
ev = [('room', 0, 0, 380)]
for k in range(3):
    base = 2.4 + k * 2.4
    for j in range(5): ev.append(('clink', base + 0.2 + j * 0.3, -0.4 + j * 0.2, 0.8))
for (tc, l) in CALLS: ev += [('ding', tc - 0.05, 0.4, 0.9)]
ev += [('clock', 9.8, 0.4, 1.3, 4), ('bell', 13.4, -0.8, 1.0), ('creak', 13.95, -0.8), ('steps', 14.0, -0.3, 1.0, 3, 0.25),
       ('rustle', 15.0, -0.6, 1.2), ('rustle', 16.0, -0.6, 1.0), ('door', 16.8, -0.8, 0.8), ('whoosh', 17.6, 0.0, 1.0), ('rustle', 18.4, 0.0, 0.8)]
for j in range(5): ev.append(('clink', 19.4 + j * 0.24, -0.4 + j * 0.2, 0.9))
foley(ev)
wind = norm(lp(rng.standard_normal(int(2.8 * SR)), 500)) * np.sin(np.pi * np.arange(int(2.8 * SR)) / int(2.8 * SR)) * 0.05
put(wind, 14.0, 1.0, -0.8)
# Silent Night (public domain, 1818) on music box, then full warm arrangement
E = 0.36
SN1 = [(67, 1.5), (69, .5), (67, 1), (64, 3), (67, 1.5), (69, .5), (67, 1), (64, 3), (74, 2), (74, 1), (71, 3), (72, 2), (72, 1), (67, 3)]
SN2 = [(69, 2), (69, 1), (72, 1.5), (71, .5), (69, 1), (67, 1.5), (69, .5), (67, 1), (64, 3)]
SN3 = [(74, 2), (74, 1), (77, 1.5), (74, .5), (71, 1), (72, 3), (76, 3), (72, 1), (67, 1), (64, 1), (67, 1.5), (65, .5), (62, 1), (60, 6)]
def play(seq, t0, ch, v, oct_=12, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut: nf(t, ch, n_ + oct_, v, b * E * 0.95)
        t += b * E
    return t
t = play(SN1, 0.4, 0, 70)
section(0.4, t, ['C', 'C', 'G', 'C'], beat=E * 3, arp_ch=6, arp_v=44, pad_v=26, pattern=(0, 2, 3, 2, 1, 2))
# loneliness: minor, sparse
section(7.3, 13.3, ['Am', 'F', 'Dm', 'G'], beat=E * 4, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
play(SN2, 9.9, 1, 46, 0)
# doorbell -> hope
chord(13.5, 'F', 1.6, ch=2, v=40); chord(15.1, 'G', 2.0, ch=2, v=48)
for j, n_ in enumerate([84, 88, 91, 96]): nf(19.3 + j * 0.12, 4, n_, 54, 0.7)
t2 = play(SN2, 17.2, 0, 76)
t3 = play(SN3, t2, 0, 80)
play(SN2, 17.2, 1, 58, 0); play(SN3, t2, 1, 60, 0)
section(17.2, t2, ['F', 'C', 'F', 'C'], beat=E * 3, arp_ch=6, arp_v=52, pad_v=40, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
section(t2, min(t3, 30.2), ['G', 'C', 'C', 'G', 'C', 'C'], beat=E * 3, arp_ch=6, arp_v=54, pad_v=44, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
print('song ends', t3)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
