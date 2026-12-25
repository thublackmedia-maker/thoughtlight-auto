import os; os.environ.setdefault('FT', '30')
from ascore import *
from pinned import BEATS, T_ILL, RISE0, RISE1, T_STAGE, CLIMB0, STEP_DT, CLIMB1, PIN0, PINNED, T_STAR, STAR_UP, HUG
# Original score (own chords + own melody "Be brave today").
# Mornings: light music-box theme. 2025: sparse minor piano. Badge day: one rising note per step,
# a held breath while she pins, then the morning theme returns in full strings for the paper star.
ev = [('room', 0, 0, 300)]
for (t0, _y, _u, _c, _l) in BEATS:
    ev += [('rustle', t0 + 0.3, -0.1, 0.5), ('click', t0 + 0.95, 0.1, 0.8)]
ev += [('whoosh', BEATS[1][0] - 0.1, 0.0, 0.6), ('whoosh', BEATS[2][0] - 0.1, 0.0, 0.6)]
ev += [('whoosh', T_ILL - 0.12, 0.0, 0.8), ('clock', T_ILL + 0.3, 0.4, 1.0, 4), ('rustle', RISE0, 0.0, 0.8), ('thud', RISE1 + 0.35, -0.2, 0.4)]
ev += [('whoosh', T_STAGE - 0.12, 0.0, 0.8), ('thud', CLIMB0 - 0.5, -0.5, 0.4)]
for i in range(5): ev.append(('step', CLIMB0 + i * STEP_DT + 0.45, -0.3, 0.9))
ev += [('click', PINNED - 0.05, 0.0, 1.0), ('chime', PINNED, 0.0, 0.9), ('rustle', T_STAR, 0.1, 0.8), ('chime', STAR_UP, 0.0, 1.1), ('rustle', HUG, 0.0, 0.7)]
foley(ev)
# own theme: (beat, midi, beats)
THEME = [(0, 72, 1), (1, 74, 1), (2, 76, 2), (4, 79, 1), (5, 76, 1), (6, 74, 2), (8, 72, 1), (9, 69, 1), (10, 72, 1), (11, 74, 1), (12, 76, 4),
         (16, 77, 1), (17, 76, 1), (18, 74, 2), (20, 72, 1), (21, 74, 1), (22, 76, 2), (24, 74, 1), (25, 72, 1), (26, 71, 2), (28, 72, 4)]
def theme(t0, beat, ch, v, upto=32, dbl=None, frm=0):
    for (b, n_, d) in THEME:
        b -= frm
        if 0 <= b < upto:
            nf(t0 + b * beat, ch, n_, v, d * beat * 0.95)
            if dbl is not None: nf(t0 + b * beat, dbl, n_ - 12, v - 8, d * beat * 0.95)
# 1) mornings: music box theme over soft piano
b = 0.42
theme(0.15, b, 4, 52, upto=16)
section(0.15, T_ILL - 0.1, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.42, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
for t0 in (BEATS[1][0], BEATS[2][0]):
    for j, n_ in enumerate([79, 84]): nf(t0 + 0.95 + j * 0.08, 4, n_, 44, 0.5)
# 2) 2025: sparse minor piano
section(T_ILL, T_STAGE - 0.1, ['Am', 'F', 'C', 'G'], beat=0.6, arp_ch=1, arp_v=32, pad_v=20, pattern=(0, 2, 3, 2))
melody([(RISE1 + 0.3, 72, 0.6), (RISE1 + 0.9, 74, 0.6), (RISE1 + 1.5, 76, 1.2)], ch=0, v=50)
# 3) badge day: hush, then one rising note per step over a growing pad
chord(T_STAGE, 'Am', CLIMB0 - T_STAGE, ch=2, v=24); nf(T_STAGE, 5, 45, 44, CLIMB0 - T_STAGE)
steps = [60, 62, 64, 65, 67]
for i, n_ in enumerate(steps):
    a = CLIMB0 + i * STEP_DT + 0.4
    nf(a, 0, n_ + 12, 50 + i * 4, STEP_DT * 1.4); nf(a, 4, n_ + 24, 30 + i * 3, 0.5)
    chord(CLIMB0 + i * STEP_DT, ['F', 'Dm', 'C', 'F', 'G'][i], STEP_DT, ch=2, v=24 + i * 4)
# 4) pinning: held suspended breath, resolve on the click
chord(CLIMB1, 'F', PIN0 + 0.6 - CLIMB1, ch=2, v=34); chord(PIN0 + 0.6, 'G', PINNED - PIN0 - 0.6, ch=2, v=40)
for k in range(9): nf(PIN0 + 0.2 + k * 0.17, 1, [74, 77, 79][k % 3], 30 + k * 2, 0.16)
section(PINNED, T_STAR, ['C'], beat=0.5, arp_ch=1, arp_v=44, pad_v=32, bass=True, pattern=(0, 2, 3, 2))
# 5) the paper star: the morning theme in full strings, choir under the thesis
nf(T_STAR, 5, 41, 40, 0.8)
theme(STAR_UP - 0.05, 0.46, 6, 64, upto=16, dbl=0)  # first half
melody([(27.0, 74, 0.5), (27.5, 71, 0.5), (28.0, 72, 1.4)], ch=6, v=60, dbl=0)  # resolve home
section(STAR_UP - 0.05, 29.4, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.46, arp_ch=1, arp_v=42, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.4 + j * 0.1, 4, n_, 40, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
