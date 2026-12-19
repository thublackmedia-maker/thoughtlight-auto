import os; os.environ.setdefault('FT', '30')
from ascore import *
from sayonce import CUTS, CALL, MORPH, FLASH
# Own chord progressions + own melodies (no borrowed tunes). C major lullaby -> F swell on "DAD".
def splash(d=0.5, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR
    return norm(bp(rng.standard_normal(n), 400, 3000)) * np.exp(-t_ / 0.12) * 0.12 * w
# ---- foley
foley([('room', 0, 0, 300), ('door', 0.15, 0.6, 0.5), ('rustle', 2.75, 0.0, 1.0), ('steps', 1.95, -0.3, 0.5, 4, 0.2)])
put(water(4.2, 0.9), 4.4, 1.0, 0.0)
for k in range(7): put(splash(0.4, 1.0), 5.6 + k * 0.27, 1.0, -0.2)
put(water(4.0, 1.5), 8.6, 1.0, 0.1)
foley([('steps', 9.45, 0.4, 0.8, 7, 0.2), ('rustle', 10.7, 0.1, 0.8)])
foley([('clock', 12.7, 0.3, 1.0, 4), ('creak', 14.25, 0.5, 1.0), ('steps', 14.5, 0.4, 0.7, 4, 0.22), ('creak2', 14.7, -0.1, 0.8)])
foley([('steps', 16.95, 0.2, 0.6, 5, 0.2), ('whoosh', MORPH - 0.1, 0.0, 1.2), ('chime', MORPH, 0.0, 1.0), ('thud', CUTS[4] + 4.6, 0.2, 0.5),
       ('steps', CUTS[4] + 5.0, 0.0, 0.8, 4, 0.18), ('rustle', CUTS[4] + 5.8, 0.0, 1.2), ('click', FLASH - 0.02, 0.4, 1.4)])
# ---- music
melody([(0.3, 72, 0.6), (0.9, 76, 0.6), (1.5, 79, 1.2), (2.7, 77, 0.6), (3.3, 76, 0.6), (3.9, 74, 0.6)], ch=4, v=50)
section(0.3, 4.4, ['C', 'Am'], beat=0.6, arp_ch=1, arp_v=34, pad_v=20)
section(4.4, 8.6, ['F', 'C', 'G', 'C'], beat=0.5, arp_ch=1, arp_v=40, pad_v=24, bass=True)
melody([(4.5, 76, 0.5), (5.0, 77, 0.5), (5.5, 79, 1.0), (6.6, 81, 0.5), (7.1, 79, 0.5), (7.6, 76, 0.9)], ch=0, v=50)
section(8.6, 12.6, ['Am', 'F', 'C', 'G'], beat=0.5, arp_ch=1, arp_v=38, pad_v=24, bass=True)
melody([(8.7, 69, 0.9), (9.7, 72, 0.5), (10.2, 71, 0.9), (11.2, 67, 1.2)], ch=0, v=46)
section(12.6, 16.6, ['Dm', 'Am', 'F', 'G'], beat=0.6, arp_ch=1, arp_v=34, pad_v=22)
melody([(14.3, 74, 0.6), (14.9, 76, 0.6), (15.5, 72, 1.0)], ch=4, v=44)
section(16.6, CALL - 1.0, ['C', 'Em', 'F'], beat=0.5, arp_ch=1, arp_v=38, pad_v=26, bass=True)
chord(CALL - 1.0, 'Dm', 1.0, ch=2, v=26)                       # the pause: "Wait..."
chord(CALL, 'G', MORPH - CALL, ch=2, v=36); nf(CALL, 5, 43, 50, MORPH - CALL)
for k in range(6): nf(CALL + k * 0.1, 6, [55, 59, 62, 67, 71, 74][k], 36 + k * 3, 0.4)
section(MORPH, 30.0, ['F', 'C', 'G', 'Am', 'F', 'G', 'C'], beat=0.6, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(MORPH + 0.1, 77, 1.2), (MORPH + 1.3, 76, 0.6), (MORPH + 1.9, 74, 0.6), (MORPH + 2.5, 72, 1.4), (MORPH + 4.0, 79, 1.2), (MORPH + 5.2, 77, 0.6),
        (MORPH + 5.8, 76, 0.6), (MORPH + 6.4, 74, 1.4), (MORPH + 8.0, 72, 0.6), (MORPH + 8.6, 74, 0.6), (MORPH + 9.2, 76, 2.0)], ch=0, v=60, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.6)
