import os; os.environ.setdefault('FT', '30')
from ascore import *
from lucky import HOOK_END, DAWN, MONT, MSEG, OLD, STOP, PICK, HOLD, DAU, KID_RUN, KID_FIND, DAU_WALK, HUG, THESIS
# Original theme (own melody + chords, C major): a little nylon-guitar "beach" motif, hushed piano for the
# dawn secrets, a growing pulse through the years, sparse piano for 2026, then the motif in full warmth.
# ---- foley: the sea is always there
for j in range(12):
    put(water(3.6, 1.0) * (0.55 + 0.25 * (j % 2)), j * 2.55, 1.0, -0.4 if j % 2 else 0.4)
ev = [('room', 0, 0, 700)]
# hook: digging, the find
for j in range(5): ev += [('scratch', 0.3 + j * 0.33, -0.2, 0.45)]
ev += [('chime', 2.0, -0.2, 0.9), ('rustle', 2.1, -0.2, 0.5)]
# dawn: soft steps in sand, digging, the stone goes in
ev += [('whoosh', DAWN - 0.08, 0.0, 0.6)]
for j in range(5): ev += [('rustle', DAWN + 0.1 + j * 0.3, -0.3, 0.35)]
for j in range(4): ev += [('scratch', DAWN + 1.6 + j * 0.28, 0.0, 0.4)]
ev += [('thud', DAWN + 2.5, 0.0, 0.5), ('chime', DAWN + 2.6, 0.0, 0.5)]
# the years
for (t0, year, kind, u) in MONT:
    ev += [('whoosh', t0 - 0.08, 0.0, 0.5)]
    if year != '2015':
        ev += [('scratch', t0 + 0.05, -0.2, 0.4), ('chime', t0 + 0.55, -0.2, 0.8)]
        if kind == 'coin': ev += [('coin', t0 + 0.6, -0.2, 0.8)]
    else:
        ev += [('rustle', t0 + 0.7, 0.0, 0.6)]
# 2026
ev += [('whoosh', OLD - 0.08, 0.0, 0.6)]
for j in range(6): ev += [('rustle', OLD + 0.2 + j * 0.33, -0.3, 0.3), ('tap', OLD + 0.36 + j * 0.33, -0.3, 0.5)]
ev += [('chime', STOP + 0.05, 0.0, 0.6), ('rustle', PICK + 0.4, 0.0, 0.5), ('chime', HOLD, 0.0, 1.0)]
for j in range(5): ev += [('rustle', KID_RUN + j * 0.22, 0.4, 0.3)]
for j in range(3): ev += [('scratch', KID_RUN + 1.3 + j * 0.25, 0.3, 0.35)]
ev += [('chime', KID_FIND, 0.3, 0.8)]
for j in range(4): ev += [('rustle', DAU_WALK + 0.1 + j * 0.25, 0.3, 0.3)]
ev += [('rustle', HUG + 0.4, 0.0, 0.7)]
foley([e for e in ev if e[0] != 'tap'])
for e in ev:
    if e[0] == 'tap': put(tap(0.6), e[1], 1.0, e[2])
for tg in (0.8, 6.8, 16.6, 26.0):     # gulls far away
    put(whistle(1900, 1300, 0.22, 0.05), tg, 1.0, 0.5); put(whistle(1800, 1250, 0.2, 0.04), tg + 0.3, 1.0, 0.5)

def motif(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    seq = seq or [(64, 1), (67, .5), (69, .5), (72, 1), (69, .5), (67, .5), (64, 1), (62, 1)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
ANS = [(64, 1), (62, .5), (60, .5), (62, 1), (60, 2)]
# 1) summer 1998 – light, playful
section(0.1, HOOK_END, ['C', 'G', 'Am', 'F'], beat=0.5, arp_ch=1, arp_v=42, pad_v=16, pattern=(0, 2, 3, 2))
e = motif(0.3, 0.32, 58, ch=4, oct_=12)
motif(e + 0.1, 0.34, 54, ch=4, oct_=12, seq=ANS)
# 2) dawn – hushed piano, the secret
section(DAWN, MONT[0][0], ['Am', 'F', 'C', 'G'], beat=0.55, arp_ch=6, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
motif(DAWN + 0.5, 0.42, 40, ch=6, oct_=12, seq=[(72, 1), (71, 1), (69, 1), (67, 2), (64, 2)])
# 3) the years – a pulse that grows
for i, (t0, *_r) in enumerate(MONT):
    cs = [['C', 'G'], ['Am', 'F'], ['F', 'G']][i]
    section(t0, t0 + MSEG, cs, beat=0.33, arp_ch=1, arp_v=38 + 4 * i, pad_v=18 + 4 * i, bass=True, strings=i >= 1, pattern=(0, 2, 1, 3, 2, 4, 3, 2))
    for j in range(int(MSEG / 0.33)): put(tick(0.3) * (0.08 + 0.03 * i), t0 + j * 0.33, 1.0, 0.0)
    motif(t0 + 0.1, 0.27, 50 + 4 * i, ch=0, seq=[(64, 1), (67, .5), (69, .5), (72, 2)] if i < 2 else [(72, 1), (71, .5), (69, .5), (67, 2)])
# 4) 2026 – alone, sparse
section(OLD, DAU, ['Am', 'F', 'C', 'G', 'F'], beat=0.7, arp_ch=6, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
motif(OLD + 0.4, 0.5, 40, ch=6, oct_=12, seq=[(69, 1), (67, 1), (64, 2), (62, 2)])
chord(STOP, 'F', HOLD - STOP, ch=2, v=26)
for k in range(8): nf(HOLD - 0.5 + k * 0.1, 4, [60, 64, 67, 72][k % 4] + 12, 32 + k * 3, 0.5)
# 5) she knew – the motif in full
e2 = motif(DAU + 0.1, 0.36, 66, ch=0, dbl=3)
e2 = motif(e2, 0.38, 68, ch=0, dbl=3, seq=[(65, 1), (69, .5), (72, .5), (74, 1), (72, .5), (69, .5), (67, 2)])
e3 = motif(e2 + 0.1, 0.4, 70, ch=0, dbl=3)
e3 = motif(e3, 0.42, 66, ch=0, dbl=3, seq=ANS)
section(DAU, e3, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.5, arp_ch=6, arp_v=46, pad_v=32, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(e3 - 0.2 + j * 0.12, 4, n_, 44, 1.2)
if e3 < 30: chord(e3, 'C', 30 - e3, ch=2, v=30)
print('theme ends', round(e3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0, arp=24)), 0.6)
