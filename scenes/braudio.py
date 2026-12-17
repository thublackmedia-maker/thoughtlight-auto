import os; os.environ.setdefault('FT', '30')
from ascore import *
from braid import STAGES, WED
ev = [('room', 0, 0, 380), ('clock', 0.3, -0.6, 1.0, 9)]
for (s0, lab, gs, q) in STAGES[:3]:
    if s0 > 0: ev.append(('whoosh', s0 - 0.15, 0.0, 0.5))
    for k in range(6): ev.append(('rustle', s0 + 0.4 + k * 0.25, 0.0, 0.35))
ev += [('whoosh', 8.85, 0.0, 0.5), ('steps', 9.0, -0.4, 1.0, 3, 0.22), ('steps', 11.2, -0.4, 1.0, 4, 0.22), ('creak2', 12.9, 0.5, 1.0), ('thud', 13.6, 0.5, 0.5),
       ('whoosh', WED - 0.15, 0.0, 0.6), ('rustle', 16.9, 0.0, 0.6)]
for k in range(9): ev.append(('rustle', 17.4 + k * 0.25, 0.0, 0.35))
ev += [('creak', 21.15, -0.8, 1.0), ('steps', 20.7, -0.4, 0.8, 8, 0.4)]
foley(ev)
section(0.3, 9.0, ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G'], beat=0.55, arp_ch=1, arp_v=50, pad_v=28)
melody([(0.3, 76, 0.5), (0.85, 79, 0.5), (1.4, 84, 1.0), (2.5, 83, 0.5), (3.05, 81, 1.0), (4.4, 79, 0.5), (4.95, 77, 0.5), (5.5, 76, 1.0), (6.6, 74, 0.5), (7.15, 76, 0.5), (7.7, 79, 1.2)], ch=0, v=60)
section(9.0, 14.6, ['Am', 'F', 'Dm', 'G'], beat=0.8, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
melody([(9.6, 76, 1.2), (11.2, 74, 1.2), (12.8, 72, 2.0)], ch=1, v=48)
chord(WED, 'F', 1.4, ch=2, v=36); chord(WED + 1.4, 'G', 1.6, ch=2, v=44)
section(17.2, 30.2, ['C', 'G', 'Am', 'F', 'C', 'G', 'C'], beat=0.55, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True)
melody([(17.2, 76, 0.5), (17.75, 79, 0.5), (18.3, 84, 1.0), (19.4, 83, 0.5), (19.95, 81, 1.0), (21.0, 79, 0.5), (21.55, 81, 0.5), (22.1, 84, 1.2),
        (23.5, 86, 0.6), (24.1, 84, 0.6), (24.7, 83, 0.6), (25.3, 84, 2.4), (28.0, 79, 0.6), (28.6, 84, 1.6)], ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
