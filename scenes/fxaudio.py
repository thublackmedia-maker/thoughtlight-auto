import os; os.environ.setdefault('FT', '30')
from ascore import *
from fix import STAGES, OLD, BACK
ev = [('room', 0, 0, 320)]
for (s0, lab, ks) in STAGES:
    if s0 > 0: ev.append(('whoosh', s0 - 0.15, 0.0, 0.5))
    for k in range(5): ev.append(('click', s0 + 0.7 + k * 0.28, 0.1, 0.6))
    ev.append(('clink', s0 + 1.9, 0.1, 0.8))
ev += [('rustle', 7.2, 0.1, 0.8), ('rustle', 7.6, 0.1, 0.8), ('whoosh', OLD - 0.15, 0.0, 0.5), ('clink', 12.1, 0.0, 1.0), ('thud', 12.15, 0.0, 0.3),
       ('steps', BACK, 0.7, 1.0, 4, 0.25)]
for k in range(8): ev.append(('click', BACK + 1.1 + k * 0.3, 0.2, 0.6))
ev += [('click', 17.35, 0.2, 1.2), ('rustle', 21.4, 0.0, 1.2), ('clock', OLD, -0.5, 1.5, 4)]
foley(ev)
st = norm(bp(rng.standard_normal(int(0.6 * SR)), 1000, 6000)) * 0.05
put(st, 16.9, 1.0, 0.2)
section(0.3, OLD, ['G', 'C', 'G', 'D', 'Em', 'C', 'D', 'G'], beat=0.6, arp_ch=1, arp_v=50, pad_v=28)
melody([(0.3, 74, 0.6), (0.9, 79, 0.6), (1.5, 83, 1.2), (2.8, 81, 0.6), (3.4, 79, 1.2), (4.6, 76, 0.6), (5.2, 79, 1.2), (6.4, 74, 1.2), (7.8, 76, 0.6), (8.4, 74, 1.4)], ch=0, v=58)
section(OLD, 17.3, ['Em', 'C', 'Am', 'D'], beat=0.9, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
# the radio plays an old-time tune (muffled), the score grows out of it
R = []
B = 0.42; t0 = 17.4; prog = ['G', 'G', 'C', 'G', 'D', 'D', 'G', 'G', 'C', 'C', 'G', 'Em', 'C', 'D', 'G', 'G', 'G', 'G']
mel = [79, 81, 83, 79, 81, 79, 76, 74, 76, 79, 84, 83, 81, 79, 78, 79, 74, 76, 79, 83, 86, 84, 83, 81, 79, 76, 74, 79]
i = 0
while t0 < 30.2:
    c = prog[(i // 3) % len(prog)]; bass, up = CH[c]
    nf(t0, 7, mel[i % len(mel)], 74, B * 0.95)
    if i % 3 == 0: nf(t0, 5, bass, 64, B * 0.9)
    else:
        for n_ in up: nf(t0, 6, n_ + 12, 40, B * 0.5)
    i += 1; t0 += B
section(20.0, 30.2, ['G', 'C', 'D', 'G'], beat=0.84, arp_ch=1, arp_v=30, pad_v=40, strings=True, choir=True, pattern=(0, 2, 3, 2))
score = render(EV, lambda fs, sfid: setup_std(fs, sfid, extra={5: 32, 6: 0, 7: 22}))
tt = np.arange(N) / SR
k = np.clip((tt - 19.0) / 2.0, 0, 1)[:, None]
muff = np.stack([bp(score[:, 0], 400, 3000), bp(score[:, 1], 400, 3000)], 1)
score = score * (tt < 17.3)[:, None] + (muff * (1 - k) + score * k) * (tt >= 17.3)[:, None]
finish(score, 0.62)
