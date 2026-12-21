import os; os.environ.setdefault('FT', '30')
from ascore import *
from lastmile import STOP, JOIN0, GRAB, GO, CROSS, DROP, HOME, TURN, THESIS_T, SPD_D, kf
# Own score: a driving minor pulse that runs out of breath, a held suspension when the stranger
# arrives, a lift when they run together, and an own 6-note "last mile" motif that blooms at the finish.
def motif(t0, ch=0, v=58, sc=1.0, dbl=None, tr=0):
    m = [(0, 72, 0.5), (0.5, 74, 0.5), (1.0, 76, 1.0), (2.0, 79, 0.5), (2.5, 76, 0.5), (3.0, 74, 1.5)]
    melody([(t0 + a * sc, n_ + tr, d * sc) for a, n_, d in m], ch=ch, v=v, dbl=dbl)
foley([('room', 0, 0, 500)])
# running footsteps (her) – slow down with her speed, stop at mile 25
t = 0.15
while t < 30:
    v = kf(t, SPD_D) if t < 19.6 else (300 if t < 20.6 else 0)
    if v > 60:
        put(footstep('concrete', 0.16 * v / 330), t, 1.0, -0.1)
        t += 0.36 * 330 / max(v, 160)
    else:
        t += 0.1
# 1) heavy pulse
section(0.0, 6.4, ['Am', 'F', 'C', 'G'], beat=0.42, arp_ch=1, arp_v=40, pad_v=22, bass=True, pattern=(0, 2, 3, 2))
melody([(0.3, 69, 0.8), (1.9, 72, 0.8), (3.5, 71, 0.8), (5.0, 67, 1.2)], ch=0, v=44)
# 2) running out of breath
section(6.4, JOIN0, ['Am', 'F'], beat=0.8, arp_ch=1, arp_v=30, pad_v=18, pattern=(0, 2, 3, 2))
for i in range(5): put(thud(0.5) * 0.5, STOP + 0.1 + i * 0.75, 1.0, 0.0)          # heartbeat
foley([('whoosh', JOIN0 - 0.1, -0.6, 0.6), ('steps', JOIN0 + 0.1, -0.6, 0.7, 6, 0.19)])
# 3) the stranger – suspension, then the strap
chord(JOIN0 + 0.4, 'Dm', GRAB - JOIN0 - 0.4, ch=2, v=34)
melody([(JOIN0 + 1.4, 74, 0.6), (JOIN0 + 2.0, 72, 1.2)], ch=0, v=40)
foley([('rustle', GRAB, -0.2, 1.0)])
chord(GRAB, 'F', GO - GRAB, ch=2, v=40); nf(GRAB, 5, 41, 52, GO - GRAB)
for k in range(6): nf(GRAB + 0.1 + k * 0.12, 6, [65, 69, 72, 77][k % 4], 34 + k * 3, 0.4)
chord(GO - 0.3, 'G', 0.6, ch=2, v=44)
# 4) together
section(GO, CROSS - 0.1, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G'], beat=0.46, arp_ch=6, arp_v=44, pad_v=30, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
motif(GO + 1.2, ch=0, v=50)
motif(GO + 4.4, ch=0, v=54, tr=2)
# 5) the finish line
foley([('whoosh', CROSS - 0.25, 0.0, 1.0), ('chime', CROSS, 0.0, 1.2), ('thud', DROP + 0.35, 0.1, 1.2)])
section(CROSS, TURN, ['C', 'Am', 'F', 'G'], beat=0.5, arp_ch=6, arp_v=50, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
motif(CROSS + 0.1, ch=0, v=64, dbl=1)
# 6) she turns – he's already gone back
section(TURN, THESIS_T, ['F', 'C', 'Dm', 'G'], beat=0.6, arp_ch=1, arp_v=38, pad_v=28, bass=True, pattern=(0, 2, 3, 2))
melody([(TURN + 0.3, 76, 0.6), (TURN + 1.0, 74, 0.6), (TURN + 1.7, 72, 1.0)], ch=0, v=46)
foley([('steps', HOME, -0.3, 0.5, 8, 0.24)])
# 7) thesis – the motif in full
section(THESIS_T, 30.0, ['C', 'G', 'Am', 'F', 'C'], beat=0.56, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
motif(THESIS_T + 0.2, ch=0, v=60, dbl=1, sc=1.1)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.2 + j * 0.1, 4, n_, 44, 1.0)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
