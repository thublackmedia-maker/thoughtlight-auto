import os; os.environ.setdefault('FT', '30')
from ascore import *
from parts import HOOK_END, MONT, SEG, CHORE, PAINT, BDAY, DOOR, SEE, HUG, RIDE, STOP, THESIS
# Original theme (own melody + chords): a small music-box "window" motif in D, a workshop pulse that grows
# with every month and every part, a hushed piano for the November nights, then the motif in full warmth.
RIDE_T0 = [RIDE + 0.0]
ev = [('room', 0, 0, 300)]
for (t0, month, *_r) in MONT:
    ev += [('whoosh', t0 - 0.05, 0.0, 0.5), ('chime', t0 + 1.2, -0.2, 0.7), ('whoosh', t0 + CHORE - 0.05, 0.0, 0.4), ('clink', t0 + CHORE + 0.45, 0.1, 1.2)]
    if month == 'FEB':
        for j in range(3): ev += [('scratch', t0 + 0.05 + j * 0.35, 0.3, 0.6)]
    if month == 'MAY': put(water(1.0, 0.5) * 0.5, t0 + 0.1, 1.0, 0.3)
    if month == 'JUL': ev += [('bark', t0 + 0.2, -0.1, 0.8), ('bark', t0 + 0.55, -0.1, 0.6), ('steps', t0 + 0.05, 0.1, 0.6, 6, 0.18)]
    if month == 'OCT': ev += [('rustle', t0 + 0.1, 0.2, 1.0), ('rustle', t0 + 0.6, 0.2, 0.9)]
ev += [('steps', 1.9, 0.6, 0.6, 4, 0.28)]
for (t0, *_r) in [(0.4,), (1.7,), (2.9,), (3.8,)]: ev += [('ding', t0 + 0.6, -0.3, 0.12)]
ev += [('whoosh', PAINT - 0.05, 0.0, 0.5), ('rustle', PAINT + 0.5, 0.0, 0.5), ('rustle', PAINT + 1.3, 0.0, 0.5),
       ('whoosh', BDAY - 0.05, 0.0, 0.5), ('creak', DOOR - 0.05, -0.6, 0.8), ('steps', DOOR + 0.15, -0.5, 0.6, 3, 0.2),
       ('chime', BDAY + 1.0, 0.0, 1.0), ('rustle', HUG + 0.3, 0.0, 0.7),
       ('whoosh', RIDE - 0.05, 0.0, 0.5), ('steps', RIDE + 0.2, 0.2, 0.5, 10, 0.2)]
for r in (0.4, 1.7, 3.2): ev += [('bell', STOP + r, 0.0, 1.0)]
foley(ev)

def motif(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    seq = seq or [(62, 1), (66, .5), (69, .5), (71, 1), (69, 1), (66, .5), (64, .5), (62, 2)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
# 1) the window – music box, a little wistful
section(0.2, HOOK_END, ['G', 'D', 'Em', 'C'], beat=0.55, arp_ch=1, arp_v=32, pad_v=16, pattern=(0, 2, 3, 2))
motif(0.4, 0.4, 56, ch=4, oct_=12)
motif(3.1, 0.38, 50, ch=4, oct_=12, seq=[(71, 1), (69, .5), (67, .5), (66, 2)])
# 2) the year of work – a pulse that grows each month (more voices, more velocity)
for i, (t0, *_r) in enumerate(MONT):
    cs = [['G', 'D'], ['Em', 'C'], ['G', 'D'], ['C', 'D']][i]
    section(t0, t0 + SEG, cs, beat=0.33, arp_ch=1 if i < 2 else 6, arp_v=34 + 4 * i, pad_v=18 + 4 * i, bass=i >= 1, strings=i >= 2, pattern=(0, 2, 1, 3, 2, 4, 3, 2))
    for j in range(int(SEG / 0.33)): put(tick(0.3) * (0.1 + 0.04 * i), t0 + j * 0.33, 1.0, 0.0)
    motif(t0 + 0.1, 0.3, 50 + 4 * i, ch=0, seq=[(62, 1), (66, .5), (69, .5), (71, 2)] if i < 3 else [(67, 1), (71, .5), (74, .5), (76, 2)])
# 3) November nights – hushed piano
section(PAINT, BDAY, ['Em', 'C', 'G', 'D'], beat=0.6, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
motif(PAINT + 0.4, 0.45, 44, ch=1, oct_=12, seq=[(71, 1), (69, 1), (67, 1), (66, 2)])
# 4) birthday – a held breath, then lift
chord(BDAY, 'C', DOOR - BDAY + 0.6, ch=2, v=30)
for k in range(8): nf(SEE - 0.6 + k * 0.12, 6, [55, 59, 62, 67][k % 4] + 12, 34 + k * 3, 0.4)
end = motif(BDAY + 1.1, 0.42, 66, ch=0, dbl=3)
section(BDAY + 1.0, RIDE, ['G', 'D', 'Em', 'C', 'G', 'D'], beat=0.5, arp_ch=6, arp_v=42, pad_v=30, bass=True, strings=True, pattern=(0, 2, 3, 2))
# 5) the ride – the motif in full
e2 = motif(RIDE + 0.1, 0.42, 72, ch=0, dbl=3)
e2 = motif(e2, 0.44, 72, ch=0, dbl=3, seq=[(67, 1), (71, .5), (74, .5), (76, 1), (74, 1), (71, .5), (69, .5), (67, 2)])
e3 = motif(e2, 0.45, 68, ch=0, dbl=3, seq=[(71, 1), (69, .5), (66, .5), (67, 2.5)])
section(RIDE, e3, ['G', 'D', 'Em', 'C', 'G', 'D', 'C', 'G'], beat=0.5, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([79, 83, 86, 91]): nf(e3 - 0.2 + j * 0.12, 4, n_, 46, 1.2)
if e3 < 30: chord(e3, 'G', 30 - e3, ch=2, v=28)
print('theme ends', round(e3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0)), 0.62)
