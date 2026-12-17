import os; os.environ.setdefault('FT', '30')
from ascore import *
from frontrow import DOOR_OPEN, ARRIVE
# Jingle Bells (James Lord Pierpont, 1857 – public domain), sung by the class.
E = 0.28
CHORUS = [(64, 1), (64, 1), (64, 2), (64, 1), (64, 1), (64, 2), (64, 1), (67, 1), (60, 1.5), (62, .5), (64, 4),
          (65, 1), (65, 1), (65, 1.5), (65, .5), (65, 1), (64, 1), (64, 1), (64, .5), (64, .5), (64, 1), (62, 1), (62, 1), (64, 1), (62, 2), (67, 2)]
TAIL = [(65, 1), (65, 1), (65, 1.5), (65, .5), (65, 1), (64, 1), (64, 1), (64, .5), (64, .5), (67, 1), (67, 1), (65, 1), (62, 1), (60, 4)]
CHORDS = ['C', 'C', 'C', 'C', 'F', 'C', 'D', 'G']          # one per 4 beats
def sing(seq, t0, chans, v, beat=E, cut=None, oct_=12):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + oct_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t
ev = [('room', 0, 0, 300), ('clock', 9.0, 0.5, 1.2, 4)]
ev += [('creak', DOOR_OPEN - 0.05, -0.8, 1.0), ('steps', DOOR_OPEN + 0.25, -0.7, 1.1, 6, 0.21), ('steps', DOOR_OPEN + 0.6, -0.8, 0.7, 6, 0.3),
       ('whoosh', ARRIVE - 0.1, 0.0, 1.2), ('chime', ARRIVE, 0.0, 1.1), ('rustle', ARRIVE + 0.3, 0.1, 0.8)]
foley(ev)
# 1) the class sings, thin and a bit lonely for him (music box + small choir)
end1 = sing(CHORUS, 0.3, [(0, 0, 0), (3, -18, 0)], 64, cut=8.5)
for i, c in enumerate(CHORDS):
    a = 0.3 + i * 4 * E
    if a < 8.4: chord(a, c, 4 * E, ch=2, v=24); nf(a, 6, CH[c][0] + 12, 40, 4 * E)
# 2) the song trails off – sparse minor piano
section(8.6, 13.0, ['Am', 'F', 'Dm', 'Em'], beat=0.55, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
# 3) door: a held suspended chord, then lift
chord(DOOR_OPEN, 'F', 1.6, ch=2, v=34); chord(DOOR_OPEN + 0.8, 'G', ARRIVE - DOOR_OPEN - 0.8, ch=2, v=42)
for k in range(8): nf(DOOR_OPEN + 0.2 + k * 0.17, 6, [55, 59, 62, 67][k % 4] + 12, 34 + k * 3, 0.4)
# 4) full, joyful chorus for her
t0 = ARRIVE + 0.12
t1 = sing(CHORUS, t0, [(0, 0, 0), (3, -6, 0), (4, -10, 12)], 74)
t2 = sing(TAIL, t1, [(0, 0, 0), (3, -4, 0), (4, -10, 12)], 76, beat=0.31)
seg = 4 * E
for i, c in enumerate(CHORDS):
    a = t0 + i * seg
    section(a, a + seg, [c], beat=E * 2, arp_ch=6, arp_v=50, pad_v=38, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, t2, ['F', 'C', 'G', 'C'], beat=0.62, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(t2 - 0.2 + j * 0.1, 4, n_, 50, 0.9)
print('song ends', round(t2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
