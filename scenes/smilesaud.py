import os; os.environ.setdefault('FT', '30')
from ascore import *
from smiles import GIVE, CLEAR, OFFER3, LEAVE3, HERCLOUD, WINDOW, UMB, HERCLEAR, GREEN, DRIVE, SUN, THESIS_T
# Own score. A grey rain-piano in A minor; every flower handed over rings a small rising celesta
# "smile" figure (own 3-note motif); the shut window drops to D minor; the umbrella lifts to F major
# and the street opens into a full C-major chorus of the same motif when the sky clears.

# rain bed (procedural noise from akit), fades out as the sky clears
n = N; tt = np.arange(n) / SR
r = norm(bp(rng.standard_normal(n), 900, 7000)) * 0.05
r *= np.clip((20.8 - tt) / 1.8, 0, 1)[:]
sfx[:, 0] += r; sfx[:, 1] += np.roll(r, 700)
for k in range(140):                       # single drops on the roof / puddles
    t_ = rng.uniform(0, 20.0)
    put(drip(0.4) * 0.25, t_, 1.0, rng.uniform(-0.7, 0.7))
foley([('room', 0, 0, 300)])

def smile(t0, v=52, tr=0):
    for j, n_ in enumerate([76, 79, 84]): nf(t0 + j * 0.12, 4, n_ + tr, v, 0.6)

# 1) grey street
section(0.0, 5.2, ['Am', 'F', 'C', 'G'], beat=0.62, arp_ch=1, arp_v=34, pad_v=20, pattern=(0, 2, 3, 2))
melody([(0.4, 69, 1.0), (1.7, 67, 0.8), (2.9, 64, 1.1), (4.1, 67, 1.0)], ch=1, v=40)
# 2) car to car – each flower brightens the harmony
section(5.2, 12.6, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G'], beat=0.5, arp_ch=6, arp_v=40, pad_v=24, bass=True, pattern=(0, 2, 3, 2, 1, 2))
for k, g in enumerate(GIVE):
    smile(g, 50 + k * 4, tr=[0, 2, 4][k])
    foley([('rustle', g - 0.1, -0.1, 0.6), ('chime', CLEAR[k], 0.1, 0.8)])
foley([('steps', 3.3, -0.5, 0.45, 7, 0.24), ('steps', 6.8, -0.2, 0.45, 5, 0.24), ('steps', 9.4, 0.0, 0.45, 5, 0.24), ('steps', 12.0, 0.2, 0.45, 4, 0.25)])
# 3) the window stays shut; the rain is on her now
section(12.6, WINDOW, ['Dm', 'Am', 'Dm', 'Em'], beat=0.7, arp_ch=1, arp_v=32, pad_v=22, pattern=(0, 2, 3, 2))
melody([(OFFER3 + 0.2, 72, 0.5), (OFFER3 + 0.7, 71, 0.5), (OFFER3 + 1.2, 69, 1.4), (HERCLOUD + 0.3, 64, 0.8), (HERCLOUD + 1.1, 62, 1.2)], ch=1, v=38)
foley([('rustle', LEAVE3, 0.1, 0.5)])
# 4) the window comes down – umbrella
foley([('whoosh', WINDOW, 0.2, 0.5), ('click', UMB - 0.35, 0.1, 1.0), ('whoosh', UMB - 0.3, 0.0, 0.9), ('rustle', UMB - 0.2, 0.0, 0.9)])
chord(WINDOW, 'F', UMB - WINDOW, ch=2, v=30); nf(WINDOW, 5, 41, 48, UMB - WINDOW)
section(UMB, GREEN, ['F', 'C', 'G', 'Am'], beat=0.56, arp_ch=6, arp_v=44, pad_v=30, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(UMB + 0.3, 72, 0.6), (UMB + 0.9, 74, 0.6), (UMB + 1.5, 76, 1.2)], ch=0, v=50)
smile(CLEAR[3], 54, tr=5)
foley([('chime', CLEAR[3] + 0.05, 0.1, 0.9), ('chime', HERCLEAR, -0.1, 1.0)])
# 5) green light – the cars leave dry, the sky opens
foley([('ding', GREEN, 0.4, 0.5), ('bus', DRIVE - 0.2, 0.5, 0.6), ('bus', DRIVE + 0.6, 0.2, 0.5), ('bus', DRIVE + 1.3, -0.2, 0.4)])
section(GREEN, THESIS_T, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.5, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for k, t0 in enumerate([SUN, SUN + 1.0, SUN + 2.0]): smile(t0, 54 + k * 3, tr=[0, 3, 8][k])
melody([(GREEN + 0.4, 76, 0.5), (GREEN + 0.9, 79, 0.5), (GREEN + 1.4, 84, 1.0), (GREEN + 2.6, 83, 0.5), (GREEN + 3.1, 79, 1.2)], ch=0, v=56, dbl=1)
# 6) thesis
section(THESIS_T, 30.0, ['F', 'C', 'G', 'C'], beat=0.58, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(THESIS_T + 0.3, 76, 0.6), (THESIS_T + 0.9, 79, 0.6), (THESIS_T + 1.5, 84, 1.4), (THESIS_T + 3.0, 81, 0.6), (THESIS_T + 3.6, 79, 1.6)], ch=0, v=58, dbl=1)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.2 + j * 0.1, 4, n_, 44, 1.0)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
