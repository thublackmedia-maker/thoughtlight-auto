import os; os.environ.setdefault('FT', '30')
from ascore import *
from warmchair import MONTHS, XMAS, DOOR_OPEN, BRO_IN, BAG_DROP, KIDS_UP, CATCH, PUT_DOWN, SIT_T, WRAP
# Own chords and an original melody (no borrowed tunes).
ev = [('room', 0, 0, 300)]
ev += [('click', t0 + 0.35, 0.3, 0.8) for (t0, _) in MONTHS[1:7]]
ev += [('clock', XMAS + 0.2, 0.3, 0.9, 3)]
ev += [('creak', DOOR_OPEN - 0.05, 0.7, 1.0), ('whoosh', DOOR_OPEN + 0.05, 0.7, 1.4), ('bark', DOOR_OPEN + 0.3, 0.5, 0.9), ('bark', DOOR_OPEN + 0.62, 0.6, 0.8),
       ('steps', BRO_IN, 0.6, 1.0, 4, 0.26), ('thud', BAG_DROP, 0.7, 1.0), ('steps', KIDS_UP + 0.2, -0.2, 0.6, 8, 0.17),
       ('rustle', CATCH, 0.3, 1.0), ('bell', CATCH + 0.05, 0.0, 0.7), ('chime', CATCH + 1.0, 0.2, 0.9),
       ('steps', PUT_DOWN + 0.4, 0.2, 0.7, 2, 0.3), ('creak2', SIT_T + 0.2, 0.1, 0.8), ('rustle', WRAP - 0.2, 0.0, 0.9), ('chime', 25.1, 0.0, 0.6)]
foley(ev)
# 1) months passing: soft music-box arpeggio, G major colour
section(0.1, 11.0, ['G', 'Em', 'C', 'D', 'G', 'Em', 'C', 'D'], beat=0.68, arp_ch=1, arp_v=38, pad_v=20, pattern=(0, 2, 3, 2, 4, 3))
mel = [(0.1, 74, 1.0), (1.45, 71, 0.6), (2.1, 72, 1.2), (3.5, 69, 0.6), (4.1, 71, 1.3), (5.5, 74, 0.6), (6.2, 76, 1.2), (7.6, 74, 0.7), (8.3, 72, 0.6), (9.0, 71, 0.7), (9.7, 69, 1.2)]
melody(mel, ch=0, v=50)
# 2) December, Christmas Eve: thinner, minor
section(11.0, 16.0, ['C', 'Am', 'Em', 'D'], beat=0.75, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
melody([(12.3, 71, 1.0), (13.6, 69, 1.0), (14.8, 67, 1.1)], ch=0, v=44)
# 3) door: suspended lift
chord(DOOR_OPEN, 'Am', 1.2, ch=2, v=32); chord(DOOR_OPEN + 1.2, 'D', CATCH - DOOR_OPEN - 1.2, ch=2, v=40)
for k in range(10): nf(DOOR_OPEN + 0.25 + k * 0.19, 6, [62, 66, 69, 74][k % 4] + 12, 32 + k * 3, 0.4)
# 4) the catch: full and warm
section(CATCH, PUT_DOWN + 0.4, ['G', 'D', 'Em', 'C'], beat=0.6, arp_ch=6, arp_v=50, pad_v=38, bass=True, strings=True, pattern=(0, 2, 3, 2, 4, 3))
melody([(CATCH, 79, 1.0), (CATCH + 1.05, 78, 0.5), (CATCH + 1.6, 76, 0.5), (CATCH + 2.1, 74, 1.0), (CATCH + 3.2, 76, 0.5), (CATCH + 3.7, 78, 0.5), (CATCH + 4.2, 79, 1.4)], ch=0, v=64, dbl=4)
section(PUT_DOWN + 0.4, 25.0, ['C', 'G', 'D'], beat=0.62, arp_ch=6, arp_v=44, pad_v=34, bass=True, strings=True)
melody([(SIT_T, 74, 0.8), (SIT_T + 0.9, 76, 0.8), (WRAP + 0.4, 78, 1.2)], ch=0, v=56)
# 5) thesis: cadence home
section(25.0, 29.4, ['C', 'D', 'Em', 'G'], beat=0.7, arp_ch=6, arp_v=46, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
melody([(25.1, 74, 1.0), (26.2, 76, 1.0), (27.3, 78, 0.9), (28.3, 79, 1.4)], ch=0, v=58)
for j, n_ in enumerate([86, 91, 95, 98]): nf(28.4 + j * 0.1, 4, n_, 44, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
