import os; os.environ.setdefault('FT', '30')
from ascore import *
from teach import LATER, ARRIVE, SAM
ev = [('room', 0, 0, 380), ('steps', 0.0, 0.5, 0.8, 8, 0.3), ('rustle', 4.0, 0.1, 0.8), ('rustle', 4.4, 0.1, 0.6), ('clock', 6.2, -0.4, 1.4, 3),
      ('scratch', 6.6, 0.0, 1.6), ('bell', 9.4, 0.6, 0.7), ('rustle', 9.8, 0.0, 1.0), ('whoosh', LATER - 0.15, 0.0, 0.6), ('rustle', 12.0, -0.6, 0.6), ('thud', 13.0, -0.6, 0.3),
      ('creak', ARRIVE - 0.3, -0.9, 1.0)]
for i in range(5): ev.append(('steps', ARRIVE + i * 0.5, -0.7, 0.8, 3, 0.3))
ev += [('steps', SAM, -0.7, 1.0, 4, 0.25), ('rustle', SAM + 1.8, 0.0, 1.2)]
foley(ev)
w = norm(hp(rng.standard_normal(int(2.4 * SR)), 3000)) * 0.012
put(w, 0.2, 1.0, 0.2)
section(0.3, LATER, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.6, arp_ch=1, arp_v=48, pad_v=28)
melody([(0.3, 76, 0.6), (0.9, 79, 0.6), (1.5, 81, 1.2), (2.8, 79, 0.6), (3.4, 76, 1.2), (4.6, 77, 0.6), (5.2, 79, 1.2), (6.6, 72, 1.2), (7.9, 74, 0.6), (8.5, 76, 1.4), (9.7, 84, 1.2)], ch=0, v=58)
for j, n_ in enumerate([84, 88, 91, 96]): nf(4.4 + j * 0.1, 4, n_, 50, 0.7)
section(LATER, ARRIVE, ['Am', 'F'], beat=0.9, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
section(ARRIVE, 30.2, ['C', 'G', 'Am', 'F', 'C', 'G', 'C'], beat=0.6, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True)
melody([(ARRIVE + 0.6, 76, 0.6), (ARRIVE + 1.2, 79, 0.6), (ARRIVE + 1.8, 84, 1.2), (ARRIVE + 3.2, 83, 0.6), (ARRIVE + 3.8, 81, 1.2), (ARRIVE + 5.2, 79, 0.6),
        (ARRIVE + 5.8, 81, 0.6), (ARRIVE + 6.6, 84, 1.4), (ARRIVE + 8.2, 86, 0.6), (ARRIVE + 8.8, 84, 0.6), (ARRIVE + 11.3, 88, 2.2), (ARRIVE + 14.0, 84, 1.6)], ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
