import os; os.environ.setdefault('FT', '30')
from ascore import *
from firstorder import (B_START, M_START, C_START, DAYS, RING, ANSWER, B_ASK, B_RED, B_PRESS, B_SELFIE,
                        BELL, STAND_UP, AT_DOOR, DOOR_OPEN, HAND, RIDER_GO, NOTE, PIP, THESIS_T)
# Original music: own chords and an own little "call home" theme in C major; no borrowed melodies.
THEME = [(67, 1), (69, .5), (72, 1.5), (71, .5), (69, .5), (67, 2), (64, 1), (65, 1), (67, 1), (69, 1), (67, 3)]
THEME2 = [(67, 1), (69, .5), (72, 1.5), (74, .5), (76, .5), (77, 2), (76, 1), (74, 1), (72, 1), (74, 1), (72, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 300), ('clock', 0.2, 0.4, 0.8, 3), ('click', RING - 0.05, 0.4, 0.7), ('tick', RING + 0.3, 0.4, 0.6), ('tick', RING + 0.6, 0.4, 0.6),
      ('click', ANSWER, 0.4, 0.9), ('whoosh', B_START - 0.2, 0.0, 0.9),
      ('rustle', B_ASK - 0.3, -0.1, 0.5), ('click', B_PRESS + 0.2, 0.0, 1.0), ('rustle', B_SELFIE, -0.1, 0.8),
      ('whoosh', M_START - 0.2, 0.0, 0.9)]
for (t0, _) in DAYS[1:]: ev.append(('whoosh', t0 - 0.15, 0.0, 0.6))
for (t0, _) in DAYS: ev += [('click', t0 + 0.9, -0.2, 0.6), ('click', t0 + 1.2, -0.2, 0.5)]
ev += [('whoosh', C_START - 0.2, 0.0, 0.9), ('clock', C_START + 0.2, 0.4, 0.8, 2), ('ding', BELL, -0.6, 1.2), ('ding', BELL + 0.8, -0.6, 1.0),
       ('rustle', STAND_UP, -0.2, 0.6), ('steps', STAND_UP + 0.2, -0.4, 0.7, 4, 0.3), ('creak', DOOR_OPEN - 0.05, -0.7, 0.9),
       ('rustle', HAND, -0.5, 1.0), ('steps', RIDER_GO, -0.8, 0.5, 3, 0.28), ('door', RIDER_GO + 0.5, -0.8, 0.8),
       ('rustle', NOTE - 0.1, -0.2, 0.9), ('chime', NOTE, 0.0, 1.0), ('chime', PIP, 0.4, 0.8), ('rustle', PIP + 0.4, 0.1, 0.6)]
foley(ev)
put(water(B_START - 0.1, 0.6), 0.0, 1.0, 0.3)                       # rain on her window
put(water(NOTE - C_START, 0.5), C_START, 1.0, 0.3)
# 1) midnight, alone: sparse minor piano
section(0.2, RING, ['Am', 'F'], beat=0.7, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
for k in range(6): nf(RING + k * 0.13, 4, [79, 84, 88][k % 3], 46, 0.25)   # ringtone
for k in range(6): nf(RING + 0.45 + k * 0.13, 4, [79, 84, 88][k % 3], 42, 0.25)
chord(ANSWER, 'C', B_START - ANSWER, ch=2, v=28)
# 2) the call: light, playful
section(B_START, B_PRESS, ['C', 'G', 'Am', 'F'], beat=0.42, arp_ch=1, arp_v=44, pad_v=22, pattern=(0, 3, 2, 3))
nf(B_PRESS + 0.2, 4, 60, 60, 0.35); nf(B_PRESS + 0.55, 4, 55, 56, 0.5)    # "call ended" blip
section(B_PRESS + 0.8, M_START, ['F', 'G'], beat=0.42, arp_ch=1, arp_v=40, pad_v=20, pattern=(0, 3, 2, 3))
# 3) montage: the theme, patient and warm
section(M_START, C_START, ['C', 'Am', 'F', 'G', 'C', 'Em', 'F', 'G'], beat=0.5, arp_ch=1, arp_v=42, pad_v=26, strings=True, pattern=(0, 2, 3, 2, 4, 2))
play(THEME, M_START + 0.2, [(0, -6, 0)], 60, 0.42, cut=C_START - 0.2)
# 4) day 4: quiet, then the doorbell
section(C_START + 0.1, BELL, ['Am', 'F'], beat=0.7, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
chord(BELL, 'F', DOOR_OPEN - BELL, ch=2, v=30); chord(DOOR_OPEN, 'G', NOTE - DOOR_OPEN, ch=2, v=36)
for k in range(8): nf(DOOR_OPEN + 0.1 + k * 0.2, 6, [55, 59, 62, 67][k % 4] + 12, 30 + k * 3, 0.4)
# 5) the note: the theme returns full, resolves for the thesis
b2 = 0.44
t1 = play(THEME2, NOTE + 0.1, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 72, b2)
seg = 4 * b2
for i, c in enumerate(['C', 'Am', 'F', 'G']):
    a = NOTE + 0.1 + i * seg
    section(a, a + seg, [c], beat=b2 * 2, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['F', 'C', 'Am', 'G', 'C'], beat=0.62, arp_ch=6, arp_v=46, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([72, 76, 79, 84]): nf(t1 + j * 0.1, 4, n_, 46, 0.9)
print('theme ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
