import os; os.environ.setdefault('FT', '30')
from ascore import *
from bench import ERAS, BOY
ev = []
for (e0, yr, s, act) in ERAS:
    if e0 > 0: ev.append(('whoosh', e0 - 0.15, 0.0, 0.5))
ev += [('steps', 10.4, -0.5, 0.7, 4, 0.3)]
for k in range(4): ev.append(('tick', 10.55 + k * 0.3, -0.5, 0.6))   # cane taps
ev += [('rustle', 11.6, 0.0, 0.6), ('clink', 12.8, 0.2, 0.5), ('steps', BOY, 0.7, 0.6, 5, 0.22), ('rustle', BOY + 4.6, 0.2, 0.8), ('clink', BOY + 4.9, 0.0, 0.4), ('clink', BOY + 5.6, 0.0, 0.4),
       ('rustle', BOY + 5.2, 0.2, 0.7)]
for k in range(10): ev.append(('click', 5.4 + k * 0.24, 0.0, 0.4))   # checkers
foley(ev)
park = norm(lp(rng.standard_normal(N), 900)) * 0.018
sfx[:, 0] += park; sfx[:, 1] += np.roll(park, 800)
# birds: short sine chirps (real-ish), sparse, only in spring/summer eras
for k in range(14):
    tq = rng.uniform(0.3, 10.2); n = int(0.12 * SR); tt_ = np.arange(n) / SR
    f = 3200 + 1400 * np.sin(np.pi * tt_ / tt_[-1]); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.04) * 0.015
    put(x, tq, 1.0, rng.uniform(-0.7, 0.7))
section(0.3, 10.4, ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G'], beat=0.6, arp_ch=1, arp_v=48, pad_v=26)
melody([(0.3, 79, 0.6), (0.9, 76, 0.6), (1.5, 72, 1.2), (2.7, 74, 0.6), (3.3, 76, 1.2), (5.2, 77, 0.6), (5.8, 76, 0.6), (6.4, 74, 1.2), (7.8, 72, 0.6), (8.4, 74, 0.6), (9.0, 76, 1.2)], ch=0, v=56)
section(10.4, BOY, ['Am', 'F', 'Dm', 'E' if False else 'G'], beat=1.0, arp_ch=1, arp_v=32, pad_v=22, pattern=(0, 2, 3, 2))
melody([(11.8, 76, 1.4), (13.4, 74, 1.4), (15.0, 72, 1.6)], ch=1, v=46)
chord(BOY, 'F', 1.6, ch=2, v=34); chord(BOY + 1.6, 'G', 1.6, ch=2, v=42)
section(BOY + 3.2, 30.2, ['C', 'Am', 'F', 'G', 'C'], beat=0.6, arp_ch=1, arp_v=52, pad_v=44, bass=True, strings=True, choir=True)
melody([(BOY + 3.2, 79, 0.6), (BOY + 3.8, 76, 0.6), (BOY + 4.4, 72, 1.2), (BOY + 5.6, 74, 0.6), (BOY + 6.2, 76, 1.2), (BOY + 7.6, 77, 0.6), (BOY + 8.2, 79, 0.6),
        (BOY + 8.8, 84, 2.0), (BOY + 11.2, 83, 0.6), (BOY + 11.8, 84, 1.6)], ch=0, v=68, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
