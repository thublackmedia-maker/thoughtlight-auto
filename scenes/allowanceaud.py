import os; os.environ.setdefault('FT', '30')
from ascore import *
from allowance import CUTS, GIVE, OPEN, DRESS, PHOTO, HUG
# Own chord progressions + own melodies (no borrowed tunes). Playful piano for the living room, a ticking
# music-box montage for the year of saving, a held breath for the gift, warm full swell for "over the old one".
# ---- foley
foley([('room', 0, 0, 300), ('rustle', 1.2, -0.3, 0.6)])
for si in range(4):                       # one coin per season
    a = CUTS[1] + si * 2.5
    foley([('steps', a + 0.85, 0.1, 0.5, 3, 0.17), ('coin', a + 1.62, 0.3, 1.0), ('scratch', a + 1.8, 0.3, 0.5)])
foley([('steps', 15.1, 0.5, 0.6, 6, 0.2), ('rustle', GIVE, 0.0, 0.9), ('rustle', OPEN, 0.0, 1.2), ('whoosh', OPEN + 0.15, 0.0, 1.0),
       ('chime', OPEN + 0.6, 0.0, 1.0), ('rustle', DRESS, -0.1, 1.0), ('whoosh', PHOTO - 0.1, 0.0, 0.9), ('chime', PHOTO + 0.1, 0.0, 0.7),
       ('steps', HUG, -0.1, 0.5, 2, 0.2), ('rustle', HUG + 0.5, 0.0, 1.0)])
# ---- music
# A: living room, light and a little wistful
section(0.2, 5.0, ['C', 'Am', 'F', 'G'], beat=0.5, arp_ch=1, arp_v=38, pad_v=22, bass=True)
melody([(0.3, 76, 0.45), (0.75, 79, 0.45), (1.2, 81, 0.9), (2.4, 79, 0.45), (2.85, 76, 0.45), (3.3, 74, 1.4)], ch=4, v=50)
# B: the year – brighter, music box over a steady pulse; one phrase per season, each a step higher
section(5.0, 15.0, ['F', 'C', 'G', 'C', 'F', 'C', 'Dm', 'G'], beat=0.42, arp_ch=1, arp_v=40, pad_v=26, bass=True)
for si in range(4):
    a = 5.05 + si * 2.5; up = [0, 2, 4, 5][si]
    melody([(a, 72 + up, 0.3), (a + 0.32, 74 + up, 0.3), (a + 0.64, 76 + up, 0.6), (a + 1.6, 79 + up, 0.25), (a + 1.85, 84 + up, 0.6)], ch=0, v=54)
# C: game night, a held breath, then the reveal
section(15.0, OPEN, ['Am', 'Dm', 'F'], beat=0.6, arp_ch=1, arp_v=32, pad_v=22)
chord(OPEN, 'G', 0.6, ch=2, v=40); nf(OPEN, 5, 43, 54, 0.6)
section(OPEN + 0.6, DRESS, ['C', 'F', 'Am', 'G'], beat=0.5, arp_ch=6, arp_v=46, pad_v=34, bass=True, strings=True, pattern=(0, 2, 3, 2))
melody([(OPEN + 0.65, 79, 0.9), (OPEN + 1.6, 77, 0.45), (OPEN + 2.05, 76, 0.45), (OPEN + 2.5, 74, 0.9)], ch=0, v=56)
# D: over the old one – tender, then the full swell for the hug and thesis
section(DRESS, HUG, ['F', 'C', 'Dm', 'Am', 'F', 'G'], beat=0.55, arp_ch=1, arp_v=40, pad_v=28, bass=True, strings=True)
melody([(PHOTO, 72, 0.8), (PHOTO + 0.8, 74, 0.4), (PHOTO + 1.2, 76, 1.0)], ch=4, v=48)
section(HUG, 30.0, ['F', 'G', 'Em', 'Am', 'F', 'G', 'C'], beat=0.6, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(HUG + 0.1, 77, 1.0), (HUG + 1.1, 79, 0.5), (HUG + 1.6, 81, 1.4), (HUG + 3.2, 79, 0.6), (HUG + 3.8, 77, 0.6), (HUG + 4.4, 76, 1.4),
        (HUG + 6.0, 74, 0.6), (HUG + 6.6, 76, 0.6), (HUG + 7.2, 72, 2.2)], ch=0, v=60, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.6)
