import os; os.environ.setdefault('FT', '30')
from ascore import *
from chalk import S_ROAD, S_CLASS, S_YEARS, S_RET, BREAK, DOOR, GIVE, HUG, THESIS
# Original "chalk" theme (own melody + chords), C major.
THEME = [(67, 1), (72, 1), (74, 1), (76, 2), (74, 1), (72, 1), (69, 2), (67, 1), (69, 1), (72, 1), (74, 3)]
ANSWER = [(76, 1), (77, 1), (79, 2), (76, 1), (74, 1), (72, 2), (69, 1), (71, 1), (72, 4)]

def play(seq, t0, ch, v, beat, oct_=0, dbl=None, cut=None):
    t = t0
    for n_, b in seq:
        if cut is None or t < cut:
            nf(t, ch, n_ + oct_, v, b * beat * 0.95)
            if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 10, b * beat * 0.95)
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
# office: typing, screen off, chair
ev += [('tick', 0.2 + i * 0.13 + 0.03 * (i % 3), 0.2, 0.5) for i in range(18)]
ev += [('click', 5.0, 0.2, 0.8), ('creak2', 5.3, -0.2, 0.6)]
# mountain road
ev += [('whoosh', S_ROAD + 0.05, 0.0, 0.8), ('steps', S_ROAD + 0.3, -0.4, 0.45, 8, 0.27), ('steps', S_ROAD + 2.6, 0.3, 0.4, 4, 0.3)]
# classroom: bell, chalk, stars, rocket
ev += [('bell', S_CLASS + 0.1, 0.3, 0.7), ('scratch', S_CLASS + 0.5, -0.4, 0.5), ('scratch', S_CLASS + 0.9, -0.4, 0.5), ('scratch', S_CLASS + 1.3, -0.4, 0.5),
       ('chime', S_CLASS + 1.85, -0.2, 0.8), ('scratch', S_CLASS + 2.45, -0.4, 0.4), ('scratch', S_CLASS + 2.72, -0.4, 0.4), ('scratch', S_CLASS + 2.99, -0.4, 0.4),
       ('scratch', S_CLASS + 3.35, -0.2, 0.6), ('scratch', S_CLASS + 3.75, -0.2, 0.6), ('whoosh', S_CLASS + 4.3, -0.2, 0.9), ('rustle', S_CLASS + 4.55, 0.3, 0.6)]
# years
ev += [('whoosh', S_YEARS + 0.05, 0.0, 0.7), ('steps', S_YEARS + 0.1, -0.3, 0.35, 5, 0.3), ('steps', S_YEARS + 1.0, -0.3, 0.35, 5, 0.3), ('steps', S_YEARS + 1.9, -0.3, 0.35, 5, 0.3), ('steps', S_YEARS + 2.65, -0.2, 0.35, 3, 0.3)]
# 2040
ev += [('scratch', S_RET + 0.2, -0.3, 0.4), ('click', BREAK, -0.2, 0.9), ('creak', DOOR - 0.05, 0.7, 1.0), ('steps', 23.4, 0.5, 0.5, 4, 0.25),
       ('chime', GIVE + 0.3, 0.0, 0.9), ('rustle', HUG + 0.1, 0.0, 1.0)]
foley(ev)

# 1) office: lonely piano
section(0.2, S_ROAD, ['Am', 'F', 'C', 'G'], beat=0.75, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
play([(64, 2), (67, 1), (69, 3), (67, 1), (64, 1), (62, 4)], 2.6, 0, 44, 0.42)
# 2) mountain: lift with harp + strings
section(S_ROAD, S_CLASS, ['F', 'G', 'Am', 'G'], beat=0.5, arp_ch=6, arp_v=42, pad_v=30, strings=True, pattern=(0, 1, 2, 3, 4, 3))
# 3) classroom: the theme on music box, bright
B = 0.3
t1 = play(THEME, S_CLASS + 0.5, 4, 62, B, oct_=0)
t2 = play(ANSWER, t1, 4, 64, B)
section(S_CLASS + 0.5, S_YEARS - 0.2, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.6, arp_ch=1, arp_v=40, pad_v=26, pattern=(0, 2, 3, 2))
for j, n_ in enumerate([79, 84, 88, 91]): nf(S_CLASS + 4.3 + j * 0.08, 6, n_, 50, 0.6)
# 4) years: the theme slows down, wistful
section(S_YEARS, S_RET, ['F', 'C', 'Am', 'G'], beat=0.66, arp_ch=1, arp_v=34, pad_v=22, strings=True, pattern=(0, 2, 3, 2))
play(THEME[:7], S_YEARS + 0.2, 0, 50, 0.5)
# 5) 2040: last chalk – sparse minor, then the door
section(S_RET, DOOR, ['Am', 'Dm'], beat=0.7, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
chord(DOOR, 'F', 0.9, ch=2, v=32); chord(DOOR + 0.9, 'G', GIVE - DOOR - 0.9, ch=2, v=40)
for k in range(9): nf(DOOR + 0.2 + k * 0.18, 6, [55, 59, 62, 67][k % 4] + 12, 32 + k * 3, 0.45)
# 6) gift + hug: full theme
t3 = play(THEME, GIVE + 0.05, 0, 70, 0.34, dbl=3)
section(GIVE, 29.2, ['C', 'G', 'Am', 'F', 'C', 'G', 'C'], beat=0.66, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
play(ANSWER, t3, 4, 52, 0.34, cut=29.0)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 46, 1.0)
print('theme ends', round(t3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
