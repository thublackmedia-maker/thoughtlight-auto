import os; os.environ.setdefault('FT', '30')
from ascore import *
from angel import CAKE_OUT, PAY, MONT0, MONT1, BACK, SLIDE, OPEN, JUMP, TAP2, THESIS
# Own music: an original little "register 4" theme (no existing song).
THEME = [(64, 1), (67, 1), (69, 2), (67, 1), (64, 1), (62, 2), (60, 1), (62, 1), (64, 1), (67, 1), (65, 4),
         (65, 1), (69, 1), (72, 2), (71, 1), (69, 1), (67, 2), (64, 1), (65, 1), (67, 1), (62, 1), (60, 4)]
THEME_CH = ['C', 'Am', 'F', 'G', 'F', 'C', 'Dm', 'G', 'F', 'Am', 'G', 'C']

def play(seq, t0, ch, v, beat, cut=None, oct_=0):
    t = t0
    for (n_, b) in seq:
        if n_ and (cut is None or t < cut):
            nf(t, ch, n_ + oct_, v, min(b * beat * 0.92, (cut - t) if cut else 99))
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
ev += [('click', 0.4 + k * 0.55, 0.3, 0.7) for k in range(6)]                    # scanner beeps
ev += [('coin', 0.8 + k * 0.8, -0.2, 0.8) for k in range(6)]                       # coins on the counter
ev += [('rustle', CAKE_OUT, -0.2, 0.6), ('rustle', PAY - 0.8, 0.3, 0.5), ('click', PAY, 0.3, 1.0), ('ding', PAY + 0.15, 0.2, 0.7)]
ev += [('rustle', PAY + 2.0, -0.2, 0.5), ('whoosh', MONT0 - 0.15, 0.0, 0.8), ('clock', MONT0 + 0.3, 0.0, 1.0, 4)]
ev += [('click', MONT0 + 0.5 + k * 0.44, 0.3, 0.5) for k in range(8)]
ev += [('bell', BACK, -0.6, 0.8), ('steps', BACK + 0.1, -0.6, 0.6, 5, 0.3), ('rustle', SLIDE, -0.1, 0.6), ('whoosh', SLIDE + 0.1, 0.1, 0.5),
       ('rustle', OPEN, 0.2, 0.8), ('chime', OPEN + 0.25, 0.2, 1.0)]
ev += [('whoosh', JUMP - 0.15, 0.0, 1.0), ('click', TAP2, 0.3, 1.0), ('ding', TAP2 + 0.15, 0.2, 0.7), ('chime', TAP2 + 1.1, -0.2, 0.9)]
foley(ev)

# 1) lane 4: hesitant piano, music box picks out half the theme
section(0.0, 8.6, ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E' if False else 'G'], beat=0.6, arp_ch=1, arp_v=34, pad_v=16, pattern=(0, 2, 3, 2))
play(THEME[:11], 0.6, 0, 46, 0.6, cut=8.4)
# 2) she pays: suspended lift, then warm strings
chord(PAY - 0.6, 'F', 0.6, ch=2, v=30); chord(PAY, 'C', 2.4, ch=2, v=46)
for j, n_ in enumerate([72, 76, 79, 84]): nf(PAY + 0.2 + j * 0.12, 4, n_, 52, 0.9)
section(PAY + 0.3, MONT0, ['C', 'Am', 'F', 'G'], beat=0.6, arp_ch=6, arp_v=40, pad_v=30, strings=True, pattern=(0, 2, 3, 2))
play(THEME[:6], PAY + 0.4, 0, 56, 0.45)
# 3) two weeks: steady, quiet ostinato
section(MONT0, MONT1 + 0.2, ['Am', 'F', 'C', 'G'], beat=0.44, arp_ch=1, arp_v=32, pad_v=16, pattern=(0, 2, 1, 3))
# 4) she comes back: the theme in full, growing
t0 = BACK + 0.2
play(THEME, t0, 0, 58, 0.42, cut=JUMP - 0.1)
play(THEME, t0, 3, 36, 0.42, cut=JUMP - 0.1, oct_=-12)
for i in range(6):
    a = t0 + i * 0.84
    if a < JUMP - 0.2: section(a, a + 0.84, [THEME_CH[i]], beat=0.42, arp_ch=6, arp_v=44 if a < OPEN else 52, pad_v=30 if a < OPEN else 40,
                               bass=a >= OPEN - 0.5, strings=a >= OPEN - 0.5, pattern=(0, 2, 3, 2))
# 5) 2040 and the thesis: full and warm
t1 = JUMP + 0.1
play(THEME, t1, 0, 62, 0.4)
play(THEME, t1, 4, 34, 0.4, oct_=12)
for i, c in enumerate(THEME_CH * 2):
    a = t1 + i * 0.8
    if a > 29.4: break
    section(a, a + 0.8, [c], beat=0.4, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=a > THESIS, pattern=(0, 2, 3, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.2 + j * 0.1, 4, n_, 42, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=10, arp=0)), 0.62)
