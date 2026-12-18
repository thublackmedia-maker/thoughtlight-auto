import os; os.environ.setdefault('FT', '30')
from ascore import *
from fine import SKEYS
from kit import kf
# Own chord progression + own melody (no borrowed tunes). A minor rain -> C major dawn.
def rumble(d=2.2, w=1.0):
    n = int(d * SR); t_ = np.arange(n) / SR
    return norm(lp(rng.standard_normal(n), 110)) * np.minimum(t_ / 0.15, 1) * np.exp(-t_ / 0.7) * 0.35 * w
def swoosh():
    n = int(0.35 * SR); t_ = np.arange(n) / SR; f = 600 + 1800 * t_ / t_[-1]
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.08) * 0.08
def knock():
    n = int(0.18 * SR); t_ = np.arange(n) / SR
    return norm(lp(rng.standard_normal(n), 900) * np.exp(-t_ / 0.02) + 0.6 * np.sin(2 * np.pi * 180 * t_) * np.exp(-t_ / 0.03)) * 0.4
# rain in her apartment
put(water(8.9, 1.4), 0.0, 1.0, -0.2); put(norm(lp(rng.standard_normal(int(8.9 * SR)), 500)) * 0.03 * np.linspace(1, 0.4, int(8.9 * SR)), 0.0, 1.0, 0.2)
put(rumble(2.4), 6.15, 1.0, 0.3)
put(ding() * 0.9, 0.75, 1.0, 0.2)
for k in range(16): put(tap(0.9), 2.6 + k * 0.1 + rng.uniform(0, 0.03), 1.0, 0.1)
put(swoosh(), 4.85, 1.0, 0.1)
# dad's room
put(ding() * 0.9, 8.9, 1.0, -0.1)
foley([('clock', 9.0, 0.5, 0.8, 2), ('creak2', 10.9, -0.2, 1.0), ('steps', 11.45, 0.0, 1.0, 7, 0.18), ('clink', 11.95, 0.4, 1.4), ('creak', 12.1, 0.6, 1.0)])
put(rattle(1.0), 11.98, 1.0, 0.4)
# the drive: engine hum follows the car's speed
n = int(7.6 * SR); tt_ = 12.75 + np.arange(n) / SR
spd = np.array([abs(kf(x + 0.05, SKEYS) - kf(x - 0.05, SKEYS)) * 10 for x in tt_[::441]]); spd = np.interp(np.arange(n), np.arange(len(spd)) * 441, spd) / 1300.0
eng = (0.5 * np.sin(2 * np.pi * np.cumsum(45 + 25 * spd) / SR) + norm(lp(rng.standard_normal(n), 160))) * (0.25 + 0.75 * np.clip(spd, 0, 1))
road = norm(bp(rng.standard_normal(n), 300, 1500)) * np.clip(spd, 0, 1) * 0.25
e = np.ones(n); a = int(0.3 * SR); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a)
put((eng * 0.09 + road * 0.06) * e, 12.75, 1.0, 0.0)
foley([('door', 12.75, 0.2, 0.8), ('door', 15.9, -0.3, 0.7), ('rustle', 16.5, -0.3, 0.8), ('door', 17.42, -0.1, 0.7)])
for k in range(3): put(footstep('concrete', 0.15), 15.95 + k * 0.17, 1.0, -0.3); put(footstep('concrete', 0.15), 17.0 + k * 0.17, 1.0, -0.2)
# her door
for tk in (20.5, 20.78, 21.06): put(knock(), tk, 1.0, -0.2)
foley([('creak', 21.25, -0.3, 1.0), ('steps', 21.45, -0.2, 0.7, 3, 0.2), ('rustle', 23.6, 0.0, 1.2)])
# ---------------- music ----------------
B = 0.6
def arpeg(t0, t1, chords, ch=1, v=46, pat=(0, 2, 3, 2), step=B):
    seg = (t1 - t0) / len(chords)
    for i, c in enumerate(chords):
        a0 = t0 + i * seg; bass, up = CH[c]; tones = [bass + 12] + up + [up[0] + 12]; k = 0
        while k * step < seg - 0.05:
            nf(a0 + k * step, ch, tones[pat[k % len(pat)]], v - (4 if k % 2 else 0), step * 2.2); k += 1
        chord(a0, c, seg, ch=2, v=24)
# 1) rain: sparse minor piano + small falling melody
arpeg(0.3, 8.6, ['Am', 'F', 'C', 'G'], v=44)
melody([(0.3, 76, 0.9), (1.2, 74, 0.6), (1.8, 72, 1.2), (3.3, 72, 0.6), (3.9, 71, 0.6), (4.5, 69, 1.5), (6.3, 67, 0.6), (6.9, 69, 0.6), (7.5, 71, 1.0)], ch=0, v=52)
# 2) dad reads; a held question, then decision
arpeg(8.6, 10.9, ['Dm', 'Am'], v=40)
chord(10.9, 'F', 0.9, ch=2, v=44); chord(11.8, 'G', 1.0, ch=2, v=50); nf(10.9, 5, 41, 56, 0.9); nf(11.8, 5, 43, 60, 1.0)
for k in range(6): nf(11.0 + k * 0.28, 6, [57, 60, 64, 67, 72, 76][k], 40 + k * 3, 0.5)
# 3) the drive: steady pulse, building
section(12.8, 15.8, ['Am', 'F'], beat=0.5, arp_ch=6, arp_v=46, pad_v=28, bass=True)
section(15.8, 17.4, ['C'], beat=0.8, arp_ch=1, arp_v=34, pad_v=22)
section(17.4, 20.0, ['F', 'G'], beat=0.45, arp_ch=6, arp_v=52, pad_v=34, bass=True, strings=True)
# 4) the door: hush, then the hug opens into C major
chord(20.0, 'F', 1.8, ch=2, v=30); chord(21.8, 'Dm', 1.8, ch=2, v=32); nf(20.0, 5, 41, 44, 1.8); nf(21.8, 5, 38, 46, 1.8)
nf(21.3, 1, 69, 40, 0.8); nf(22.2, 1, 72, 42, 0.8); nf(22.9, 1, 74, 44, 0.8)
section(23.6, 30.0, ['C', 'G', 'Am', 'F', 'C'], beat=0.6, arp_ch=6, arp_v=52, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(23.6, 76, 1.2), (24.8, 79, 0.6), (25.4, 77, 0.6), (26.0, 76, 1.2), (27.2, 72, 0.6), (27.8, 74, 0.6), (28.4, 72, 1.6)], ch=0, v=60, dbl=1)
for j, n_ in enumerate([84, 88, 91, 96]): nf(23.62 + j * 0.09, 4, n_, 46, 0.8)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.6)
