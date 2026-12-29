import os; os.environ.setdefault('FT', '30')
from ascore import *
from keys import W1, I1, W2, I3, B_START, C_START, ASK0, KNEEL, KEYS, FLIP0, FLIP1, OVER0, HUG, THESIS_T
# Original music: own chords and an own "window theme" (a little rising figure that never resolves until the end).
THEME = [(64, 1), (67, 1), (69, 2), (67, 1), (64, 1), (62, 2), (60, 1), (62, 1), (64, 1), (67, 1), (64, 4)]
RESOLVE = [(64, 1), (67, 1), (69, 2), (72, 1), (71, 1), (69, 2), (67, 1), (69, 1), (71, 1), (74, 1), (72, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 350), ('bus', 0.0, 0.0, 1.0), ('bus', 1.8, 0.0, 0.8), ('bus', 3.6, 0.0, 0.8), ('bus', 5.4, 0.0, 0.8), ('bus', 7.2, 0.0, 0.8),
      ('whoosh', I1[0] - 0.2, 0.0, 0.6), ('ding', 3.85, 0.4, 1.0), ('whoosh', W2[0] - 0.2, 0.0, 0.6), ('ding', 6.05, 0.4, 1.0),
      ('whoosh', I3[0] - 0.2, 0.0, 0.6), ('ding', 8.95, 0.4, 1.0),
      ('whoosh', B_START - 0.2, 0.0, 0.8), ('clock', B_START + 0.3, 0.5, 0.8, 5),
      ('whoosh', C_START - 0.2, 0.0, 0.9), ('steps', C_START + 0.2, -0.5, 0.7, 7, 0.28), ('rustle', KNEEL, -0.2, 0.7),
      ('chime', FLIP1, 0.4, 1.0), ('whoosh', FLIP0, 0.4, 0.8), ('whoosh', OVER0, 0.0, 0.9), ('rustle', HUG, 0.0, 0.9), ('rustle', HUG + 0.3, 0.1, 0.6)]
foley(ev)
for k in range(6): put(coin(0.5), B_START + 0.5 + k * 1.0, 1.0, -0.3)
for kt in KEYS:
    for j in range(3): put(key(1.0) * 2.0, kt + j * 0.05, 1.0, 0.0)
    nf(kt, 4, [84, 88, 91][KEYS.index(kt)], 46, 0.6)
# wipes on the glass
for t0, t1 in ((I1[0] + 0.1, I1[0] + 1.6), (I3[0] + 0.1, I3[0] + 1.6)):
    for k in range(int((t1 - t0) / 0.3)): put(rustle(0.18, 0.4), t0 + k * 0.3, 1.0, 0.2)
# 1) the bus: slow minor piano + the theme on celesta, it stops short each night
section(0.1, B_START, ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'Em'], beat=0.6, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
play(THEME, 0.4, [(4, -10, 12)], 52, 0.36, cut=3.8)
play(THEME, 4.6, [(4, -12, 12)], 50, 0.36, cut=6.0)
play(THEME, 6.7, [(4, -10, 12), (0, -22, 0)], 52, 0.33, cut=8.9)
# 2) one room: music box alone, low strings
section(B_START, C_START, ['Am', 'Em', 'F', 'G'], beat=0.66, arp_ch=0, arp_v=36, pad_v=20, strings=True, pattern=(0, 2, 1, 2))
for k in range(int((C_START - B_START) / 1.32)): nf(B_START + k * 1.32, 5, 33, 46, 0.7)
# 3) the house: brighter, major
section(C_START, KNEEL, ['C', 'G', 'Am', 'F'], beat=0.56, arp_ch=6, arp_v=40, pad_v=26, pattern=(0, 2, 3, 2))
play(THEME, C_START + 0.3, [(0, -16, 0)], 54, 0.42, cut=KNEEL - 0.1)
chord(KNEEL, 'F', 1.6, ch=2, v=34); chord(KNEEL + 0.8, 'G', FLIP1 - KNEEL - 0.8, ch=2, v=42)
for k in range(10): nf(KNEEL + 0.2 + k * 0.15, 6, [55, 59, 62, 67][k % 4] + 12, 30 + k * 3, 0.4)
# 4) the reveal: the theme finally resolves, full
t0 = FLIP1 + 0.05
t1 = play(RESOLVE, t0, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 72, 0.4)
seg = (t1 - t0) / 4
for i, c in enumerate(['F', 'C', 'Am', 'G']):
    a = t0 + i * seg
    section(a, a + seg, [c], beat=0.6, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['F', 'G', 'C', 'Am', 'F', 'C'], beat=0.62, arp_ch=6, arp_v=44, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
play(THEME, t1 + 0.2, [(0, -6, 0), (3, -16, 0)], 64, 0.44)
for j, n_ in enumerate([84, 88, 91, 96]): nf(THESIS_T + j * 0.1, 4, n_, 44, 0.9)
print('resolve ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
