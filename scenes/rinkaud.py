import os; os.environ.setdefault('FT', '30')
from ascore import *
from rink import B_START, C_START, D_START, NIGHT, SPIN0, SPIN1, WOB0, FALL, UP0, CURT0, CURT1, OUT0, OUT1, SKATES_ON, GLIDE, REFL, THESIS_T
# Original music: own chords and an own 8-bar "ice theme" in 6/8 feel, no borrowed melodies.
THEME = [(67, 1), (72, 1), (74, 1), (76, 2), (74, 1), (72, 1), (69, 1), (67, 2), (69, 1), (72, 1), (71, 1), (67, 3)]
THEME2 = [(64, 1), (67, 1), (72, 1), (71, 2), (69, 1), (67, 1), (65, 1), (64, 2), (65, 1), (69, 1), (67, 1), (72, 4)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t

ev = [('room', 0, 0, 500),
      ('scratch', 0.4, -0.3, 0.12), ('scratch', 1.5, -0.1, 0.12), ('whoosh', SPIN0, 0.1, 0.9), ('whoosh', SPIN0 + 0.45, 0.1, 0.7),
      ('scratch', WOB0, -0.2, 0.15), ('thud', FALL + 0.15, -0.2, 0.9), ('rustle', FALL + 0.2, -0.2, 0.6), ('rustle', UP0, -0.1, 0.6),
      ('whoosh', B_START - 0.25, 0.0, 0.9), ('clock', B_START + 0.3, 0.5, 1.0, 5), ('steps', B_START + 0.4, -0.5, 0.6, 4, 0.32),
      ('whoosh', C_START - 0.25, 0.0, 1.0), ('creak', C_START + 0.2, -0.6, 0.5),
      ('rustle', C_START + 0.8, 0.0, 0.5), ('rustle', C_START + 1.6, 0.1, 0.4), ('tick', NIGHT[1][0], 0.0, 0.8), ('whoosh', NIGHT[1][0] - 0.2, 0.0, 0.6),
      ('rustle', NIGHT[1][0] + 0.9, 0.2, 0.4), ('tick', NIGHT[2][0], 0.0, 0.8), ('whoosh', NIGHT[2][0] - 0.2, 0.0, 0.6), ('rustle', NIGHT[2][0] + 0.4, 0.3, 0.4),
      ('whoosh', D_START - 0.25, 0.0, 1.0), ('rustle', CURT0, -0.5, 1.0), ('chime', CURT1, -0.3, 0.9),
      ('creak', OUT0 - 0.1, -0.5, 0.6), ('steps', OUT0 + 0.1, -0.3, 0.5, 4, 0.3), ('chime', SKATES_ON, 0.0, 1.0),
      ('scratch', GLIDE + 0.2, 0.0, 0.1), ('scratch', GLIDE + 2.2, 0.1, 0.1), ('whoosh', REFL, 0.0, 0.8), ('scratch', 25.0, 0.2, 0.08)]
foley(ev)
# 1) 1975: bright, playful – the theme on music box over a light waltz-like arpeggio
section(0.2, B_START, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.5, arp_ch=1, arp_v=40, pad_v=22, pattern=(0, 2, 3, 2, 4, 2))
play(THEME, 0.3, [(4, -6, 12), (0, -16, 0)], 56, 0.3, cut=B_START - 0.1)
# 2) 2026: the same chords, minor and slow – memory
section(B_START, C_START, ['Am', 'F', 'Dm', 'Em'], beat=0.62, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
play(THEME, B_START + 0.5, [(4, -14, 12)], 50, 0.42, cut=C_START - 0.3)
# 3) the night: low pulse, building patience
section(C_START, D_START, ['Am', 'F', 'C', 'G', 'Am', 'F', 'G', 'G'], beat=0.48, arp_ch=1, arp_v=38, pad_v=24, strings=True, pattern=(0, 2, 1, 2))
for k in range(int((D_START - C_START) / 0.96)): nf(C_START + k * 0.96, 5, 33, 50, 0.5)
# 4) the curtain: suspended lift
chord(D_START + 0.1, 'F', 1.2, ch=2, v=34); chord(CURT1 - 0.2, 'G', OUT0 - CURT1 + 0.2, ch=2, v=40)
for k in range(10): nf(CURT0 + k * 0.12, 6, [55, 59, 62, 67][k % 4] + 12, 30 + k * 3, 0.4)
section(OUT0, GLIDE, ['F', 'G'], beat=0.6, arp_ch=6, arp_v=40, pad_v=30, pattern=(0, 2, 3, 2))
# 5) on the ice: the theme returns, full and warm, then resolves under the thesis
b2 = 0.36
t1 = play(THEME, GLIDE + 0.05, [(0, 0, 0), (3, -14, 0), (4, -12, 12)], 70, b2)
seg = (t1 - GLIDE) / 4
for i, c in enumerate(['C', 'Am', 'F', 'G']):
    a = GLIDE + 0.05 + i * seg
    section(a, a + seg, [c], beat=0.6, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
t2 = play(THEME2, t1, [(0, -4, 0), (3, -14, 0)], 66, 0.34)
section(t1, 30.0, ['F', 'C', 'Am', 'F', 'G', 'C'], beat=0.62, arp_ch=6, arp_v=44, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(THESIS_T + j * 0.1, 4, n_, 44, 0.9)
print('theme ends', round(t1, 2), round(t2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
