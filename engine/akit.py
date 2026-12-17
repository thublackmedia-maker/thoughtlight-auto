import numpy as np, math, wave
from scipy.signal import butter, sosfilt
import fluidsynth
import os
from rig import FPS

SR = 44100
T0 = {}; acc = 0.0
acc = float(os.environ.get("FT", "30"))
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
import fluidsynth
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


SF = os.environ.get('SF2', '/home/claude/sf/GeneralUser-GS/GeneralUser-GS.sf2')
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

def finish(score, mus_gain=0.62, fadeout=1.6):
    tt = np.arange(N) / SR
    rt = norm(lp(rng.standard_normal(N), 180)) * 0.008
    sfx[:, 0] += rt; sfx[:, 1] += np.roll(rt, 900)
    mus = score * np.clip((TOTAL + 0.2 - tt) / fadeout, 0, 1)[:, None]
    mus /= (np.max(np.abs(mus)) + 1e-9)
    mix = (mus * mus_gain if not os.environ.get('NOMUSIC') else 0) + sfx * 1.0
    mix = mix[:int(TOTAL * SR)]
    mix /= np.max(np.abs(mix)) * 1.12
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(os.environ.get('OUT', 'mix.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('ok', TOTAL)
CH = {'F': (41, [53, 57, 60]), 'C': (36, [52, 55, 60]), 'Bb': (34, [50, 53, 58]), 'Dm': (38, [50, 53, 57]), 'Gm': (43, [50, 55, 58]),
      'A': (45, [49, 52, 57]), 'Am': (45, [48, 52, 57]), 'C7': (36, [52, 55, 58]), 'G': (43, [50, 55, 59]), 'Em': (40, [52, 55, 59]),
      'D': (38, [50, 54, 57]), 'Eb': (39, [51, 55, 58]), 'Ab': (44, [51, 56, 60]), 'Cm': (36, [51, 55, 60]), 'Fm': (41, [53, 56, 60])}
def chord(t, c, d, ch=2, v=50, octave=0, bass_ch=None, bv=60):
    bass, up = CH[c]
    for n_ in up: nf(t, ch, n_ + 12 * octave, v, d)
    if bass_ch is not None: nf(t, bass_ch, bass, bv, d)
def arp(t, c, d_beat, ch=6, v=50, n=6):
    bass, up = CH[c]; tones = [bass + 12] + up + [up[0] + 12]
    for j in range(n): nf(t + j * d_beat, ch, tones[[0, 1, 2, 3, 4, 3][j % 6]], v - 4 * (j % 2), d_beat * 2.6)
