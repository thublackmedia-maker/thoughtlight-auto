import os; os.environ.setdefault('FT', '30')
from ascore import *
from gown import B_START, C_START, DIPLOMA, WALK_OFF, STEPS0, STEPS1, ARRIVE, DAD_UP, CAP0, GOWN0, GOWN1, BAG_TAKE, HUG, THESIS_T
# Original music: own chords and an own 8-bar theme ("the bag theme"), no borrowed melodies.
THEME = [(64, 1), (67, 1), (69, 2), (67, 1), (64, 1), (62, 2), (60, 1), (62, 1), (64, 1.5), (67, .5), (62, 4)]
THEME2 = [(64, 1), (67, 1), (69, 2), (72, 1), (71, 1), (69, 2), (67, 1), (69, 1), (71, 1.5), (74, .5), (72, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 260), ('rustle', 0.3, -0.5, 0.6),
      ('steps', 1.15, -0.2, 0.8, 5, 0.26), ('thud', 2.6, 0.4, 0.7), ('steps', 2.85, 0.2, 0.8, 3, 0.27), ('thud', 5.75, 0.0, 0.6), ('clink', 5.8, 0.0, 0.6),
      ('steps', 6.15, 0.2, 0.7, 5, 0.3), ('whoosh', B_START - 0.25, 0.0, 0.9), ('thud', B_START + 1.5, -0.1, 0.5), ('whoosh', 9.05, 0.0, 0.7),
      ('whoosh', 10.7, 0.0, 0.7), ('whoosh', C_START - 0.25, 0.0, 1.0),
      ('steps', C_START + 0.1, -0.5, 0.6, 5, 0.3), ('rustle', DIPLOMA, -0.1, 0.8), ('steps', WALK_OFF, 0.1, 0.6, 4, 0.3),
      ('steps', STEPS0, 0.3, 0.7, 5, 0.18), ('steps', STEPS1, 0.4, 0.6, 3, 0.28), ('creak2', DAD_UP, 0.0, 0.5),
      ('whoosh', CAP0, 0.1, 0.8), ('rustle', GOWN0, 0.0, 1.0), ('whoosh', GOWN0 + 0.1, 0.0, 0.8), ('chime', GOWN1, 0.0, 1.0),
      ('rustle', BAG_TAKE, 0.0, 0.8), ('rustle', HUG + 0.2, 0.0, 1.0)]
foley(ev)
# 1) 1994: lonely piano, the theme in A minor colour
section(0.2, B_START, ['Am', 'F', 'C', 'G'], beat=0.62, arp_ch=1, arp_v=36, pad_v=18, pattern=(0, 2, 3, 2))
play(THEME, 0.4, [(0, -4, 0)], 58, 0.42, cut=B_START - 0.1)
# 2) montage: same chords, more motion, years pass
section(B_START, C_START, ['F', 'G', 'Em', 'Am', 'F', 'G'], beat=0.5, arp_ch=1, arp_v=42, pad_v=26, strings=True, pattern=(0, 2, 3, 2, 4, 2))
for j, n_ in enumerate([76, 79, 81]): nf(B_START + 0.1 + j * 1.67, 4, n_ + 12, 44, 0.8)
# 3) graduation hall: a proud, steady own processional
section(C_START + 0.1, ARRIVE, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G'], beat=0.56, arp_ch=6, arp_v=40, pad_v=28, bass=True, pattern=(0, 2, 1, 2))
play(THEME2, C_START + 0.3, [(0, -8, 0)], 56, 0.4, cut=ARRIVE - 0.2)
# 4) the walk to him: suspended, held
chord(ARRIVE, 'F', 1.0, ch=2, v=34); chord(ARRIVE + 1.0, 'G', GOWN1 - ARRIVE - 1.0, ch=2, v=40)
for k in range(10): nf(CAP0 + k * 0.11, 6, [55, 59, 62, 67][k % 4] + 12, 32 + k * 3, 0.4)
# 5) the gown is his: the theme returns, full and warm, then resolve for the thesis
b2 = 0.46
t1 = play(THEME2, GOWN1 + 0.1, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 72, b2)
seg = 4 * b2
for i, c in enumerate(['C', 'Am', 'F', 'G']):
    a = GOWN1 + 0.1 + i * seg
    section(a, a + seg, [c], beat=b2 * 2, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['F', 'C', 'Am', 'G', 'C'], beat=0.62, arp_ch=6, arp_v=46, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(t1 + j * 0.1, 4, n_, 46, 0.9)
print('theme ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
