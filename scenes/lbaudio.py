import os; os.environ.setdefault('FT', '30')
from ascore import *
from lunch import SCENES_T, NOTES
ev = [('room', 0, 0, 380), ('scratch', 0.2, 0.0, 1.0), ('click', 2.0, 0.2, 1.0)]
for (st, k, l) in SCENES_T[1:]: ev.append(('whoosh', st - 0.15, 0.0, 0.5))
for (a0, a1, s) in NOTES: ev += [('rustle', a0 - 0.05, 0.0, 0.45)]
ev += [('click', 2.6, 0.0, 0.8), ('click', 4.4, 0.0, 0.8), ('click', 6.2, 0.0, 0.8), ('rustle', 7.35, 0.2, 1.3), ('thud', 8.4, 0.6, 0.3),
       ('door', 11.5, 0.3, 0.7), ('whoosh', 11.9, 0.6, 1.4), ('rustle', 13.2, 0.0, 0.6), ('creak', 15.35, -0.8, 0.8), ('steps', 15.4, -0.5, 1.0, 4, 0.22),
       ('click', 16.7, 0.2, 0.8), ('rustle', 20.0, 0.0, 0.6), ('rustle', 21.8, 0.0, 1.2)]
foley(ev)
for k in range(30): put(tick(0.2) * 0.3, 2.4 + k * 0.12 + rng.uniform(0, 0.05), 1.0, rng.uniform(-0.6, 0.6))   # cafeteria chatter of trays
section(0.3, 6.0, ['D', 'Bm' if False else 'Em', 'G', 'A'], beat=0.5, arp_ch=1, arp_v=50, pad_v=28)
melody([(0.3, 78, 0.5), (0.8, 81, 0.5), (1.3, 86, 1.0), (2.4, 85, 0.5), (2.9, 83, 1.0), (4.2, 81, 0.5), (4.7, 78, 1.0)], ch=0, v=60)
section(6.0, 12.4, ['Em', 'C', 'G', 'D'], beat=0.8, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
melody([(7.6, 76, 1.0), (9.0, 74, 1.0), (10.4, 71, 1.6)], ch=1, v=46)
chord(12.4, 'C', 1.6, ch=2, v=36); chord(14.0, 'D', 1.4, ch=2, v=44)
for j, n_ in enumerate([74, 78, 81, 86]): nf(13.4 + j * 0.12, 4, n_ + 12, 50, 0.7)
section(15.4, 30.2, ['G', 'D', 'Em', 'C', 'G', 'D', 'G'], beat=0.5, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True)
melody([(17.2, 79, 0.5), (17.7, 83, 0.5), (18.2, 86, 1.0), (19.3, 84, 0.5), (19.8, 83, 1.0), (21.0, 81, 0.5), (21.5, 83, 0.5), (22.0, 86, 1.2), (23.4, 88, 0.6), (24.0, 86, 0.6), (25.3, 91, 2.2), (28.0, 86, 0.6), (28.6, 91, 1.6)], ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
