import os; os.environ.setdefault('FT', '30')
from ascore import *
from jacket import WINTERS, LATER, GIFT, OUT
ev = [('room', 0, 0, 380)]
for (w0, lab, s, col, n) in WINTERS:
    if w0 > 0: ev.append(('whoosh', w0 - 0.15, 0.0, 0.5))
    ev += [('rustle', w0 + 0.1, 0.2, 1.0), ('rustle', w0 + 0.5, 0.3, 0.8), ('creak', w0 + 1.7, 0.8, 0.7), ('steps', w0 + 1.6, 0.5, 0.8, 3, 0.25), ('door', w0 + 2.45, 0.8, 0.5)]
    wd = norm(bp(rng.standard_normal(int(0.8 * SR)), 200, 900)) * np.sin(np.pi * np.arange(int(0.8 * SR)) / int(0.8 * SR)) * 0.06
    put(wd, w0 + 1.8, 1.0, 0.8)
ev += [('whoosh', LATER - 0.15, 0.0, 0.6), ('creak2', LATER + 0.2, -0.7, 1.0), ('rustle', LATER + 0.6, -0.6, 1.0), ('rustle', LATER + 1.3, 0.0, 0.8),
       ('steps', GIFT - 0.6, -0.2, 1.0, 3, 0.2), ('rustle', GIFT + 1.2, 0.0, 1.0), ('rustle', GIFT + 2.0, 0.0, 1.2), ('rustle', GIFT + 3.4, 0.0, 1.2),
       ('creak', OUT + 0.9, 0.8, 1.0), ('steps', OUT, 0.3, 0.8, 8, 0.4)]
foley(ev)
wd = norm(lp(rng.standard_normal(int(9 * SR)), 600)) * np.minimum(1, np.arange(int(9 * SR)) / SR / 1.5) * 0.05
put(wd, OUT + 1.1, 1.0, 0.6)
section(0.3, LATER, ['Am', 'F', 'C', 'G', 'Am', 'F', 'C', 'E' if False else 'G'], beat=0.65, arp_ch=1, arp_v=46, pad_v=26)
melody([(0.3, 76, 0.6), (0.95, 72, 0.6), (1.6, 69, 1.2), (2.9, 77, 0.6), (3.55, 76, 1.2), (5.2, 72, 0.6), (5.85, 74, 0.6), (6.5, 76, 1.2), (7.8, 74, 0.6), (8.45, 71, 1.4)], ch=0, v=56)
section(LATER, GIFT, ['Am', 'Dm', 'F', 'G'], beat=0.9, arp_ch=1, arp_v=34, pad_v=24, pattern=(0, 2, 3, 2))
melody([(LATER + 1.4, 76, 1.0), (LATER + 2.6, 74, 1.0), (LATER + 3.6, 72, 1.0)], ch=1, v=48)
section(GIFT, 30.2, ['C', 'G', 'Am', 'F', 'C', 'G', 'C'], beat=0.65, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True)
melody([(GIFT + 0.4, 76, 0.6), (GIFT + 1.0, 79, 0.6), (GIFT + 1.6, 84, 1.3), (GIFT + 3.0, 83, 0.6), (GIFT + 3.6, 81, 1.2), (GIFT + 5.0, 79, 0.6), (GIFT + 5.6, 81, 0.6),
        (GIFT + 6.3, 84, 1.4), (GIFT + 8.0, 86, 0.6), (GIFT + 8.6, 84, 0.6), (GIFT + 10.3, 88, 2.2), (GIFT + 13.2, 84, 1.6)], ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
