import os; os.environ.setdefault('FT', '30')
from ascore import *
from doorbell import B0, C0, D0, THESIS, SUNPOP
# Original score (own melody + chords, A minor -> C major). A restless night piano, a sneaky tiptoe
# harp motif for Dad on the doorstep (it stops dead when his finger nears the bell), then the same
# motif grows warm in the morning and opens into a full theme for the pitch.

ev = [('room', 0, 0, 400)]
# --- A: night flat, clock ticking, pacing, a text sent
ev += [('clock', 0.2, 0.5, 0.9, 6), ('steps', 0.3, 0.0, 0.5, 9, 0.33)]
for t_ in (4.05, 5.05): ev += [('click', t_, -0.2, 0.5)]
ev += [('whoosh', 4.0, -0.2, 0.4), ('whoosh', 5.0, -0.2, 0.4)]
# --- B: car arrives, door, tiptoe steps, cup on the mat, paper
k0 = B0
n = int(1.6 * SR); eng = norm(lp(rng.standard_normal(n), 180)) * np.sin(np.pi * np.arange(n) / n) ** 1.5 * 0.12
put(eng, k0 - 0.1, 1.0, -0.6)
ev += [('whoosh', k0 - 0.08, 0.0, 0.5), ('door', k0 + 1.25, -0.5, 0.5), ('door', k0 + 1.9, -0.5, 0.35)]
ev += [('steps', k0 + 1.35, -0.3, 0.35, 7, 0.22)]
ev += [('clink', k0 + 3.45, 0.0, 0.6), ('rustle', k0 + 3.5, 0.0, 0.4)]
ev += [('rustle', k0 + 5.95, 0.0, 0.3), ('steps', k0 + 7.0, -0.2, 0.3, 4, 0.24)]
# --- C: door opens, birds, paper, the sun
ev += [('whoosh', C0 - 0.08, 0.0, 0.5), ('creak', C0 + 0.05, 0.0, 0.8), ('rustle', C0 + 1.35, 0.1, 0.6)]
put(page(0.6), C0 + 1.65, 1.0, 0.0)
put(robin(0.35), C0 + 0.6, 1.0, -0.6); put(robin(0.3), C0 + 3.0, 1.0, 0.6)
ev += [('chime', SUNPOP, 0.0, 0.9)]
# --- D: the pitch
ev += [('whoosh', D0 - 0.08, 0.0, 0.5), ('click', D0 + 0.6, 0.3, 0.4), ('click', D0 + 1.6, 0.3, 0.4)]
foley(ev)

MOTIF = [(69, .5), (72, .5), (76, 1), (74, .5), (72, .5), (71, 1), (69, 2)]       # her worry theme
TIP = [(64, .5), (0, .5), (67, .5), (0, .5), (69, .5), (67, .5), (64, 1)]          # Dad's tiptoe
HOPE = [(67, 1), (72, 1), (76, 1.5), (74, .5), (72, 1), (76, 1), (79, 2), (77, 1), (76, 1), (74, 1), (72, 3)]

def tune(seq, t0, beat, v, ch=0, oct_=0, dbl=None, cut=None):
    t = t0
    for n_, b in seq:
        if n_ and (cut is None or t < cut):
            nf(t, ch, n_ + oct_, v, b * beat * 0.9)
            if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 14, b * beat * 0.9)
        t += b * beat
    return t

# 1) night – restless minor piano, the worry motif twice
section(0.1, B0, ['Am', 'F', 'Dm', 'Em'], beat=0.5, arp_ch=1, arp_v=34, pad_v=16, pattern=(0, 2, 3, 2))
tune(MOTIF, 0.4, 0.42, 48, ch=1, oct_=12)
tune(MOTIF, 3.2, 0.42, 44, ch=1, oct_=12)
# 2) doorbell camera – sneaky tiptoe plucks while he walks, silence at the bell, soft resolve at the thumbs-up
section(B0, B0 + 3.95, ['Am', 'C', 'Am', 'G'], beat=0.44, arp_ch=6, arp_v=26, pad_v=12, pattern=(0, 2))
t = B0 + 1.3
while t < B0 + 3.9: t = tune(TIP, t, 0.22, 52, ch=6, oct_=12)
for j, n_ in enumerate([76, 79]): nf(B0 + 4.0 + j * 0.35, 4, n_ + 12, 34, 0.6)    # held breath at the bell
chord(B0 + 4.7, 'F', 1.3, ch=2, v=26)
chord(B0 + 5.95, 'C', 2.0, ch=2, v=34); tune([(72, 1), (76, 1), (79, 2)], B0 + 5.95, 0.3, 50, ch=4, oct_=12)
t = B0 + 7.0
while t < C0 - 0.2: t = tune(TIP, t, 0.22, 40, ch=6, oct_=12, cut=C0 - 0.2)
# 3) morning – the tiptoe motif turned warm, lift at the sun
section(C0, SUNPOP, ['C', 'Am', 'F', 'G'], beat=0.5, arp_ch=1, arp_v=34, pad_v=20, pattern=(0, 2, 3, 2))
tune([(72, 1), (76, 1), (79, 1), (77, 1), (76, 2)], C0 + 1.7, 0.36, 46, ch=4, oct_=12)
for k in range(6): nf(SUNPOP - 0.1 + k * 0.06, 4, [72, 76, 79, 84, 88, 91][k], 40 + k * 3, 0.6)
section(SUNPOP, D0, ['F', 'C'], beat=0.5, arp_ch=6, arp_v=40, pad_v=28, strings=True, pattern=(0, 2, 3, 2))
# 4) the pitch – full theme
e = tune(HOPE, D0 + 0.1, 0.36, 62, ch=0, dbl=3)
section(D0, THESIS, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.5, arp_ch=6, arp_v=46, pad_v=32, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
e2 = tune([(72, 1), (76, 1), (79, 1.5), (77, .5), (76, 1), (74, 1), (72, 3)], THESIS + 0.1, 0.5, 58, ch=0, dbl=3)
section(THESIS, 29.6, ['F', 'G', 'Am', 'F', 'G', 'C'], beat=0.55, arp_ch=6, arp_v=40, pad_v=30, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(min(e2, 28.4) + j * 0.12, 4, n_, 40, 1.2)
print('theme ends', round(e, 2), round(e2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=10, arp=0)), 0.6)
