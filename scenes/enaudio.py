import os; os.environ.setdefault('FT', '30')
from ascore import *
from english import PTN, NIGHTS, GRAD, CARDS
ev = [('room', 0, 0, 380), ('clock', 0.3, -0.5, 1.4, 2), ('scratch', 0.3, 0.0, 1.0)]
for (a0, a1, w, s) in CARDS: ev.append(('rustle', a0 - 0.05, 0.0, 0.5))
ev += [('whoosh', PTN - 0.15, 0.0, 0.5), ('whoosh', NIGHTS - 0.15, 0.0, 0.5), ('clock', NIGHTS + 0.3, -0.5, 1.4, 6), ('scratch', NIGHTS + 1.0, 0.0, 2.0),
       ('steps', 11.0, 0.6, 0.8, 3, 0.25), ('rustle', 11.9, 0.0, 1.0), ('whoosh', GRAD - 0.15, 0.0, 0.6), ('rustle', GRAD + 6.0, 0.2, 0.7), ('rustle', GRAD + 6.4, -0.5, 1.0),
       ('steps', GRAD + 9.6, 0.0, 1.0, 4, 0.22), ('rustle', GRAD + 10.5, -0.3, 1.2)]
foley(ev)
def clap(w=1.0):
    n = int(0.06 * SR); return bp(rng.standard_normal(n), 900, 5000) * env(n, 0.0005, 0.01) * w * 0.35
for k in range(160):
    put(clap(rng.uniform(0.4, 1.0)), GRAD + 7.0 + rng.uniform(0, 3.0) * (1 if k < 120 else 0.4), 1.0, rng.uniform(-0.8, 0.8))
section(0.3, PTN, ['Dm', 'Bb'], beat=0.7, arp_ch=1, arp_v=44, pad_v=24)
melody([(0.3, 74, 0.7), (1.0, 77, 0.7), (1.7, 81, 1.0)], ch=0, v=54)
section(PTN, NIGHTS, ['Gm', 'Dm', 'Bb', 'A'], beat=0.9, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
section(NIGHTS, GRAD, ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'C'], beat=0.7, arp_ch=1, arp_v=42, pad_v=26)
melody([(NIGHTS + 0.4, 74, 0.7), (NIGHTS + 1.1, 77, 0.7), (NIGHTS + 1.8, 81, 1.2), (NIGHTS + 3.2, 79, 0.7), (NIGHTS + 3.9, 77, 1.2), (NIGHTS + 5.2, 76, 1.0)], ch=0, v=56)
chord(GRAD, 'Bb', 2.8, ch=2, v=34); chord(GRAD + 2.8, 'C', 3.0, ch=2, v=42)
melody([(GRAD + 1.0, 77, 1.0), (GRAD + 2.2, 81, 1.0), (GRAD + 3.4, 79, 1.0), (GRAD + 4.6, 76, 1.2)], ch=1, v=50)
section(GRAD + 6.0, 30.2, ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'F'], beat=0.7, arp_ch=1, arp_v=54, pad_v=46, bass=True, strings=True, choir=True)
melody([(GRAD + 6.0, 77, 0.7), (GRAD + 6.7, 81, 0.7), (GRAD + 7.4, 84, 1.4), (GRAD + 9.0, 82, 0.7), (GRAD + 9.7, 81, 1.3), (GRAD + 11.2, 79, 0.7), (GRAD + 11.9, 81, 0.7),
        (GRAD + 12.6, 84, 1.6), (GRAD + 14.4, 86, 2.0), (GRAD + 16.6, 89, 1.6)], ch=0, v=70, dbl=1)
for j, n_ in enumerate([84, 89, 93, 96]): nf(GRAD + 6.0 + j * 0.1, 4, n_, 52, 0.7)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
