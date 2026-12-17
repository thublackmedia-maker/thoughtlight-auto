import os; os.environ.setdefault('FT', '30')
from akit import *
from tank import STOPS, speed
tt = np.arange(N) / SR
# ---------- engine bed ----------
sp = np.array([speed(x) for x in np.arange(0, TOTAL + 1, 1 / 100)])
spd = np.interp(tt, np.arange(len(sp)) / 100, sp)
on = np.ones(N); on[(tt > 17.2) & (tt < 23.65)] = 0
on = lp(on, 8)
f0 = 34 + 26 * spd / 820 + 6 * on
ph = 2 * np.pi * np.cumsum(f0) / SR
eng = np.sign(np.sin(ph)) * 0.5 + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph + 0.3)
eng = lp(eng, 260) + 0.25 * lp(rng.standard_normal(N), 400) * (0.3 + spd / 820)
road = bp(rng.standard_normal(N), 200, 1800) * (spd / 820) * 0.35
sput = np.ones(N); m = (tt > 16.2) & (tt < 17.2); sput[m] = (np.sin(2 * np.pi * 5 * tt[m]) > -0.2).astype(float)
eng = norm(eng) * on * sput * 0.13 + norm(road) * 0.05
sfx[:, 0] += eng; sfx[:, 1] += eng
def door(w=0.5):
    return door_close(w)
def glug(w=1.0):
    x = np.concatenate([drip(1.0) * 0.6, np.zeros(int(0.03 * SR))]); y = drip(1.0)
    n = int(0.5 * SR); o = np.zeros(n); o[:len(x)] += x
    j = int(0.14 * SR); o[j:j + len(y)] += y[:n - j] * 0.8
    return lp(o, 1200) * w * 2.2
for (a, b, name) in STOPS:
    put(click(0.5), a - 0.6, 1.0, 0.3); put(click(0.5), a - 0.3, 1.0, 0.3)
    if name == '3 AM':
        for k in range(4): put(footstep('concrete', 0.2), a + 0.3 + k * 0.25, 1.0, -0.4)
        put(door(0.45), a + 1.25, 1.0, -0.2)
    else:
        put(door(0.4), a + 0.05, 1.0, -0.2)
        for k in range(3): put(footstep('concrete', 0.16), a + 0.2 + k * 0.22, 1.0, -0.5)
    put(glug(0.5), b - 0.25, 1.0, 0.0)
# son's car overtakes
pas = norm(bp(rng.standard_normal(int(2.2 * SR)), 120, 1500)) * np.sin(np.pi * np.linspace(0, 1, int(2.2 * SR))) ** 3 * 0.25
put_sweep(pas, 11.8, 1.0, -0.9, 0.9)
put(ding() * 1.3, 15.6, 1.0, 0.2)
put(thud(0.5), 17.15, 1.0, 0.0)
for k in range(int((23.6 - 17.25) * 2.2)):
    put(click(0.35) if k % 2 == 0 else tick(0.8), 17.25 + k / 2.2, 1.0, 0.0)
night = norm(lp(rng.standard_normal(N), 500)) * 0.03 * ((tt > 17.2) & (tt < 23.7))
sfx[:, 0] += night; sfx[:, 1] += np.roll(night, 500)
appr = norm(bp(rng.standard_normal(int(1.2 * SR)), 100, 1200)) * np.linspace(0, 1, int(1.2 * SR)) ** 2 * 0.22
put_sweep(appr, 19.2, 1.0, -0.9, -0.4)
put(rustle(0.3, 1.2), 20.2, 1.0, -0.5); put(door(0.4), 20.25, 1.0, -0.6)
for k in range(3): put(footstep('concrete', 0.2), 20.35 + k * 0.22, 1.0, -0.4)
put(clink(0.4), 20.85, 1.0, -0.2)
pn = int(1.15 * SR); pt_ = np.arange(pn) / SR
pour = bp(rng.standard_normal(pn), 300, 2500) * (0.55 + 0.45 * np.sin(2 * np.pi * 6.5 * pt_)) * np.sin(np.pi * pt_ / pt_[-1]) ** 0.5
put(norm(pour) * 0.12, 20.95, 1.0, -0.15)
for k in range(5): put(glug(0.35), 21.0 + k * 0.22, 1.0, -0.1)
put(door(0.4), 21.9, 1.0, 0.1)
put(rustle(0.6, 1.3), 22.6, 1.0, 0.0)
put(door(0.35), 23.35, 1.0, 0.0); put(door(0.35), 23.5, 1.0, -0.1)
cr = int(0.6 * SR); crk = lp(np.sign(np.sin(2 * np.pi * 14 * np.arange(cr) / SR)) * rng.standard_normal(cr), 900) * 0.12
put(crk, 23.55, 1.0, 0.0)
# ---------- music (G major, road theme) ----------
BEAT = 0.6
G3, B3, D4, E4, Fs4, G4, A4, B4, C5, D5, E5 = 55, 59, 62, 64, 66, 67, 69, 71, 72, 74, 76
plan = [(0.4, 'G'), (2.8, 'D'), (5.2, 'Em'), (7.6, 'C'), (10.0, 'G'), (12.4, 'D'), (14.8, 'Em'), (16.0, 'C')]
for i, (t0, c) in enumerate(plan):
    dur = (plan[i + 1][0] if i + 1 < len(plan) else 17.2) - t0
    k = 0
    while k * BEAT / 2 < dur - 0.05:
        bass, up = CH[c]; tones = [bass + 12] + up + [up[0] + 12]
        nf(t0 + k * BEAT / 2, 6, tones[[0, 2, 1, 3, 2, 4, 3, 2][k % 8]], 58 if c != 'Em' else 48, BEAT * 1.6)
        k += 1
    chord(t0, c, dur, ch=2, v=30)
MEL = [(0.4, B4, 2), (1.6, D5, 2), (2.8, C5, 2), (4.0, A4, 2), (5.2, G4, 3), (7.6, E4, 2), (8.8, G4, 2), (10.0, B4, 2), (11.2, D5, 2), (12.4, E5, 2), (13.6, D5, 2), (14.8, B4, 4)]
for (tq, n_, b) in MEL: nf(tq, 1, n_, 60, b * BEAT * 0.95)
# stall: silence; headlights: strings rise
chord(19.3, 'C', 1.6, ch=2, v=40); chord(20.9, 'D', 1.4, ch=2, v=50)
for (tq, n_) in [(20.95, B4), (21.55, C5), (22.15, D5)]: nf(tq, 1, n_, 62, 0.55)
chord(22.4, 'G', 1.3, ch=2, v=60, bass_ch=5, bv=70); nf(22.4, 1, G4, 60, 1.0); nf(22.4, 1, D5, 56, 1.0)
for j, n_ in enumerate([79, 83, 86, 91]): nf(21.1 + j * 0.1, 4, n_, 50, 0.6)
# dawn drive: full theme, resolves on thesis
fin = [(23.7, 'G'), (25.3, 'Em'), (26.9, 'C'), (28.1, 'D'), (28.9, 'G')]
for i, (t0, c) in enumerate(fin):
    dur = (fin[i + 1][0] if i + 1 < len(fin) else 30.2) - t0
    chord(t0, c, dur, ch=2, v=58, bass_ch=5, bv=66); chord(t0, c, dur, ch=3, v=34, octave=1)
    k = 0
    while k * BEAT / 2 < dur - 0.05:
        bass, up = CH[c]; tones = [bass + 12] + up + [up[0] + 12]
        nf(t0 + k * BEAT / 2, 6, tones[[0, 2, 1, 3, 2, 4, 3, 2][k % 8]], 62, BEAT * 1.6); k += 1
for (tq, n_, b) in [(23.7, B4, 2), (24.9, D5, 1), (25.5, 79, 3), (27.3, E5, 2), (28.1, D5, 1.5), (28.9, G4 + 12, 4)]:
    nf(tq, 1, n_, 66, b * BEAT * 0.95); nf(tq, 0, n_ + 12, 50, b * BEAT * 0.9)
def setup(fs, sfid):
    for ch, prog in [(0, 10), (1, 0), (2, 49), (3, 52), (4, 8), (5, 42), (6, 24)]: fs.program_select(ch, sfid, 0, prog)
    for ch in range(7): fs.cc(ch, 91, 90)
    for ch, v in [(0, 70), (1, 100), (2, 86), (3, 60), (4, 80), (5, 84), (6, 92)]: fs.cc(ch, 7, v)
finish(render(EV, setup), 0.6)
