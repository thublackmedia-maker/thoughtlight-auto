import os; os.environ.setdefault('FT', '30')
from ascore import *
from notebook import DEBTS, T_B, T_C, T_C2, T_D, PAGE0, STAMP, PAGE1, CRACK, CRUMBLE, SON_IN, RISE0, HUG
# Original score (own chords + own melody "The red notebook").
# Night: lonely music box over sparse minor piano, a clock and a pen. Deliveries: a steady driving
# arpeggio that lifts each year. Mother's Day: hush, the stamp, the stone breaks, then the theme in
# full strings and choir for the hug and thesis.
ev = [('room', 0, 0, 300), ('clock', 0.2, 0.4, 1.0, 8)]
for (ts, _) in DEBTS: ev += [('scratch', ts - 0.5, -0.2, 0.5), ('thud', ts + 0.3, -0.2, 0.5)]
ev += [('clink', 5.75, -0.3, 0.7), ('rustle', 5.3, -0.2, 0.5)]
ev += [('whoosh', T_B - 0.12, 0.0, 0.7), ('steps', T_B + 0.05, 0.3, 0.5, 4, 0.22), ('click', T_B + 0.2, 0.0, 0.6),
       ('clink', T_B + 1.05, -0.2, 0.7), ('rustle', T_B + 1.6, 0.0, 0.8)]
ev += [('whoosh', T_C - 0.12, 0.0, 0.9), ('whoosh', T_C2 - 0.12, 0.0, 0.8)]
for t0 in (T_C, T_C2):
    for j in range(4): ev.append(('coin', t0 + 0.4 + j * 0.75, 0.2, 0.8))
ev += [('whoosh', T_D - 0.12, 0.0, 0.8), ('clink', T_D + 0.35, -0.3, 0.7), ('rustle', T_D + 1.5, -0.2, 0.7),
       ('rustle', PAGE0, 0.0, 0.8), ('thud', STAMP, 0.0, 1.0), ('creak2', CRACK + 0.1, -0.2, 0.6),
       ('thud', CRUMBLE + 0.1, -0.2, 0.7), ('rustle', CRUMBLE + 0.2, -0.2, 1.0), ('creak', SON_IN - 0.45, 0.4, 0.8),
       ('steps', SON_IN + 0.1, 0.3, 0.7, 5, 0.25), ('rustle', HUG, 0.0, 0.8)]
foley(ev)
THEME = [(0, 76, 1), (1, 74, 1), (2, 72, 2), (4, 69, 1), (5, 72, 1), (6, 74, 2), (8, 76, 1), (9, 77, 1), (10, 76, 1), (11, 74, 1), (12, 72, 4),
         (16, 72, 1), (17, 74, 1), (18, 76, 2), (20, 79, 1), (21, 77, 1), (22, 76, 2), (24, 74, 1), (25, 72, 1), (26, 74, 2), (28, 72, 4)]
def theme(t0, beat, ch, v, upto=32, dbl=None, shift=0):
    for (b, n_, d) in THEME:
        if b < upto:
            nf(t0 + b * beat, ch, n_ + shift, v, d * beat * 0.95)
            if dbl is not None: nf(t0 + b * beat, dbl, n_ + shift - 12, v - 8, d * beat * 0.95)
# 1) night: music box theme in A minor colour over sparse piano
theme(0.2, 0.45, 4, 48, upto=16, shift=-3)
section(0.1, T_B - 0.1, ['Am', 'F', 'Dm', 'Em', 'Am', 'F', 'Dm', 'Em'], beat=0.5, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
# 2) he reads the page: low held pad, single high notes
chord(T_B, 'Dm', T_C - T_B, ch=2, v=26); nf(T_B, 5, 38, 44, T_C - T_B)
for j, n_ in enumerate([69, 72, 76, 74]): nf(T_B + 1.9 + j * 0.25, 1, n_, 36, 0.6)
# 3) deliveries: driving arpeggio with bass, lifting into 2025
section(T_C, T_C2, ['Am', 'F', 'C', 'G'], beat=0.4, arp_ch=1, arp_v=44, pad_v=26, bass=True, pattern=(0, 1, 2, 3, 2, 1))
section(T_C2, T_D - 0.1, ['F', 'G', 'Am', 'G'], beat=0.4, arp_ch=1, arp_v=48, pad_v=32, bass=True, strings=True, pattern=(0, 1, 2, 3, 2, 1))
theme(T_C2 + 0.05, 0.4, 0, 50, upto=8)
# 4) Mother's Day: soft piano, hush for the page, stamp lands on a suspended chord
section(T_D, PAGE0, ['C', 'Am'], beat=0.55, arp_ch=1, arp_v=34, pad_v=20, pattern=(0, 2, 3, 2))
chord(PAGE0, 'F', STAMP - PAGE0, ch=2, v=30); chord(STAMP, 'G', CRACK - STAMP, ch=2, v=38)
for k in range(8): nf(PAGE0 + 0.2 + k * 0.13, 1, [72, 76, 79][k % 3], 30 + k * 2, 0.2)
chord(CRACK, 'G', CRUMBLE - CRACK, ch=2, v=44)
for j, n_ in enumerate([67, 71, 74, 79]): nf(CRACK + j * 0.12, 4, n_ + 12, 40 + j * 4, 0.5)
# 5) the weight falls away: theme in full strings + choir under the hug and thesis
nf(CRUMBLE, 5, 36, 50, 1.0)
section(CRUMBLE, 29.4, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.44, arp_ch=1, arp_v=42, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
theme(CRUMBLE + 0.1, 0.44, 6, 64, upto=12, dbl=0)
melody([(27.4, 74, 0.5), (27.9, 71, 0.5), (28.4, 72, 1.2)], ch=6, v=60, dbl=0)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 40, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
