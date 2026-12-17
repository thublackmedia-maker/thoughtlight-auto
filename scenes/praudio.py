import os; os.environ.setdefault('FT', '30')
from akit import *
from paris import NEEDS
tt = np.arange(N) / SR
def coinc(w=1.0): return coin(w) * 0.6
for (a, b, step) in [(0.2, 2.0, 0.42), (3.1, 4.4, 0.42), (5.6, 7.1, 0.42), (8.3, 9.9, 0.45), (11.1, 13.3, 0.8)]:
    k = 0
    while a + k * step < b:
        put(coinc(0.7), a + k * step + rng.uniform(0, 0.05), 1.0, 0.2); k += 1
def cascade(t0, d, w=1.0, pan=0.0):
    for k in range(int(d * 28)):
        put(coinc(w * rng.uniform(0.3, 0.8)), t0 + rng.uniform(0, d), 1.0, pan + rng.uniform(-0.2, 0.2))
for (tn, who, nm, s) in NEEDS:
    for k in range(3): put(footstep('wood', 0.16), tn - 0.9 + k * 0.17, 1.0, -0.6)
    cascade(tn - 0.15, 0.6, 0.8, -0.3)
    for j, n_ in enumerate([84, 88, 91]): pass
put(door_creak(0.8, 0.8), 15.95, 1.0, -0.8)
for k in range(8): put(footstep('wood', 0.2), 16.15 + k * 0.17, 1.0, -0.6 + k * 0.1)
cascade(18.0, 1.4, 1.0, 0.2)
put(rustle(0.5, 1.4), 20.6, 1.0, -0.1)
put(rustle(0.6, 1.2), 22.0, 1.0, 0.0)
wh = norm(bp(rng.standard_normal(int(0.8 * SR)), 400, 5000)) * np.sin(np.pi * np.linspace(0, 1, int(0.8 * SR))) ** 2 * 0.15
put(wh, 23.3, 1.0, 0.0)
city = norm(lp(rng.standard_normal(N), 700)) * 0.02 * (tt > 23.75)
sfx[:, 0] += city; sfx[:, 1] += np.roll(city, 700)
# ---------- music: music-box waltz (A minor -> C), accordion in Paris ----------
B = 0.5
prog = [(0.3, 'Am'), (1.8, 'F'), (3.3, 'C'), (4.8, 'G'), (6.3, 'Am'), (7.8, 'F'), (9.3, 'C'), (10.8, 'G'), (12.3, 'Am'), (13.8, 'F')]
for i, (t0, c) in enumerate(prog):
    d = (prog[i + 1][0] if i + 1 < len(prog) else 15.6) - t0
    bass, up = CH[c]
    for k in range(int(d / B + 0.01)):
        nf(t0 + k * B, 6 if k % 3 == 0 else 1, bass + 12 if k % 3 == 0 else up[1] + (12 if k % 3 == 2 else 0), 50 if k % 3 == 0 else 38, B * 0.9)
    chord(t0, c, d, ch=2, v=26)
mel = [(0.3, 76), (0.8, 72), (1.3, 69), (1.8, 77), (2.8, 76), (3.3, 72), (3.8, 76), (4.3, 79), (4.8, 74), (6.3, 76), (6.8, 72), (7.3, 69), (7.8, 77),
       (8.8, 76), (9.3, 74), (10.3, 72), (10.8, 71), (12.3, 69), (13.8, 69)]
for (tq, n_) in mel: nf(tq, 0, n_ + 12, 58, 0.45)
for (tn, who, nm, s) in NEEDS:
    for j, n_ in enumerate([84, 88, 91]): nf(tn + 0.55 + j * 0.06, 4, n_, 52, 0.6)
nf(14.6, 5, 45, 40, 1.5)
chord(16.1, 'Am', 1.9, ch=2, v=34); chord(18.0, 'F', 1.5, ch=2, v=46); chord(19.5, 'G', 1.2, ch=2, v=52)
for j, n_ in enumerate([84, 88, 91, 96, 100]): nf(18.4 + j * 0.2, 4, n_, 50, 0.7)
chord(20.7, 'C', 2.8, ch=2, v=58, bass_ch=5, bv=60); chord(20.7, 'C', 2.8, ch=3, v=36, octave=1)
for (tq, n_) in [(20.7, 76), (21.2, 79), (21.7, 84), (22.7, 83)]: nf(tq, 1, n_, 60, 0.8)
# Paris: accordion waltz in C
pp = [(23.75, 'C'), (25.25, 'G'), (26.75, 'F'), (28.25, 'C')]
for i, (t0, c) in enumerate(pp):
    d = (pp[i + 1][0] if i + 1 < len(pp) else 30.2) - t0
    bass, up = CH[c]
    for k in range(int(d / B + 0.01)):
        if k % 3 == 0: nf(t0 + k * B, 5, bass, 62, B * 0.9)
        else:
            for n_ in up: nf(t0 + k * B, 7, n_, 44, B * 0.6)
    chord(t0, c, d, ch=2, v=40)
for (tq, n_, b) in [(23.75, 76, 1), (24.25, 77, 1), (24.75, 79, 1), (25.25, 83, 2), (26.25, 79, 1), (26.75, 81, 1), (27.25, 77, 1), (27.75, 74, 1), (28.25, 76, 3), (29.75, 72, 1)]:
    nf(tq, 8, n_, 70, b * B * 0.95)
def setup(fs, sfid):
    for ch, prog_ in [(0, 10), (1, 0), (2, 49), (3, 52), (4, 8), (5, 32), (6, 46), (7, 21), (8, 21)]: fs.program_select(ch, sfid, 0, prog_)
    for ch in range(9): fs.cc(ch, 91, 90)
    for ch, v in [(0, 74), (1, 96), (2, 84), (3, 58), (4, 78), (5, 84), (6, 86), (7, 70), (8, 96)]: fs.cc(ch, 7, v)
finish(render(EV, setup), 0.62)
