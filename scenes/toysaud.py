import os; os.environ.setdefault('FT', '30')
from ascore import *
from toys import COINS0, PULL, AWAY, CUT_B, CUT_B2, CUT_C, FOUND1, FOUND2, CUT_D, GIVE1, GIVE2, LID0, REVEAL, HOLD, SHADOW0, THESIS
# Original "toy-shop" music-box tune (own melody, own chords). In 1978 it plays thin and in minor,
# at the end it returns warm and in major when the toys come home.
TUNE = [(76, 1), (79, 1), (84, 2), (83, 1), (81, 1), (79, 2), (77, 1), (79, 1), (81, 1), (76, 1), (74, 3), (0, 1),
        (76, 1), (79, 1), (84, 2), (86, 1), (84, 1), (81, 2), (79, 1), (77, 1), (76, 1), (74, 1), (72, 4)]
MINOR = [(76, 1), (79, 1), (81, 2), (79, 1), (77, 1), (76, 2), (74, 1), (76, 1), (77, 1), (72, 1), (71, 3)]

def play(seq, t0, ch, v, beat, cut=None, oct_=0):
    t = t0
    for (n_, b) in seq:
        if n_ and (cut is None or t < cut):
            nf(t, ch, n_ + oct_, v, b * beat * 0.92 if cut is None else min(b * beat * 0.92, cut - t))
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
ev += [('coin', COINS0 + 0.15, -0.5, 0.8), ('coin', COINS0 + 0.35, 0.5, 0.7), ('steps', PULL - 0.5, -0.6, 0.6, 3, 0.22), ('steps', AWAY + 0.1, -0.4, 0.6, 4, 0.26)]
ev += [('whoosh', CUT_B - 0.05, 0.0, 0.7), ('rustle', CUT_B + 0.6, 0.0, 0.8), ('whoosh', CUT_B2 - 0.05, 0.0, 0.6), ('rustle', CUT_B2 + 0.6, 0.0, 0.8)]
ev += [('whoosh', CUT_C - 0.05, 0.0, 0.6)] + [('click', CUT_C + 0.12 + k * 0.05, 0.2, 0.5) for k in range(11)]
ev += [('ding', FOUND1, 0.2, 0.5), ('ding', FOUND2, 0.2, 0.55)]
ev += [('whoosh', CUT_D - 0.05, 0.0, 0.6), ('steps', CUT_D, -0.4, 0.6, 3, 0.3), ('rustle', GIVE1, 0.3, 0.7), ('rustle', GIVE2, -0.3, 0.7),
       ('rustle', LID0, 0.0, 0.9), ('rustle', LID0 + 0.3, 0.0, 0.7), ('chime', REVEAL, 0.0, 1.0)]
ev += [('tick', HOLD + 0.45 + k * 0.16, 0.3, 0.5) for k in range(6)]
foley(ev)

# 1) 1978: the toy-shop tune, thin, minor, a little sad
play(MINOR, 0.3, 0, 54, 0.42)
section(0.3, CUT_B, ['Am', 'F', 'Dm', 'E' if 'E' in CH else 'Em'], beat=0.7, arp_ch=1, arp_v=30, pad_v=18, pattern=(0, 2, 3, 2))
# 2) their own Christmases: warm piano, but the tune never comes back for them
section(CUT_B, CUT_C, ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G'], beat=0.68, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
play(MINOR[:7], CUT_B + 1.3, 0, 36, 0.4)
play(MINOR[:7], CUT_B2 + 1.1, 0, 34, 0.4)
# 3) 2026: she searches – light, rising
section(CUT_C, CUT_D, ['F', 'G', 'Am', 'G'], beat=0.5, arp_ch=1, arp_v=38, pad_v=24, pattern=(0, 2, 3, 2))
for k in range(8): nf(FOUND2 + 0.1 + k * 0.12, 4, [72, 76, 79, 84][k % 4], 32 + k * 3, 0.4)
# 4) Christmas Eve: hush, then the reveal
section(CUT_D, REVEAL, ['F', 'C', 'Dm', 'G'], beat=0.75, arp_ch=1, arp_v=30, pad_v=22, pattern=(0, 2, 3, 2))
# 5) the tune comes home: major, music box + celesta, full
B = 0.36
t_end = play(TUNE, REVEAL + 0.15, 0, 72, B)
play(TUNE, REVEAL + 0.15, 4, 44, B, oct_=-12)
bars = ['C', 'G', 'C', 'G', 'C', 'F', 'C', 'G', 'C', 'G', 'C', 'G', 'F', 'G', 'C', 'C']
seg = 2 * B
for i, c in enumerate(bars):
    a = REVEAL + 0.15 + i * seg
    if a > 29.0: break
    section(a, a + seg, [c], beat=B, arp_ch=6, arp_v=46 + (8 if a > SHADOW0 else 0), pad_v=30 + (10 if a > SHADOW0 else 0), bass=a > SHADOW0 - 1, strings=a > SHADOW0, pattern=(0, 2, 3, 2))
# 6) thesis cadence
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.3 + j * 0.1, 4, n_, 42, 0.9)
print('tune ends', round(t_end, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
