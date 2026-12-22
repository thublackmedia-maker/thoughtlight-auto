import os; os.environ.setdefault('FT', '30')
from ascore import *
from nevercried import MOM_IN, BOX_DOWN, LID, PAPER_DOWN, FB0, FB1, DOOR_OPEN, SHATTER, STAND_UP, HAND, HUG
# Own chords + the "Bridal Chorus" melody (Wagner, Lohengrin 1850 – public domain) as a memory motif.
BRIDAL = [(67, 1), (72, .75), (72, .25), (72, 2), (67, 1), (74, .75), (71, .25), (72, 2),
          (67, 1), (72, .75), (77, .25), (77, 1.5), (76, .5), (74, .75), (72, .25), (71, .75), (72, .25), (74, 2)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, min(b * beat * 0.95, (cut - t) if cut else 9))
        t += b * beat
    return t

ev = [('room', 0, 0, 300), ('clock', 0.4, 0.4, 0.8, 5), ('rustle', 0.6, -0.3, 0.6),
      ('steps', MOM_IN, 0.7, 0.9, 5, 0.26), ('thud', BOX_DOWN, 0.0, 0.8), ('rustle', LID, 0.1, 0.9), ('chime', LID + 0.3, 0.1, 0.7),
      ('rustle', PAPER_DOWN, -0.3, 0.8), ('whoosh', FB0 - 0.3, 0.0, 1.0), ('bell', FB0 + 0.1, 0.0, 0.6),
      ('steps', FB0 + 0.2, -0.4, 0.5, 8, 0.4), ('whoosh', FB1 - 0.3, 0.0, 1.0),
      ('creak', DOOR_OPEN - 0.05, 0.7, 0.9), ('steps', DOOR_OPEN + 0.3, 0.6, 0.6, 5, 0.32), ('rustle', STAND_UP, -0.2, 0.8),
      ('steps', STAND_UP + 0.4, -0.1, 0.8, 5, 0.3), ('rustle', HUG + 0.3, 0.1, 1.0)]
foley(ev)
for tc, w in [(8.7, 0.5), (9.6, 0.6), (16.8, 0.6), (17.5, 0.7), (18.05, 0.8), (18.5, 0.9)]:
    put(crack(w) * 0.5, tc, 1.0, -0.2)
put(crack(1.0) * 0.8, SHATTER, 1.0, -0.2)
for k in range(10):
    put(clink(0.2) * 0.35, SHATTER + 0.25 + k * 0.07 + 0.03 * math.sin(k * 3), 1.0, -0.5 + k * 0.1)
nf(SHATTER, 4, 96, 50, 1.2); nf(SHATTER + 0.1, 4, 91, 46, 1.2)

# 1) stone dad: sparse, low piano
section(0.2, 5.6, ['Am', 'F', 'C', 'G'], beat=0.66, arp_ch=1, arp_v=34, pad_v=16, pattern=(0, 2, 3, 2))
# 2) the box: warmer, pad opens
section(5.6, FB0 - 0.1, ['F', 'C', 'Dm', 'G'], beat=0.6, arp_ch=1, arp_v=38, pad_v=24, pattern=(0, 2, 3, 2, 4, 2))
nf(LID + 0.25, 0, 79, 46, 0.9); nf(LID + 0.7, 0, 76, 42, 0.9); nf(9.4, 0, 72, 40, 1.0)
# 3) 1996: the bridal melody on music box + celesta, soft strings
b = 0.42
play(BRIDAL, FB0 + 0.15, [(0, 0, 0), (4, -12, 12)], 62, b, cut=FB1 - 0.1)
for i, c in enumerate(['C', 'G', 'F', 'G']):
    a = FB0 + 0.15 + i * 4 * b
    if a < FB1 - 0.3: chord(a, c, min(4 * b, FB1 - a - 0.1), ch=2, v=30)
# 4) 2026: tension while the cracks spread
chord(FB1 + 0.1, 'Am', DOOR_OPEN + 1.0 - FB1, ch=2, v=26)
section(DOOR_OPEN + 1.0, SHATTER, ['F', 'G', 'Em', 'Am'], beat=0.5, arp_ch=6, arp_v=40, pad_v=30, pattern=(0, 2, 3, 2))
for k in range(8): nf(SHATTER - 0.9 + k * 0.11, 6, [57, 60, 64, 69][k % 4] + 12, 32 + k * 4, 0.4)
# 5) the stone breaks: bridal motif returns, full and warm, then resolve for the thesis
b2 = 0.44
t1 = play(BRIDAL, SHATTER + 0.35, [(0, 0, 0), (3, -14, 0), (4, -10, 12)], 72, b2)
seg = 4 * b2
for i, c in enumerate(['C', 'G', 'F', 'G']):
    a = SHATTER + 0.35 + i * seg
    section(a, a + seg, [c], beat=b2 * 2, arp_ch=6, arp_v=50, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['F', 'C', 'Am', 'G', 'C'], beat=0.62, arp_ch=6, arp_v=48, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(t1 + j * 0.1, 4, n_, 46, 0.9)
print('motif ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
