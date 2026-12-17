import os; os.environ.setdefault('FT', '30')
from akit import *
from seen import MSGS, FLY
tt = np.arange(N) / SR
def tap(w=1.0):
    n = int(0.03 * SR); x = hp(rng.standard_normal(n), 1800) * env(n, 0.0005, 0.006); return x * w * 0.2
def whoosh(d=0.6, w=1.0):
    n = int(d * SR); x = bp(rng.standard_normal(n), 600, 4000) * np.sin(np.pi * np.arange(n) / n) ** 2; return norm(x) * w * 0.08
def swoosh_sent():
    n = int(0.35 * SR); t_ = np.arange(n) / SR; f = 600 + 1800 * t_ / t_[-1]
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.08) * 0.08
def seen_tick():
    n = int(0.12 * SR); t_ = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1320 * t_) * np.exp(-t_ / 0.03)) * 0.06
for (t0, s) in MSGS:
    for k in range(6): put(tap(0.8), t0 - 0.75 + k * 0.11 + rng.uniform(0, 0.03), 1.0, 0.1)
    put(swoosh_sent(), t0, 1.0, 0.0); put(whoosh(0.8, 0.8), t0 + 0.05, 1.0, 0.0)
    put(ding() * 0.9, t0 + FLY - 0.02, 1.0, 0.3)
    put(seen_tick(), t0 + FLY + 0.1, 1.0, 0.3)
    put(rustle(0.25, 0.6), t0 + FLY + 0.6, 1.0, 0.4)
for k in range(16): put(tap(0.7), 11.0 + k * 0.08 + rng.uniform(0, 0.03), 1.0, 0.1)
# keyboard typing (daughter, busy)
for k in range(int(13 / 0.13)):
    tk = 0.5 + k * 0.13 + rng.uniform(0, 0.05)
    if tk < 13.3: put(tap(0.35), tk, 1.0, 0.25)
# silence days: clock
for k in range(14, 19): put(clock(k % 2 == 0) * 0.07, k + 0.5, 1.0, 0.4)
# phone ring
def ring():
    n = int(0.9 * SR); t_ = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 880 * t_) + np.sin(2 * np.pi * 1100 * t_)) * (np.sin(2 * np.pi * 18 * t_) > 0) * (t_ < 0.6)
    return lp(x, 3000) * 0.05
put(ring(), 18.95, 1.0, -0.1); put(ring(), 19.9, 1.0, -0.1)
for k in range(4): put(footstep('wood', 0.18), 19.35 + k * 0.17, 1.0, 0.2)
put(click(0.4), 20.05, 1.0, 0.0)
put(door_creak(0.8, 0.8), 21.75, 1.0, -0.7)
for k in range(4): put(footstep('wood', 0.22), 21.95 + k * 0.2, 1.0, -0.6 + k * 0.15)
put(clink(0.25), 22.8, 1.0, 0.0); put(rustle(0.7, 1.4), 22.9, 1.0, 0.0)
# ---------- music: piano, E minor -> G major ----------
B = 0.75
seq = [(0.3, 'Em'), (3.3, 'C'), (6.3, 'G'), (9.3, 'D'), (12.3, 'Em')]
for i, (t0, c) in enumerate(seq):
    d = (seq[i + 1][0] if i + 1 < len(seq) else 13.3) - t0
    bass, up = CH[c]
    k = 0
    while k * B < d - 0.05:
        nf(t0 + k * B, 1, [bass + 12, up[1], up[2], up[1]][k % 4], 48, B * 1.5); k += 1
    chord(t0, c, d, ch=2, v=28)
for (tq, n_) in [(0.3, 71), (1.05, 74), (1.8, 76), (3.3, 72), (4.05, 71), (6.3, 67), (7.05, 71), (7.8, 74), (9.3, 74), (10.05, 72), (10.8, 71), (12.3, 71)]:
    nf(tq, 0, n_ + 12, 54, 0.7)
nf(14.0, 5, 40, 36, 3.0); chord(16.9, 'C', 1.7, ch=2, v=34)
for (tq, n_) in [(16.9, 76), (17.5, 74), (18.1, 72)]: nf(tq, 1, n_, 54, 0.6)
chord(20.3, 'D', 1.5, ch=2, v=44); nf(20.3, 1, 74, 56, 1.4)
fin = [(21.8, 'G'), (23.3, 'Em'), (24.8, 'C'), (26.3, 'D'), (27.8, 'G')]
for i, (t0, c) in enumerate(fin):
    d = (fin[i + 1][0] if i + 1 < len(fin) else 30.2) - t0
    chord(t0, c, d, ch=2, v=58, bass_ch=5, bv=64); chord(t0, c, d, ch=3, v=30, octave=1)
    bass, up = CH[c]; k = 0
    while k * B / 2 < d - 0.05:
        nf(t0 + k * B / 2, 1, [bass + 12, up[0], up[1], up[2], up[1], up[0]][k % 6], 50, B); k += 1
for (tq, n_, b) in [(21.8, 71, 1), (22.55, 74, 1), (23.3, 76, 2), (24.8, 79, 2), (26.3, 78, 1.5), (27.8, 79, 3)]:
    nf(tq, 0, n_ + 12, 62, b * B * 0.95); nf(tq, 1, n_, 60, b * B)
def setup(fs, sfid):
    for ch, prog in [(0, 10), (1, 0), (2, 49), (3, 52), (4, 8), (5, 42)]: fs.program_select(ch, sfid, 0, prog)
    for ch in range(6): fs.cc(ch, 91, 100)
    for ch, v in [(0, 72), (1, 100), (2, 86), (3, 58), (4, 80), (5, 80)]: fs.cc(ch, 7, v)
finish(render(EV, setup), 0.62)
