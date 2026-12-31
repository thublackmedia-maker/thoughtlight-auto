import os; os.environ.setdefault('FT', '30')
from ascore import *
from chimney import NIGHTS, NSEG, ZOOM, THU, STOP, DROPS, NOTE_T, TRUCK_GO, DOOR, FIRE, HEART, THESIS
# Original score: lonely A-minor piano over a winter street, a warm pulse when he stops,
# and a full major lift when her fire is lit.
ev = [('room', 0, 0, 260)]
for (t0, lab) in NIGHTS:
    ev += [('bus', t0 - 0.2, -0.4, 0.8)]
ev += [('bus', THU - 0.2, -0.4, 1.0), ('door', STOP + 0.05, -0.2, 0.5)]
for d in DROPS:
    ev += [('steps', d - 0.36, -0.2, 0.6, 3, 0.12), ('thud', d, -0.25, 0.9), ('thud', d + 0.06, -0.25, 0.6)]
ev += [('steps', 15.75, 0.0, 0.5, 3, 0.12), ('click', NOTE_T + 0.3, 0.1, 0.8), ('rustle', NOTE_T + 0.35, 0.1, 0.5),
       ('steps', 16.7, -0.2, 0.5, 4, 0.13), ('door', 17.25, -0.3, 0.5), ('bus', TRUCK_GO, 0.3, 0.8),
       ('creak', DOOR - 0.05, 0.0, 0.9), ('rustle', 19.05, 0.0, 0.6),
       ('door', 20.85, 0.0, 0.5), ('scratch', FIRE - 0.15, 0.0, 0.5), ('whoosh', HEART, 0.0, 1.0), ('chime', HEART + 0.9, 0.0, 1.0)]
foley(ev)
# 1) lonely street: sparse piano + music-box melody, A minor
section(0.0, ZOOM, ['Am', 'F', 'C', 'G', 'Am', 'F'], beat=0.84, arp_ch=1, arp_v=40, pad_v=22, pattern=(0, 2, 3, 2))
mel = [(0.4, 76, 0.8), (1.25, 74, 0.4), (1.65, 72, 1.2), (3.1, 72, 0.8), (3.9, 71, 0.4), (4.3, 69, 1.4),
       (6.0, 76, 0.8), (6.85, 77, 0.4), (7.25, 76, 0.8), (8.1, 74, 0.6), (8.7, 72, 1.3)]
melody(mel, ch=0, v=58)
# 2) close-up on her window: almost nothing, a held cold chord
chord(ZOOM, 'Am', 2.6, ch=2, v=30); nf(ZOOM + 0.3, 4, 81, 34, 1.4); nf(ZOOM + 1.4, 4, 79, 30, 1.2)
# 3) Thursday: a quiet determined pulse, building
section(THU, TRUCK_GO, ['F', 'G', 'Am', 'F', 'C', 'G'], beat=0.5, arp_ch=6, arp_v=46, pad_v=30, bass=True, pattern=(0, 2, 1, 3))
melody([(STOP + 0.2, 72, 0.6), (STOP + 0.9, 74, 0.6), (STOP + 1.6, 76, 1.0), (DROPS[1] + 0.4, 77, 0.6), (DROPS[2] - 0.1, 76, 0.6), (DROPS[2] + 0.5, 74, 1.2)], ch=0, v=60)
# 4) the note: suspended, tender
section(DOOR, FIRE - 0.1, ['F', 'Dm', 'G'], beat=0.7, arp_ch=1, arp_v=44, pad_v=34, pattern=(0, 2, 3, 2))
melody([(19.45, 79, 0.5), (19.95, 77, 0.5), (20.45, 76, 0.6)], ch=4, v=48)
# 5) fire: full warm C major lift with strings + choir to the end
section(FIRE, THESIS, ['C', 'G', 'Am', 'F'], beat=0.5, arp_ch=6, arp_v=54, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(FIRE + 0.1, 72, 0.5), (FIRE + 0.6, 76, 0.5), (FIRE + 1.1, 79, 1.1), (HEART + 1.0, 84, 1.2), (23.0, 81, 0.5), (23.5, 79, 0.5), (24.0, 77, 0.5), (24.5, 76, 0.8)], ch=0, v=66, dbl=4)
section(THESIS, 29.6, ['F', 'G', 'Am', 'F', 'G', 'C'], beat=0.66, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
melody([(THESIS + 0.1, 76, 0.7), (THESIS + 0.8, 77, 0.6), (THESIS + 1.5, 79, 1.2), (27.6, 77, 0.6), (28.2, 76, 0.6), (28.8, 72, 1.0)], ch=0, v=60)
for j, n_ in enumerate([84, 88, 91, 96]): nf(29.0 + j * 0.1, 4, n_, 46, 0.8)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
