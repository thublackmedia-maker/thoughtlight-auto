import os; os.environ.setdefault('FT', '30')
from akit import *
tt = np.arange(N) / SR
# morning birds? keep real: soft room tone + clock
for k in range(0, 17): put(clock(k % 2 == 0) * 0.05, 0.5 + k, 1.0, 0.5)
put(rustle(0.5, 1.0), 0.0, 1.0, -0.4)
for k in range(2): put(footstep('wood', 0.15), 0.05 + k * 0.25, 1.0, 0.2)
put(clink(0.2), 0.7, 1.0, 0.1)
for td in (3.4, 6.6, 11.8): put(rustle(0.4, 0.8), td + 0.1, 1.0, -0.3)
put(rustle(0.3, 0.9), 3.7, 1.0, 0.0)          # album
for k in range(3): put(rustle(0.12, 0.6), 7.0 + k * 0.12, 1.0, 0.4)   # sticky notes
# record player
put(click(0.5), 15.95, 1.0, 0.6)
crk = int(14.5 * SR); vin = (rng.random(crk) < 0.0009).astype(float); vin = hp(lp(vin, 6000), 1200) * 0.25 + norm(bp(rng.standard_normal(crk), 600, 3000)) * 0.004
put(vin, 16.0, 1.0, 0.55)
for k in range(5): put(footstep('wood', 0.16), 15.0 + k * 0.17, 1.0, 0.4)
for k in range(5): put(footstep('wood', 0.14), 17.0 + k * 0.24, 1.0, -0.2 + k * 0.08)
put(rustle(0.6, 1.0), 23.5, 1.0, 0.0)
# ---------- music: before the record, sparse piano; the record = old waltz (muffled 'gramophone' then full) ----------
seq = [(0.4, 'F'), (3.5, 'Dm'), (6.7, 'Bb'), (9.7, 'Gm'), (11.9, 'Dm')]
for i, (t0, c) in enumerate(seq):
    d = (seq[i + 1][0] if i + 1 < len(seq) else 15.5) - t0
    bass, up = CH[c]; k = 0
    while k * 0.8 < d - 0.05:
        nf(t0 + k * 0.8, 1, [bass + 12, up[1], up[2], up[1]][k % 4], 40 if c not in ('Gm', 'Dm') else 36, 1.2); k += 1
    chord(t0, c, d, ch=2, v=24)
for (tq, n_) in [(0.4, 72), (1.2, 77), (2.0, 76), (3.5, 74), (4.3, 72), (6.7, 70), (7.5, 74), (8.3, 77), (9.7, 70), (10.5, 69), (11.9, 69)]:
    nf(tq, 4, n_ + 12, 46, 0.8)
EVW = []
W0 = 16.05; B = 0.42
waltz = [('F', 0), ('C', 3), ('C7', 6), ('F', 9), ('Bb', 12), ('F', 15), ('C', 18), ('F', 21)]
mel = [77, 81, 84, 84, 82, 81, 79, 76, 77, 79, 81, 79, 77, 74, 72, 74, 77, 81, 84, 86, 84, 81, 79, 77]
bar = 0; t0 = W0
while t0 < 30.2:
    c = waltz[bar % len(waltz)][0]; bass, up = CH[c]
    EVW += [(t0, 1, 5, bass, 70), (t0 + B * 0.9, 0, 5, bass, 0)]
    for k in (1, 2):
        for n_ in up: EVW += [(t0 + k * B, 1, 6, n_ + 12, 46), (t0 + k * B + B * 0.6, 0, 6, n_ + 12, 0)]
    for k in range(3):
        n_ = mel[(bar * 3 + k) % len(mel)]
        EVW += [(t0 + k * B, 1, 7, n_, 78), (t0 + k * B + B * 0.95, 0, 7, n_, 0)]
    if t0 > 18.0:
        for n_ in up: EVW += [(t0, 1, 2, n_, 50), (t0 + 3 * B, 0, 2, n_, 0)]
    bar += 1; t0 += 3 * B
EV.extend(EVW)
def setup(fs, sfid):
    for ch, prog_ in [(1, 0), (2, 49), (4, 8), (5, 32), (6, 0), (7, 40)]: fs.program_select(ch, sfid, 0, prog_)
    for ch in range(8): fs.cc(ch, 91, 95)
    for ch, v in [(1, 92), (2, 80), (4, 80), (5, 84), (6, 78), (7, 96)]: fs.cc(ch, 7, v)
score = render(EV, setup)
# gramophone: band-limit the record for its first seconds, opening to full as he remembers
k = np.clip((tt - 18.0) / 2.0, 0, 1)[:, None]
muff = np.stack([bp(score[:, 0], 300, 3000), bp(score[:, 1], 300, 3000)], 1)
score = score * (tt < 16.0)[:, None] + (muff * (1 - k) + score * k) * (tt >= 16.0)[:, None]
finish(score, 0.62)
