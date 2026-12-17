import os; os.environ.setdefault('FT', '30')
from akit import *
tt = np.arange(N) / SR
put(door_close(0.35), 0.75, 1.0, 0.8)
sim = norm(bp(rng.standard_normal(int(2.4 * SR)), 1500, 6000)) * (0.6 + 0.4 * np.abs(np.sin(np.arange(int(2.4 * SR)) / SR * 13))) * 0.02
put(sim, 0.0, 1.0, -0.6)
for k in range(5): put(clink(0.12), 0.3 + k * 0.45, 1.0, -0.6)
put(scratch(0.8) * 2.5, 2.85, 1.0, 0.1)
for k in range(3): put(footstep('wood', 0.15), 4.65 + k * 0.2, 1.0, 0.3)
put(thud(0.25), 5.9, 1.0, 0.6); put(rustle(0.3, 0.8), 5.95, 1.0, 0.6)
put(scratch(1.6) * 2.0, 7.3, 1.0, 0.2)
for k in range(4): put(footstep('wood', 0.18), 9.25 + k * 0.18, 1.0, 0.7 - k * 0.1)
put(door_close(0.3), 9.15, 1.0, 0.8); put(rustle(0.4, 1.0), 10.1, 1.0, 0.3)
def clap(w=1.0):
    n = int(0.08 * SR); return bp(rng.standard_normal(n), 800, 5000) * env(n, 0.0005, 0.012) * w * 0.5
for k in range(18): put(clap(0.6), 12.2 + k * 0.2 + rng.uniform(0, 0.02), 1.0, -0.1)
for k in range(5): put(footstep('wood', 0.17), 12.7 + k * 0.28, 1.0, 0.5 + k * 0.08)
put(door_close(0.3), 14.05, 1.0, 0.8); put(door_creak(0.6, 0.6), 14.5, 1.0, 0.8)
put(creak(0.6), 15.0, 1.0, 0.6); put(rustle(0.4, 1.0), 15.3, 1.0, 0.6)
for k in range(3): put(footstep('wood', 0.17), 16.7 + k * 0.25, 1.0, 0.3)
put(rustle(0.4, 1.0), 18.6, 1.0, 0.0)
rl = int(4.0 * SR); rr = lp(rng.standard_normal(rl), 420) * (0.6 + 0.4 * np.sin(np.arange(rl) / SR * 2 * np.pi * 1.3)) * np.sin(np.pi * np.arange(rl) / rl) ** 0.5
put(norm(rr) * 0.07, 19.4, 1.0, 0.0)
put(rustle(0.6, 1.3), 23.0, 1.0, 0.0)
# ---------- music: D major lullaby, celesta + piano, waltz lift when she skates ----------
B = 0.62
prog = [(0.2, 'Bm' if False else 'Em'), (2.7, 'C'), (5.2, 'G'), (7.6, 'D'), (10.1, 'Em'), (12.2, 'C'), (14.0, 'D')]
for i, (t0, c) in enumerate(prog):
    d = (prog[i + 1][0] if i + 1 < len(prog) else 15.0) - t0
    bass, up = CH[c]; k = 0
    while k * B < d - 0.05:
        nf(t0 + k * B, 1, [bass + 12, up[0], up[1], up[2]][k % 4], 44, B * 1.6); k += 1
    chord(t0, c, d, ch=2, v=26)
for (tq, n_) in [(0.2, 79), (0.82, 78), (1.44, 76), (2.7, 76), (3.32, 74), (3.94, 72), (5.2, 74), (5.82, 71), (7.6, 78), (8.22, 76), (8.84, 74), (10.1, 71), (12.2, 72), (12.82, 76), (13.44, 79)]:
    nf(tq, 4, n_ + 12, 50, 0.6)
for (tq, n_) in [(15.4, 71), (16.4, 74), (17.4, 79)]: nf(tq, 1, n_, 52, 1.2)
chord(15.4, 'Em', 2.0, ch=2, v=30); chord(17.4, 'C', 1.4, ch=2, v=40); chord(18.6, 'D', 0.8, ch=2, v=48)
wz = [(19.4, 'G'), (20.6, 'Em'), (21.8, 'C'), (23.0, 'D'), (24.2, 'G'), (25.4, 'Em'), (26.6, 'C'), (27.8, 'D'), (28.6, 'G')]
for i, (t0, c) in enumerate(wz):
    d = (wz[i + 1][0] if i + 1 < len(wz) else 30.2) - t0
    bass, up = CH[c]
    for k in range(int(d / 0.4 + 0.01)):
        if k % 3 == 0: nf(t0 + k * 0.4, 5, bass, 60, 0.38)
        else:
            for n_ in up: nf(t0 + k * 0.4, 6, n_ + 12, 40, 0.3)
    chord(t0, c, d, ch=2, v=52); chord(t0, c, d, ch=3, v=30, octave=1)
for (tq, n_, b) in [(19.4, 79, 1), (19.8, 83, 1), (20.2, 86, 1), (20.6, 83, 3), (21.8, 81, 1), (22.2, 79, 1), (22.6, 76, 1), (23.0, 78, 3), (24.2, 79, 3), (25.4, 83, 3), (26.6, 84, 2), (27.4, 83, 1), (27.8, 81, 2), (28.6, 79, 4)]:
    nf(tq, 0, n_, 64, b * 0.4 * 0.95)
def setup(fs, sfid):
    for ch, prog_ in [(0, 10), (1, 0), (2, 49), (3, 52), (4, 8), (5, 32), (6, 46)]: fs.program_select(ch, sfid, 0, prog_)
    for ch in range(7): fs.cc(ch, 91, 95)
    for ch, v in [(0, 80), (1, 96), (2, 84), (3, 56), (4, 84), (5, 80), (6, 74)]: fs.cc(ch, 7, v)
finish(render(EV, setup), 0.62)
