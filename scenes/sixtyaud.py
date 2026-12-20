import os; os.environ.setdefault('FT', '30')
from ascore import *
from sixty import BELL, SPLIT, ERAS, HALL, GIVE, CARD, TICK, WRITE, BACK, THESIS
# Own progression (I-vi-IV-V, the "slow dance" feel of the 60s) and an own 7-note motif:
# shy on a music box in 1966, broken up across the years, returned in full on strings at YES.
def motif(t0, ch=0, v=56, sc=1.0, dbl=None, tr=0):
    m = [(0, 76, 0.5), (0.5, 79, 0.5), (1.0, 81, 0.75), (1.75, 79, 0.25), (2.0, 76, 1.0), (3.0, 74, 0.5), (3.5, 72, 1.4)]
    melody([(t0 + a * sc, n_ + tr, d * sc) for a, n_, d in m], ch=ch, v=v, dbl=dbl)
foley([('room', 0, 0, 380)])
# 1966 hallway
section(0.0, BELL, ['C', 'Am', 'F', 'G'], beat=0.56, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
motif(0.3, ch=0, v=52, sc=0.95)
foley([('bell', BELL, 0.5, 1.4), ('steps', BELL + 0.25, 0.6, 0.8, 6, 0.16), ('steps', BELL + 1.6, 0.4, 0.7, 8, 0.17), ('steps', BELL + 1.4, 0.2, 0.5, 6, 0.3)])
section(BELL + 0.6, SPLIT, ['Am', 'F'], beat=0.7, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
melody([(BELL + 1.0, 72, 0.6), (BELL + 1.7, 71, 0.6), (BELL + 2.4, 69, 1.2)], ch=0, v=40)
foley([('whoosh', SPLIT - 0.3, 0.0, 0.8)])
# two lives
foley([('chime', ERAS[0] + 0.15, -0.3, 0.8), ('chime', ERAS[0] + 0.35, 0.3, 0.8)])
section(ERAS[0], ERAS[1], ['C', 'G'], beat=0.6, arp_ch=6, arp_v=40, pad_v=24, bass=True)
melody([(ERAS[0] + 0.2, 76, 0.5), (ERAS[0] + 0.7, 79, 0.5), (ERAS[0] + 1.2, 81, 0.6)], ch=4, v=48)
section(ERAS[1], ERAS[2], ['Am', 'F'], beat=0.6, arp_ch=6, arp_v=38, pad_v=24, bass=True)
melody([(ERAS[1] + 0.2, 79, 0.5), (ERAS[1] + 0.7, 76, 1.0)], ch=4, v=46)
section(ERAS[2], ERAS[3], ['Dm', 'G'], beat=0.66, arp_ch=1, arp_v=34, pad_v=22, bass=True)
melody([(ERAS[2] + 0.2, 74, 0.6), (ERAS[2] + 0.9, 72, 1.0)], ch=1, v=42)
section(ERAS[3], HALL, ['Am', 'Em'], beat=0.85, arp_ch=1, arp_v=28, pad_v=18, pattern=(0, 2, 3, 2))
melody([(ERAS[3] + 0.3, 72, 0.9), (ERAS[3] + 1.3, 71, 1.4)], ch=0, v=36)
foley([('clock', ERAS[3] + 0.2, 0.3, 0.6, 2)])
# reunion: he walks in with the cane
for i in range(int((17.8 - HALL - 0.4) / 0.6)):
    foley([('step', HALL + 0.4 + i * 0.6, -0.4 + i * 0.08, 0.6)])
    if i % 2 == 0: put(tap(0.5) * 0.3, HALL + 0.45 + i * 0.6, 1.0, -0.4 + i * 0.08)
section(HALL, GIVE, ['F', 'C', 'Dm', 'G'], beat=0.66, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
motif(HALL + 0.4, ch=0, v=40, sc=1.15)
# the note: hold, paper, pen
chord(GIVE, 'F', CARD - GIVE + 0.6, ch=2, v=34); chord(CARD + 0.6, 'Dm', TICK - CARD - 0.6, ch=2, v=36)
foley([('rustle', GIVE - 0.5, 0.0, 0.7), ('rustle', CARD, 0.0, 1.0), ('scratch', TICK, 0.1, 0.5), ('scratch', WRITE, 0.1, 1.2)])
for k in range(6): nf(CARD + 0.3 + k * 0.22, 6, [65, 69, 72, 77][k % 4], 30 + k * 2, 0.5)
chord(TICK, 'G', WRITE - TICK, ch=2, v=40); nf(TICK, 5, 43, 50, WRITE - TICK)
foley([('chime', TICK + 0.4, 0.2, 0.9)])
section(WRITE, BACK, ['C', 'Am'], beat=0.6, arp_ch=6, arp_v=40, pad_v=30, bass=True)
# YES – the 1966 motif returns, full
foley([('whoosh', BACK - 0.15, 0.0, 0.8), ('chime', BACK, 0.0, 1.1)])
section(BACK, 30.0, ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G', 'C'], beat=0.56, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
motif(BACK + 0.2, ch=0, v=60, dbl=1)
motif(THESIS + 0.3, ch=0, v=62, dbl=1, sc=1.1)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.0 + j * 0.1, 4, n_, 44, 1.0)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
