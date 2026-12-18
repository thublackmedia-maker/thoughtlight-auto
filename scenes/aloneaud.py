import os; os.environ.setdefault('FT', '30')
from ascore import *
from alone import HAT_ON, HAT_OFF, SHAVE_M, SHAVE_S, SPRING
# Own chord progression + own melody (no borrowed tunes). D minor autumn -> F major spring.
def buzz(d, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR
    saw = 2 * ((t_ * 118) % 1) - 1
    x = bp(saw + 0.3 * rng.standard_normal(n), 180, 3200) * (0.85 + 0.15 * np.sin(2 * np.pi * 7 * t_))
    e = np.ones(n); a = int(0.06 * SR); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a)
    return norm(x) * e * 0.07 * w
def leaf_fall(t0, n, dt, pan):
    for i in range(n): put(rustle(0.25, 0.35), t0 + i * dt + rng.uniform(0, 0.05), 1.0, pan)
# bathroom: soft room tone, faucet drip, rain outside in October
foley([('room', 0, 0, 350)])
put(norm(lp(rng.standard_normal(int(SPRING * SR)), 700)) * 0.018, 0.0, 1.0, -0.4)
for k in range(8): put(drip(0.5), 0.9 + k * 2.6, 1.0, 0.6)
leaf_fall(0.3, 7, 0.65, 0.0)
foley([('rustle', HAT_ON, 0.0, 0.9)])
foley([('creak', 6.55, -0.7, 0.9), ('steps', 9.0, -0.5, 0.8, 5, 0.22), ('rustle', 10.1, -0.1, 0.8), ('rustle', HAT_OFF + 0.3, 0.0, 0.6)])
put(click(0.5), SHAVE_M[0] - 0.12, 1.0, 0.0)
put(buzz(SHAVE_M[1] - SHAVE_M[0] + 0.2), SHAVE_M[0] - 0.1, 1.0, 0.0)
leaf_fall(SHAVE_M[0] + 0.2, 10, 0.17, 0.05)
put(click(0.5), SHAVE_S[0] - 0.12, 1.0, -0.3)
put(buzz(SHAVE_S[1] - SHAVE_S[0] + 0.2, 1.1), SHAVE_S[0] - 0.1, 1.0, -0.3)
leaf_fall(SHAVE_S[0] + 0.2, 9, 0.16, -0.3)
foley([('rustle', 15.3, 0.1, 0.8), ('thud', 20.3, -0.1, 0.5), ('whoosh', SPRING - 0.3, 0.0, 1.0), ('chime', SPRING, 0.0, 1.0)])
for k in range(5): put(chirp(0.5), SPRING + 0.8 + k * 1.1 + rng.uniform(0, 0.3), 1.0, -0.6)
# ---------------- music ----------------
B = 0.62
# 1) October: slow minor piano with a falling line
section(0.2, 8.8, ['Dm', 'Bb', 'F', 'C'], beat=1.1, arp_ch=1, arp_v=40, pad_v=20, pattern=(0, 2, 3, 2))
melody([(0.3, 74, 1.0), (1.4, 72, 0.6), (2.0, 69, 1.4), (3.6, 70, 0.6), (4.2, 69, 0.6), (4.8, 65, 1.6), (6.6, 67, 0.6), (7.2, 69, 0.6), (7.8, 72, 0.9)], ch=0, v=50)
# 2) he comes in; quiet cello under the clippers
section(8.8, 13.0, ['Gm', 'Dm'], beat=1.2, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
nf(8.8, 5, 43, 50, 2.1); nf(10.9, 5, 38, 52, 2.1)
chord(13.0, 'Bb', 1.8, ch=2, v=26); nf(13.0, 5, 34, 46, 1.8)
nf(13.3, 1, 69, 36, 0.8); nf(14.1, 1, 65, 34, 1.0)
# 3) the twist: lift
section(14.8, 17.6, ['Bb', 'C'], beat=0.6, arp_ch=6, arp_v=44, pad_v=28, bass=True)
for k in range(6): nf(17.0 + k * 0.1, 4, [72, 77, 81, 84, 89, 93][k], 38 + k * 3, 0.6)
# 4) the laugh: warm major
section(17.6, SPRING, ['F', 'C', 'Dm', 'Bb', 'F'], beat=0.62, arp_ch=6, arp_v=50, pad_v=38, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(18.0, 72, 0.9), (18.9, 77, 0.6), (19.5, 76, 0.6), (20.1, 74, 1.2), (21.3, 72, 0.6), (21.9, 74, 0.6), (22.5, 77, 1.6)], ch=0, v=58, dbl=1)
# 5) spring: bright and open
section(SPRING, 30.0, ['F', 'Bb', 'C', 'F'], beat=0.6, arp_ch=6, arp_v=52, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(SPRING + 0.4, 81, 1.0), (SPRING + 1.4, 79, 0.6), (SPRING + 2.0, 77, 1.2), (SPRING + 3.4, 79, 0.6), (SPRING + 4.0, 81, 1.4)], ch=0, v=56)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.6)
