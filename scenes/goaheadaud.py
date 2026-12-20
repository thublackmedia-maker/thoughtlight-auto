import os; os.environ.setdefault('FT', '30')
from ascore import *
from goahead import ERAS, STOP, SIT_T, TAKE, RISE, STARB, CUT, WISH, ANSWER
# Own chord progressions + own melody (no borrowed tune). A waltz-like walk through four seasons,
# thinning to a lone piano on the hill, a rising lift for the lantern, warm strings for the window.
foley([('room', 0, 0, 260)])
for i in range(int(STOP / 0.46)):            # their steps along the road, side by side
    t = 0.2 + i * 0.46 * (1.0 if 0.2 + i * 0.46 < 8.0 else 1.25)
    if t < STOP - 0.3: foley([('step', t, -0.15 if i % 2 else 0.15, 0.55)])
put(wind_gust(2.2, 0.8) * 0.25, 8.0, 1.0, 0.2)
foley([('rustle', SIT_T + 0.2, -0.1, 0.8), ('rustle', TAKE + 0.2, 0.0, 0.7)])
foley([('whoosh', RISE + 0.1, 0.0, 0.8), ('whoosh', STARB - 0.2, 0.3, 1.1), ('chime', STARB, 0.3, 1.1)])
foley([('clock', CUT + 0.4, 0.4, 0.8, 5), ('creak2', CUT + 0.6, -0.2, 0.6), ('chime', ANSWER, 0.4, 0.9)])
# ---- music
# walk: four seasons, one phrase each
section(0.0, ERAS[1], ['F', 'C'], beat=0.66, arp_ch=1, arp_v=38, pad_v=20)
melody([(0.2, 72, 0.6), (0.85, 77, 0.6), (1.5, 76, 0.6), (2.15, 72, 0.5)], ch=4, v=48)
section(ERAS[1], ERAS[2], ['Dm', 'Bb'], beat=0.66, arp_ch=1, arp_v=40, pad_v=22, bass=True)
melody([(ERAS[1] + 0.1, 74, 0.6), (ERAS[1] + 0.75, 77, 0.6), (ERAS[1] + 1.4, 81, 0.9), (ERAS[1] + 2.2, 79, 0.5)], ch=0, v=50)
section(ERAS[2], ERAS[3], ['Gm', 'C'], beat=0.66, arp_ch=1, arp_v=38, pad_v=24, bass=True)
melody([(ERAS[2] + 0.1, 79, 0.6), (ERAS[2] + 0.75, 77, 0.6), (ERAS[2] + 1.4, 76, 0.9), (ERAS[2] + 2.2, 72, 0.5)], ch=0, v=48)
section(ERAS[3], STOP, ['F', 'Am', 'Dm'], beat=0.8, arp_ch=1, arp_v=34, pad_v=22)
melody([(ERAS[3] + 0.2, 77, 0.9), (ERAS[3] + 1.2, 76, 0.9), (ERAS[3] + 2.2, 74, 1.4)], ch=4, v=42)
# hill: sparse, minor
section(STOP, RISE, ['Dm', 'Bb', 'Gm', 'A'], beat=0.9, arp_ch=1, arp_v=32, pad_v=20, pattern=(0, 2, 3, 2))
melody([(12.95, 69, 0.9), (13.9, 72, 0.9), (15.15, 70, 0.9), (16.0, 69, 0.4)], ch=1, v=40)
# the lantern rises
chord(RISE, 'Bb', 1.2, ch=2, v=32); chord(RISE + 1.2, 'C', STARB - RISE - 1.2, ch=2, v=40); nf(RISE, 5, 34, 46, 1.2); nf(RISE + 1.2, 5, 36, 50, STARB - RISE - 1.2)
for k in range(10): nf(RISE + 0.3 + k * 0.2, 6, [60, 65, 69, 72][k % 4] + 12 * (k // 4), 32 + k * 2, 0.5)
chord(STARB, 'F', CUT - STARB + 0.3, ch=2, v=40)
# window: warm, full
section(CUT, 30.0, ['F', 'Dm', 'Bb', 'C', 'F', 'Bb', 'C', 'F'], beat=0.66, arp_ch=6, arp_v=44, pad_v=34, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(CUT + 0.3, 72, 0.9), (CUT + 1.2, 77, 0.6), (CUT + 1.8, 76, 0.6), (CUT + 2.4, 74, 1.4),
        (WISH + 0.1, 72, 0.6), (WISH + 0.7, 74, 0.6), (WISH + 1.3, 77, 1.2),
        (ANSWER, 81, 1.4), (ANSWER + 1.5, 79, 0.6), (ANSWER + 2.1, 77, 1.2),
        (25.0, 72, 0.6), (25.6, 77, 0.6), (26.2, 76, 0.6), (26.8, 74, 0.9), (27.8, 72, 0.6), (28.4, 77, 1.6)], ch=0, v=58, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
