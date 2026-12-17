import os; os.environ.setdefault('FT', '30')
from ascore import *
from dog import ARR, LEAVE, DAYS, HOME
ev = [('room', 0, 0, 380)]
def paws(t0, n, dt=0.09, pan=0.0):
    for i in range(n): ev.append(('tick', t0 + i * dt, pan, 0.5))
for tw in [0.0, 2.8, 5.4, 10.8, 12.4, 14.0, 15.6, HOME]:
    ev += [('clock', tw + 0.2, -0.6, 2.0, 2), ('click', tw + 0.25, -0.6, 0.7)]
for (ta, lab, mode, s) in ARR:
    if mode == 'bus': ev.append(('bus', ta + 0.4, 0.7, 1.0))
    else: ev.append(('whoosh', ta + 0.5, 0.7, 1.4))
    ev += [('steps', ta + 1.5, 0.4, 1.0, 4, 0.2), ('door', ta + 2.0, 0.3, 0.6), ('rustle', ta + 2.5, 0.1, 1.2)]
    paws(ta + 0.5, 8, 0.07, 0.0)
ev += [('door', LEAVE + 0.3, 0.3, 0.6), ('steps', LEAVE, 0.3, 1.0, 5, 0.3), ('door', LEAVE + 1.8, 0.8, 0.6), ('whoosh', LEAVE + 2.0, 0.8, 1.2)]
paws(LEAVE + 1.0, 6, 0.08, 0.1)
for (td, nm) in DAYS: paws(td + 0.05, 4, 0.08, 0.0)
ev += [('whoosh', HOME + 0.4, 0.8, 1.4), ('door', HOME + 1.4, 0.8, 0.6), ('steps', HOME + 1.5, 0.6, 1.0, 4, 0.25), ('creak', 21.35, 0.3, 1.0),
       ('steps', 21.7, 0.3, 1.0, 2, 0.25), ('rustle', 22.3, 0.1, 1.4), ('rustle', 23.2, 0.1, 1.0)]
paws(HOME + 1.2, 12, 0.12, 0.0); paws(21.6, 6, 0.08, 0.1)
foley(ev)
rain = norm(hp(rng.standard_normal(int(1.6 * SR)), 2500)) * 0.02
put(rain, 14.0, 1.0, 0.5)
# music
section(0.3, 10.6, ['G', 'D', 'Em', 'C', 'G', 'D', 'C', 'D'], beat=0.6, arp_ch=1, arp_v=50, pad_v=28)
melody([(0.3, 71, 1.0), (1.5, 74, 1.0), (2.8, 72, 1.0), (4.0, 71, 1.0), (5.4, 67, 1.6), (6.6, 71, 1.0), (8.0, 74, 1.2), (9.3, 72, 1.5)], ch=0, v=62)
section(10.8, 18.6, ['Em', 'C', 'Am', 'D'], beat=0.9, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
melody([(11.0, 71, 1.4), (12.6, 69, 1.4), (14.2, 67, 1.4), (15.8, 64, 2.4)], ch=1, v=50)
chord(18.8, 'C', 1.6, ch=2, v=40); chord(20.4, 'D', 1.4, ch=2, v=50)
for j, n_ in enumerate([79, 83, 86, 91]): nf(20.4 + j * 0.1, 4, n_, 52, 0.7)
section(21.8, 30.2, ['G', 'Em', 'C', 'D', 'G'], beat=0.6, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True)
melody([(21.8, 71, 1.0), (22.6, 74, 1.2), (23.5, 79, 1.6), (25.2, 76, 1.4), (26.9, 74, 1.0), (27.6, 72, 1.0), (28.5, 71, 2.0)], ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=10, arp=24)), 0.62)
