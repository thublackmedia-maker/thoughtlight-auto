import numpy as np, math, wave
from scipy.signal import butter, sosfilt
import fluidsynth
import sys; sys.path.insert(0,"/home/claude/proj7"); from candle import TOTAL as FT, RELIGHT, OUT, GUSTS, GROW, LEAVE, RET, mom_x, KX0
from rig import FPS

SR = 44100
T0 = {}; acc = 0.0
acc = FT
TOTAL = acc
N = int(TOTAL * SR) + SR
rng = np.random.default_rng(7)

def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)
def lp(x, f, order=2): return sosfilt(butter(order, f, btype='low', fs=SR, output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f, btype='high', fs=SR, output='sos'), x)

sfx = np.zeros((N, 2))
def put(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    sig = sig[:N - i]
    l = math.cos((pan + 1) * math.pi / 4); r = math.sin((pan + 1) * math.pi / 4)
    sfx[i:i + len(sig), 0] += sig * gain * l * 1.414
    sfx[i:i + len(sig), 1] += sig * gain * r * 1.414

def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d)

def footstep(kind='concrete', w=1.0):
    n = int(0.14 * SR); x = rng.standard_normal(n)
    if kind == 'concrete': x = bp(x, 150, 2500) * env(n, 0.002, 0.025) + 0.6 * lp(rng.standard_normal(n), 300) * env(n, 0.001, 0.02)
    elif kind == 'wood':
        t = np.arange(n) / SR
        x = bp(x, 200, 3000) * env(n, 0.001, 0.02) + 0.5 * np.sin(2 * np.pi * 140 * t) * env(n, 0.001, 0.04)
    elif kind == 'grass': x = bp(x, 800, 6000) * env(n, 0.005, 0.04)
    return x * w

def clank(w=1.0, base=1.0):
    n = int(1.2 * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for f, d, a in [(480, 0.5, 1), (1290, 0.35, 0.6), (2130, 0.25, 0.45), (3370, 0.15, 0.3), (5100, 0.08, 0.2)]:
        x += a * np.sin(2 * np.pi * f * base * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.8 * bp(rng.standard_normal(n), 1000, 8000) * env(n, 0.0005, 0.01)
    return x * w * 0.5

def thud(w=1.0):
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 6) + 45
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.12)
    x += 0.5 * lp(rng.standard_normal(n), 400) * env(n, 0.001, 0.05)
    return x * w

def coin(w=1.0):
    n = int(0.5 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f, d in [(2950, 0.18), (4710, 0.12), (6330, 0.08)]:
        x += np.sin(2 * np.pi * f * t) * np.exp(-t / d)
    x2 = np.zeros(n); k = int(0.07 * SR); x2[k:] = x[:n - k] * 0.4
    return (x + x2) * env(n, 0.0005, 1.0) * w * 0.3

def chirp(w=1.0):
    out = np.zeros(int(0.5 * SR))
    for k in range(rng.integers(2, 4)):
        n = int(0.07 * SR); t = np.arange(n) / SR
        f0 = rng.uniform(3000, 4200)
        f = f0 + 1500 * np.sin(np.pi * t / t[-1])
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) ** 2
        i = int(k * 0.11 * SR); out[i:i + n] += s
    return out * w

def clap():
    n = int(0.05 * SR)
    return bp(rng.standard_normal(n), rng.uniform(900, 1400), rng.uniform(3500, 6000)) * env(n, 0.0005, rng.uniform(0.006, 0.014))


def click(w=1.0):
    n = int(0.08 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 2300 * t) * np.exp(-t / 0.008) + 0.6 * np.sin(2 * np.pi * 3700 * t) * np.exp(-t / 0.005)
    x += 0.5 * hp(rng.standard_normal(n), 2000) * env(n, 0.0003, 0.003)
    return x * w * 0.6
def rustle(d=0.5, w=1.0):
    n = int(d * SR); x = bp(rng.standard_normal(n), 1500, 7000)
    e = np.sin(np.pi * np.arange(n) / n) ** 2 * (0.6 + 0.4 * np.abs(np.sin(np.arange(n) / SR * 25)))
    return x * e * w * 0.12
def tick(w=1.0):
    n = int(0.03 * SR); return hp(rng.standard_normal(n), 3000) * env(n, 0.0005, 0.004) * w * 0.25
def crunch(w=1.0):
    n = int(0.22 * SR); x = bp(rng.standard_normal(n), 400, 4000)
    gr = (rng.random(n) < 0.02).astype(float); gr = lp(gr, 3000) * 8
    return x * env(n, 0.01, 0.06) * (0.4 + gr) * w * 0.35
def drip(w=1.0):
    n = int(0.25 * SR); t = np.arange(n) / SR
    f = 900 + 1400 * np.exp(-t * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.04) * w * 0.35


def fabric_hit(w=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 160 * np.exp(-t * 18) + 70
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.07)
    x += 0.7 * bp(rng.standard_normal(n), 300, 2500) * env(n, 0.0005, 0.03)
    x += 0.25 * hp(rng.standard_normal(n), 4000) * env(n, 0.0002, 0.008)
    return x * w
def crack(w=1.0):
    n = int(0.3 * SR); x = hp(rng.standard_normal(n), 1500) * env(n, 0.0003, 0.02)
    x += 0.6 * bp(rng.standard_normal(n), 400, 1600) * env(n, 0.001, 0.06)
    return x * w
def roll(w=1.0):
    n = int(0.7 * SR); x = lp(rng.standard_normal(n), 300) * np.sin(np.pi * np.arange(n) / n) * (0.6 + 0.4 * np.sin(np.arange(n) / SR * 40))
    return x * w * 0.5
def scratch(d):
    n = int(d * SR); x = bp(rng.standard_normal(n), 2500, 8000)
    strokes = 0.5 + 0.5 * np.sign(np.sin(np.arange(n) / SR * 2 * np.pi * 1.4))
    return x * strokes * (0.6 + 0.4 * np.abs(np.sin(np.arange(n) / SR * 9))) * 0.035
def creak(w=1.0):
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 320 + 120 * np.sin(np.pi * t / t[-1])
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3
    return bp(s, 300, 2500) * np.sin(np.pi * t / t[-1]) ** 2 * w * 0.12




def whistle(f0, f1, d, w=1.0, vib=0.0):
    n = int(d * SR); t = np.arange(n) / SR
    f = np.linspace(f0, f1, n) + vib * np.sin(2 * np.pi * 30 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return x * np.sin(np.pi * t / t[-1]) ** 1.5 * w
def cardinal_song(w=1.0):
    out = np.zeros(int(1.6 * SR))
    for k in range(4):
        s = whistle(3900, 2100, 0.2, 1.0); i = int(k * 0.3 * SR); out[i:i + len(s)] += s
    return out * w * 0.18
def bluejay(w=1.0):
    out = np.zeros(int(1.0 * SR))
    for k in range(2):
        n = int(0.22 * SR); t = np.arange(n) / SR
        f = 2600 - 900 * t / t[-1]
        x = sum(np.sin(2 * np.pi * np.cumsum(f * h) / SR) / h for h in (1, 2, 3, 4)) * np.sin(np.pi * t / t[-1])
        x += 0.4 * bp(rng.standard_normal(n), 1500, 5000) * np.sin(np.pi * t / t[-1])
        i = int(k * 0.32 * SR); out[i:i + n] += x
    return out * w * 0.12
def robin(w=1.0):
    out = np.zeros(int(1.8 * SR))
    for k, (a, b_) in enumerate([(2600, 3300), (3300, 2800), (2900, 3500), (3400, 2700), (2800, 3200)]):
        s = whistle(a, b_, 0.16, 1.0, vib=120); i = int(k * 0.22 * SR); out[i:i + len(s)] += s
    return out * w * 0.15
def flutter(w=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 400, 2500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.sin(np.pi * t / t[-1])
    return x * w * 0.12
def key(w=1.0):
    n = int(0.03 * SR); return bp(rng.standard_normal(n), 1500, 6000) * env(n, 0.0003, 0.006) * w * 0.25
def tap(w=1.0):
    n = int(0.025 * SR); return lp(rng.standard_normal(n), 1500) * env(n, 0.0003, 0.005) * w * 0.3
def water(d, w=1.0):
    n = int(d * SR); x = bp(rng.standard_normal(n), 800, 6000) * (0.8 + 0.2 * np.sin(np.arange(n) / SR * 13))
    e = np.ones(n); a = int(0.2 * SR); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a)
    return x * e * w * 0.035
def clink(w=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, d in [(2100, 0.12), (3400, 0.08), (5200, 0.05)])
    return x * w * 0.06
def page(w=1.0):
    n = int(0.3 * SR); x = bp(rng.standard_normal(n), 1500, 8000) * np.sin(np.pi * np.arange(n) / n) ** 2
    return x * w * 0.12
def scrape(w=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 160 + 80 * t / t[-1]
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3
    return bp(s, 200, 2500) * np.sin(np.pi * t / t[-1]) * w * 0.25
def seedpour(d, w=1.0):
    n = int(d * SR); x = np.zeros(n)
    for _ in range(int(d * 250)):
        i = rng.integers(0, n - 300); x[i:i + 200] += hp(rng.standard_normal(200), 2500) * env(200, 0.0002, 0.0015) * rng.uniform(0.2, 1)
    return x * w * 0.3

def bigclap(w=1.0, room=0.0):
    n = int(0.06 * SR); x = bp(rng.standard_normal(n), 800, 5000) * env(n, 0.0003, 0.008) + 0.5 * lp(rng.standard_normal(n), 600) * env(n, 0.0005, 0.01)
    x = x / (np.max(np.abs(x)) + 1e-9)
    if room > 0:
        dry = x.copy()
        m = int(1.2 * SR); ir = rng.standard_normal(m) * np.exp(-np.arange(m) / SR / 0.35) * room
        wet = np.convolve(dry, ir)[:m]; x = wet / np.max(np.abs(wet)) * 0.2 + np.pad(dry, (0, m - n)) * 0.4
        return x * w
    return x / (np.max(np.abs(x)) + 1e-9) * w * 0.35
def applause(d, dens0=10, dens1=90, w=1.0):
    an = int(d * SR); ap = np.zeros(an); ta = 0.0
    while ta < d:
        dens = dens0 + (dens1 - dens0) * min(1, ta / 1.2); fo = 1 - min(1, max(0, (ta - (d - 1.5)) / 1.5))
        i = int(ta * SR); c_ = clap() * rng.uniform(0.3, 1.0) * fo; ap[i:i + len(c_)] += c_[:an - i]; ta += rng.exponential(1 / dens)
    return ap / (np.max(np.abs(ap)) + 1e-9) * w
def crowdroar(d, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 300, 1800) * (0.7 + 0.3 * np.sin(t_ * 3.1) ** 2)
    e = np.minimum(t_ / 0.4, 1) * np.minimum((d - t_) / 1.0, 1)
    return x * e * w
def murmur(d, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR; x = np.zeros(n)
    for v in range(6):
        f0 = rng.uniform(250, 600); x += bp(rng.standard_normal(n), f0, f0 * 2) * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(2, 4) * t_ + rng.uniform(0, 6)))
    return x / np.max(np.abs(x)) * w
def laughs(d, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 2500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 5.5 * t_))) * np.exp(-t_ / (d * 0.6))
    return x * w

import os
from rig import clamp
tt = np.arange(N) / SR

def put_sweep(sig, t, gain, p0, p1):
    i = int(t * SR)
    if i >= N: return
    sig = sig[:N - i]; m = len(sig)
    p = np.linspace(p0, p1, m)
    l = np.cos((p + 1) * np.pi / 4); r = np.sin((p + 1) * np.pi / 4)
    sfx[i:i + m, 0] += sig * gain * l * 1.414; sfx[i:i + m, 1] += sig * gain * r * 1.414

def norm(x): return x / (np.max(np.abs(x)) + 1e-9)

# ---------------- foley ----------------
def match_strike():
    m = int(0.45 * SR); t_ = np.arange(m) / SR
    sc = bp(rng.standard_normal(m), 1800, 7500) * (t_ < 0.09) * (0.45 + 0.55 * np.abs(np.sin(2 * np.pi * 55 * t_)))
    fl = bp(rng.standard_normal(m), 300, 5000) * np.exp(-np.maximum(t_ - 0.085, 0) / 0.06) * (t_ > 0.085)
    bd = lp(rng.standard_normal(m), 600) * np.exp(-np.maximum(t_ - 0.1, 0) / 0.2) * (t_ > 0.09)
    return norm(0.8 * sc + 0.8 * fl + 0.9 * bd) * 0.42
def catch_flame(w=1.0, d=0.5, tau=0.16):
    m = int(d * SR); t_ = np.arange(m) / SR
    e = np.minimum(t_ / 0.05, 1) * np.exp(-t_ / tau)
    x = lp(rng.standard_normal(m), 900) * e + 0.25 * bp(rng.standard_normal(m), 1500, 5000) * np.exp(-t_ / 0.03)
    return norm(x) * w * 0.3
def whoomph(w=1.0):
    m = int(1.4 * SR); t_ = np.arange(m) / SR
    e = np.minimum(t_ / 0.08, 1) * np.exp(-t_ / 0.45)
    x = lp(rng.standard_normal(m), 500) * e + 0.8 * np.sin(2 * np.pi * (55 + 25 * np.exp(-t_ / 0.3)) * t_) * e
    return norm(x) * w * 0.5
def blow_out():
    m = int(0.7 * SR); t_ = np.arange(m) / SR
    x = lp(rng.standard_normal(m), 700) * np.minimum(t_ / 0.01, 1) * np.exp(-t_ / 0.07)
    x += 0.12 * bp(rng.standard_normal(m), 3000, 9000) * np.exp(-t_ / 0.3)
    return norm(x) * 0.33
def wind_gust(d=1.6, low=1.0):
    m = int(d * SR); t_ = np.arange(m) / SR
    base = rng.standard_normal(m); k = np.sin(np.pi * t_ / d)
    x = bp(base, 120 * low, 450 * low) * (1 - k) + bp(base, 300 * low, 1000 * low) * k + 0.3 * bp(base, 900, 2400) * k ** 2
    x = norm(x)
    f = 480 * low + 240 * low * k
    x += 0.06 * np.sin(2 * np.pi * np.cumsum(f) / SR) * k
    return x * np.sin(np.pi * t_ / d) ** 1.5 * 0.42
def rattle(w=1.0):
    m = int(0.25 * SR); x = np.zeros(m)
    for k in range(4):
        i = int(rng.uniform(0, 0.18) * SR); c = tick(1.0) * 1.5; x[i:i + len(c)] += c[:m - i]
    return x * w
def clock(hi=True):
    m = int(0.06 * SR); t_ = np.arange(m) / SR; f = 2700 if hi else 2050
    x = np.sin(2 * np.pi * f * t_) * np.exp(-t_ / 0.006) + 0.4 * np.sin(2 * np.pi * f * 1.52 * t_) * np.exp(-t_ / 0.004)
    x += 0.5 * hp(rng.standard_normal(m), 2500) * np.exp(-t_ / 0.002)
    return norm(x)
def door_creak(d=0.9, w=1.0):
    m = int(d * SR); t_ = np.arange(m) / SR
    f = 170 + 90 * t_ / d + 25 * np.sin(2 * np.pi * 7 * t_)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * (0.6 + 0.4 * (np.sin(2 * np.pi * 31 * t_) > 0))
    x = bp(x, 250, 2600) * np.sin(np.pi * t_ / d) ** 1.2
    return norm(x) * w * 0.2
def door_close(w=1.0):
    m = int(0.5 * SR); t_ = np.arange(m) / SR
    x = lp(rng.standard_normal(m), 260) * np.exp(-t_ / 0.06) + 0.7 * np.sin(2 * np.pi * 85 * t_) * np.exp(-t_ / 0.08)
    lat = np.zeros(m); c = click(1.0) if 'click' in globals() else tick(1.0); j = int(0.03 * SR); lat[j:j + len(c)] += c[:m - j] * 2
    return norm(x) * w * 0.45 + lat * w * 0.4
def ding():
    m = int(0.5 * SR); t_ = np.arange(m) / SR; x = np.zeros(m)
    for (dt, f) in ((0.0, 1568), (0.11, 2093)):
        j = int(dt * SR); tt_ = t_[:m - j]
        x[j:] += np.sin(2 * np.pi * f * tt_) * np.minimum(tt_ / 0.004, 1) * np.exp(-tt_ / 0.12)
    return norm(x) * 0.12

# match + candle
put(match_strike(), 0.1, 1.0, 0.25)
put(catch_flame(1.2, 0.6, 0.2), 0.42, 1.0, 0.15)
put(lp(rng.standard_normal(int(0.18 * SR)), 900) * env(int(0.18 * SR), 0.02, 0.05) * 0.08, 0.56, 1.0, 0.3)
# relights / transfers
for (tr, who) in RELIGHT:
    pan = (KX0[who] - 540) / 520
    put(catch_flame(0.9), tr - 0.02, 1.0, pan)
for (to, who) in OUT:
    put(blow_out(), to - 0.02, 1.0, (KX0[who] - 540) / 520)
for (t0, dirn, lab, who) in GUSTS:
    d = 2.0 if who == 'mom' else 1.6
    put_sweep(wind_gust(d, 0.8 if who == 'mom' else 1.0), t0 - 0.05, 1.0, -0.8 * dirn, 0.8 * dirn)
    put(rattle(0.7), t0 + 0.5, 1.0, 0.6); put(rattle(0.5), t0 + 0.85, 1.0, 0.55)
# footsteps: mom
last = -1.0
for tq in np.arange(0.0, 14.2, 0.01):
    if abs(mom_x(tq + 0.04) - mom_x(tq - 0.04)) > 0.6 and tq - last > 0.3:
        put(footstep('wood', 0.22), tq, 1.0, (mom_x(tq) - 540) / 600); last = tq
# kids leave
put(ding(), 14.3, 1.0, -0.2)
for k in range(4): put(footstep('wood', 0.18 * (1 - k * 0.15)), 14.55 + k * 0.28, 1.0, -0.4 - k * 0.1)
for k in range(7): put(footstep('wood', 0.17 * (1 - k * 0.08)), 14.75 + k * 0.28, 1.0, 0.2 - k * 0.12)
put(door_creak(0.8, 0.8), 14.9, 1.0, -0.75)
wnd = lp(rng.standard_normal(int(2.4 * SR)), 300); wnd = norm(wnd) * np.sin(np.pi * np.arange(len(wnd)) / len(wnd)) * 0.05
put(wnd, 14.95, 1.0, -0.8)
put(door_close(0.42), 17.02, 1.0, -0.75)
put(creak(0.9), 17.15, 1.0, 0.1)
put(rustle(0.4, 0.8), 17.05, 1.0, 0.1)
# clock: barely there under the music, exposed when she's alone
def clock_gain(t):
    return np.interp(t, [0, 16.8, 17.4, 21.5, 22.0, 38], [0.018, 0.018, 0.075, 0.075, 0.012, 0.012])
for k in range(0, 38):
    tc = 0.5 + k * 1.0
    put(clock(k % 2 == 0), tc, float(clock_gain(tc)), 0.55)
# the return
put(door_creak(1.0, 1.0), 21.55, 1.0, -0.75)
for k in range(7): put(footstep('wood', 0.3), 21.95 + k * 0.155, 1.0, -0.7 + k * 0.1)
put(rustle(0.45, 1.0), 22.9, 1.0, -0.1)
for k in range(4): put(footstep('wood', 0.25), 22.85 + k * 0.3, 1.0, -0.7 + k * 0.12)
put(whoomph(1.0), RET - 0.05, 1.0, 0.0); put(catch_flame(1.1, 0.8, 0.3), RET - 0.02, 1.0, 0.0)
put(creak(0.7), 26.05, 1.0, 0.1); put(rustle(0.4, 0.8), 26.0, 1.0, -0.1)
for k in range(7):
    s_ = footstep('wood', 0.16); s_ = np.interp(np.arange(0, len(s_), 1.25), np.arange(len(s_)), s_)
    put(s_, 26.75 + k * 0.13, 1.0, -0.7 + k * 0.1)
# room tone
rt = norm(lp(rng.standard_normal(N), 180)) * 0.008
sfx[:, 0] += rt; sfx[:, 1] += np.roll(rt, 900)

# ---------------- music ----------------
SF = '/home/claude/sf/GeneralUser-GS/GeneralUser-GS.sf2'
def render(events, setup):
    fs = fluidsynth.Synth(samplerate=float(SR), gain=0.6)
    sfid = fs.sfload(SF); setup(fs, sfid)
    events.sort(key=lambda e_: (e_[0], e_[1]))
    out = []; cur = 0.0
    for (t, kind, ch, n_, v) in events:
        if t > cur:
            k = int((t - cur) * SR)
            if k > 0: out.append(np.array(fs.get_samples(k), dtype=np.float32)); cur += k / SR
        if kind: fs.noteon(ch, n_, v)
        else: fs.noteoff(ch, n_)
    rem = N - int(cur * SR)
    if rem > 0: out.append(np.array(fs.get_samples(rem), dtype=np.float32))
    x = np.concatenate(out).reshape(-1, 2)[:N] / 32768.0
    if len(x) < N: x = np.vstack([x, np.zeros((N - len(x), 2))])
    return x
def cv(v): return int(max(1, min(127, v)))
EV = []
def nf(t, ch, n_, v, d):
    if d <= 0.02: return
    EV.append((t, 1, ch, n_, cv(v))); EV.append((t + d, 0, ch, n_, 0))
# channels: 0 music box, 1 piano, 2 strings pad, 3 choir, 4 celesta, 5 cello, 6 harp
OUTW = [(4.0, 5.0, 'Dm'), (6.5, 7.4, 'Gm'), (9.4, 10.2, 'Dm'), (12.1, 13.0, 'Gm')]
def in_out(t):
    for a, b, c in OUTW:
        if a - 0.05 <= t < b: return (a, b, c)
    return None
CH = {'F': (41, [53, 57, 60]), 'C': (36, [52, 55, 60]), 'Bb': (34, [50, 53, 58]), 'Dm': (38, [50, 53, 57]), 'Gm': (43, [50, 55, 58]),
      'A': (45, [49, 52, 57]), 'Am': (45, [48, 52, 57]), 'C7': (36, [52, 55, 58])}
A4, Bb4, C5, D5, E5, F5, G5, A5, G4 = 69, 70, 72, 74, 76, 77, 79, 81, 67
BEAT = 0.68
def bar_t(b, t0=1.0): return t0 + b * 3 * BEAT
# childhood lullaby (music box) -- interrupted whenever life blows a flame out
LULL = [[(A4, 1), (C5, 1), (F5, 1)], [(E5, 2), (D5, 1)], [(C5, 1), (A4, 1), (Bb4, 1)], [(A4, 2), (G4, 1)],
        [(A4, 1), (C5, 1), (F5, 1)], [(G5, 2), (F5, 1)]]
CHORDS = ['F', 'C', 'F', 'C', 'F', 'Bb']
for b, bar in enumerate(LULL):
    t = bar_t(b)
    for (n_, bb) in bar:
        d = bb * BEAT * 0.95
        w = in_out(t)
        nxt = [a for a, _, _ in OUTW if t < a < t + d]
        if nxt: d = nxt[0] - t - 0.05
        if not w and t > 0.9: nf(t, 0, n_ + 12, 78, d)
        t += bb * BEAT
    # harp arpeggio + soft pad
    bass, up = CH[CHORDS[b]]
    tones = [bass + 12] + up + [up[0] + 12]
    for j in range(6):
        tj = bar_t(b) + j * BEAT / 2
        if not in_out(tj): nf(tj, 6, tones[[0, 1, 2, 3, 4, 3][j]], 50 - 4 * (j % 2), BEAT * 1.4)
    tp = bar_t(b)
    for n_ in up: nf(tp, 2, n_, 34, 3 * BEAT)
for a, b, c in OUTW:      # the hard moments: low minor colour, cello sigh
    bass, up = CH[c]
    for n_ in up: nf(a + 0.05, 2, n_ - 12 + 12, 52, b - a + 0.25)
    nf(a + 0.05, 5, bass, 70, b - a + 0.3)
# lighting shimmers (celesta) when fire passes from her to them
for (tr, who) in RELIGHT:
    for j, n_ in enumerate([77, 81, 84, 89]): nf(tr - 0.42 + j * 0.1, 4, n_, 58 - j * 4, 0.6)
for tg in GROW:
    for n_ in (77, 81, 84, 88): nf(tg, 4, n_, 46, 0.9)
nf(0.45, 4, 77, 50, 1.2); nf(0.45, 4, 84, 44, 1.2)
# goodbye (piano, D minor)
for n_ in CH['Dm'][1]: nf(13.3, 1, n_, 44, 2.6)
nf(13.3, 1, 38, 54, 2.6)
for (tq, n_, v) in [(13.9, 74, 62), (14.5, 77, 60), (15.1, 81, 62), (15.9, 79, 58), (16.5, 77, 54)]: nf(tq, 1, n_, v, 0.9)
for n_ in CH['Bb'][1]: nf(15.9, 1, n_, 40, 1.3)
nf(15.9, 1, 34, 50, 1.3)
for n_ in CH['A'][1]: nf(17.05, 1, n_, 38, 2.5)
nf(17.05, 1, 76, 52, 2.6); nf(17.05, 1, 33, 46, 2.6)
nf(13.3, 2, 62, 30, 4.2); nf(13.3, 2, 65, 30, 4.2)
# alone: almost nothing. a low drone breathes with the LONELY wind, then gives up
nf(18.6, 5, 38, 40, 2.9); nf(19.2, 2, 50, 30, 2.2); nf(19.2, 2, 57, 26, 2.2)
# the door opens: hope
nf(21.6, 1, 77, 54, 1.8)
for n_ in CH['F'][1]: nf(21.7, 2, n_, 40, 1.6)
for n_ in CH['Bb'][1]: nf(22.4, 2, n_, 46, 1.0)
for n_ in CH['C'][1]: nf(23.0, 2, n_, 50, 0.4)
# "Mom... we're here." -> the lullaby returns on piano
for n_ in CH['F'][1]: nf(23.3, 2, n_, 44, 1.65)
nf(23.3, 1, 41, 46, 1.6)
for (tq, n_) in [(23.3, A4), (23.75, C5), (24.2, F5)]: nf(tq, 1, n_, 60, 0.6)
for j, n_ in enumerate([72, 77, 81, 84, 89]): nf(24.12 + j * 0.13, 4, n_, 56, 0.7)
for j, n_ in enumerate([74, 79, 82, 86, 91]): nf(24.3 + j * 0.12, 4, n_, 50, 0.7)
# RELIGHT -> full lullaby, strings + choir; resolves exactly on the thesis
R0 = 25.0
FIN = [[(A4, 1), (C5, 1), (F5, 1)], [(G5, 2), (F5, 1)], [(E5, 1), (D5, 1), (E5, 1)], [(F5, 3)]]
FCH = ['F', 'Bb', 'C', 'F']
for b, bar in enumerate(FIN):
    t = R0 + b * 3 * BEAT
    for (n_, bb) in bar:
        nf(t, 0, n_ + 12, 84, bb * BEAT * 0.95); nf(t, 1, n_, 58, bb * BEAT * 0.9); t += bb * BEAT
    bass, up = CH[FCH[b]]; tb = R0 + b * 3 * BEAT
    for n_ in up: nf(tb, 2, n_, 66, 3 * BEAT + 0.05); nf(tb, 3, n_ + 12, 50, 3 * BEAT + 0.05)
    nf(tb, 5, bass, 74, 3 * BEAT); nf(tb, 1, bass, 56, 3 * BEAT * 0.9)
    tones = [bass + 12] + up + [up[0] + 12]
    for j in range(6): nf(tb + j * BEAT / 2, 6, tones[[0, 1, 2, 3, 4, 3][j]], 58, BEAT * 1.4)
nf(RET - 0.05, 3, 65, 54, 1.0); nf(RET - 0.05, 3, 69, 54, 1.0); nf(RET - 0.05, 3, 72, 54, 1.0)
for k in range(12):
    tq = 25.05 + k * 0.15 + rng.uniform(0, 0.06)
    nf(tq, 4, [89, 93, 96, 101, 98, 93][k % 6], 36, 0.5)
TF = R0 + 12 * BEAT
# coda: F - Bb/F - F, music box twinkles, fade
for (tq, c, dur) in [(TF, 'Bb', 2.1), (TF + 2.04, 'F', 2.9)]:
    bass, up = CH[c]
    for n_ in up: nf(tq, 2, n_, 56, dur); nf(tq, 3, n_ + 12, 40, dur)
    nf(tq, 5, 41 if c == 'F' else 41, 60, dur)
for (tq, n_) in [(TF, A5 + 12), (TF + 0.68, F5 + 12), (TF + 1.36, D5 + 12), (TF + 2.04, C5 + 12), (TF + 2.72, F5 + 12), (TF + 3.4, A5 + 12)]:
    nf(tq, 0, n_, 60, 0.9)
def setup(fs, sfid):
    for ch, prog in [(0, 10), (1, 0), (2, 49), (3, 52), (4, 8), (5, 42), (6, 46)]: fs.program_select(ch, sfid, 0, prog)
    for ch in range(7): fs.cc(ch, 91, 100)
    for ch, v in [(0, 92), (1, 100), (2, 88), (3, 70), (4, 84), (5, 86), (6, 82)]: fs.cc(ch, 7, v)
score = render(EV, setup)
mus = score * np.clip((FT + 0.2 - tt) / 1.6, 0, 1)[:, None]
mus /= (np.max(np.abs(mus)) + 1e-9)
mix = (mus * 0.62 if not os.environ.get('NOMUSIC') else 0) + sfx * 1.0
mix = mix[:int(FT * SR)]
mix /= np.max(np.abs(mix)) * 1.12
pcm = (mix * 32767).astype(np.int16)
with wave.open(os.environ.get('OUT', 'canmix.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', FT)
