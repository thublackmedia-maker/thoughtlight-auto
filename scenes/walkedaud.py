import os; os.environ.setdefault('FT', '30')
from ascore import *
from walked import (SHOE_PICK, KNEEL_A, SHOES_ON, RUN_A, LOOK_DOWN, WALK_B, M_START, C_START, YEARS,
                    ARRIVE_C, KNEEL_C, LID, SANDALS_OFF, NEW_ON, FACE, GOLD, HUG, THESIS_T)
# Original music: own chords and an own 8-bar "road theme" in F major; no borrowed melodies.
THEME = [(69, 1), (72, 1), (74, 1.5), (72, .5), (69, 1), (67, 1), (65, 2), (67, 1), (69, 1), (72, 1), (70, 1), (69, 4)]
THEME2 = [(69, 1), (72, 1), (77, 1.5), (76, .5), (74, 1), (72, 1), (74, 2), (72, 1), (69, 1), (70, 1), (67, 1), (65, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 300), ('rustle', SHOE_PICK - 0.2, -0.2, 0.6), ('steps', SHOE_PICK + 0.6, 0.0, 0.6, 3, 0.3), ('rustle', KNEEL_A, 0.1, 0.8),
      ('chime', SHOES_ON, 0.2, 0.9), ('steps', RUN_A, 0.3, 0.7, 9, 0.17), ('steps', WALK_B, -0.3, 0.6, 4, 0.32),
      ('whoosh', M_START - 0.25, 0.0, 1.0)]
for (t0, _) in YEARS[1:]: ev.append(('whoosh', t0 - 0.2, 0.0, 0.8))
ev += [('steps', M_START + 0.3 + k * 0.9, -0.2, 0.45, 2, 0.45) for k in range(8)]
ev += [('whoosh', C_START - 0.2, 0.0, 1.0), ('steps', C_START + 0.2, 0.4, 0.6, 6, 0.3), ('rustle', KNEEL_C, 0.1, 0.9),
       ('click', LID, 0.1, 0.8), ('rustle', LID + 0.1, 0.1, 0.7), ('chime', LID + 0.3, 0.1, 0.7), ('thud', SANDALS_OFF + 0.3, -0.2, 0.35),
       ('rustle', NEW_ON - 0.2, 0.0, 0.8), ('chime', NEW_ON, 0.0, 1.1), ('rustle', HUG + 0.1, 0.0, 1.0)]
foley(ev)
put(water(YEARS[1][0] - M_START, 0.9), M_START, 1.0, 0.0)      # 2013 rain
# 1) 2010: warm, simple piano – the road theme
section(0.2, M_START, ['F', 'C', 'Dm', 'Bb'], beat=0.6, arp_ch=1, arp_v=38, pad_v=20, pattern=(0, 2, 3, 2))
play(THEME, 0.4, [(0, -6, 0)], 58, 0.36, cut=LOOK_DOWN)
for k, n_ in enumerate([65, 64, 62]): nf(LOOK_DOWN + k * 0.35, 1, n_, 44, 0.6)   # small falling line as she looks down
# 2) montage: years pass, more motion
section(M_START, C_START, ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'C'], beat=0.5, arp_ch=1, arp_v=42, pad_v=26, strings=True, pattern=(0, 2, 3, 2, 4, 2))
play(THEME, M_START + 0.2, [(4, -14, 12)], 50, 0.42, cut=C_START - 0.2)
# 3) 2026: quiet, the walk home and the box
section(C_START + 0.1, NEW_ON, ['Bb', 'F', 'Gm', 'C'], beat=0.6, arp_ch=6, arp_v=36, pad_v=22, pattern=(0, 2, 1, 2))
chord(LID, 'C', NEW_ON - LID, ch=2, v=36)
for k in range(8): nf(LID + 0.1 + k * 0.16, 6, [60, 64, 67, 72][k % 4] + 12, 32 + k * 3, 0.4)
# 4) shoes on: the theme returns, full and warm, then resolve for the thesis
b2 = 0.42
t1 = play(THEME2, NEW_ON + 0.1, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 72, b2)
seg = 4 * b2
for i, c in enumerate(['F', 'Dm', 'Bb', 'C']):
    a = NEW_ON + 0.1 + i * seg
    section(a, a + seg, [c], beat=b2 * 2, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['Bb', 'F', 'Dm', 'C', 'F'], beat=0.62, arp_ch=6, arp_v=46, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([77, 81, 84, 89]): nf(t1 + j * 0.1, 4, n_, 46, 0.9)
print('theme ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
