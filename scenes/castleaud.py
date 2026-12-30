import os; os.environ.setdefault('FT', '30')
from ascore import *
from castle import EXIT, IDEA, NIGHTS, NSEG, MORN, DOOR_M, SEE, RUN, INSIDE, WAKE, HUG, JUMP, THESIS
# Original theme (own melody + chords): a small music-box "castle" motif in G, a tip-toe night pulse that
# grows with every night of building, a held breath at her door, then the motif in full warmth.
ev = [('room', 0, 0, 300)]
for j in range(5): ev += [('scratch', 0.6 + j * 0.42, -0.3, 0.35)]          # her crayon
ev += [('coin', 2.7, 0.4, 0.8), ('coin', 2.85, 0.4, 0.6), ('steps', EXIT + 0.05, -0.5, 0.5, 4, 0.22), ('door', EXIT + 0.85, -0.7, 0.6),
       ('chime', IDEA, 0.3, 0.9)]
for i, (t0, _) in enumerate(NIGHTS):
    ev += [('whoosh', t0 - 0.05, 0.0, 0.5), ('clock', t0 + 0.3, 0.5, 0.8, 2)]
    if i == 0: ev += [('scratch', t0 + 0.4, -0.2, 0.6), ('scratch', t0 + 1.1, -0.2, 0.6), ('rustle', t0 + 1.6, 0.2, 0.8)]
    if i == 1: ev += [('rustle', t0 + 0.4, 0.0, 0.8), ('tick', t0 + 1.0, -0.2, 1.0), ('rustle', t0 + 1.5, 0.2, 0.7)]
    if i == 2:
        for j in range(4): ev += [('scratch', t0 + 0.3 + j * 0.35, -0.2, 0.4)]
    if i == 3: ev += [('rustle', t0 + 0.6, -0.2, 0.6), ('click', t0 + 1.4, -0.2, 0.8)]
ev += [('whoosh', MORN - 0.05, 0.0, 0.6), ('creak', DOOR_M - 0.05, -0.7, 0.8), ('steps', DOOR_M + 0.3, -0.6, 0.4, 4, 0.22),
       ('chime', SEE, 0.0, 1.1), ('steps', RUN, -0.2, 0.5, 4, 0.14), ('rustle', INSIDE, 0.0, 0.7), ('rustle', HUG + 0.4, 0.3, 0.8),
       ('whoosh', JUMP - 0.1, 0.0, 0.7), ('chime', JUMP + 0.1, 0.0, 0.7)]
foley(ev)

def motif(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    seq = seq or [(67, 1), (71, .5), (74, .5), (72, 1), (71, .5), (69, .5), (67, 2)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
# 1) hook – music box, a little wistful
section(0.2, 4.4, ['G', 'Em', 'C', 'D'], beat=0.55, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
motif(0.3, 0.42, 54, ch=4, oct_=12)
motif(2.6, 0.4, 48, ch=4, oct_=12, seq=[(69, 1), (67, .5), (66, .5), (64, 2)])
# 2) the idea
section(4.4, NIGHTS[0][0], ['C', 'D'], beat=0.5, arp_ch=1, arp_v=34, pad_v=20, pattern=(0, 2, 3, 2))
for k in range(6): nf(IDEA + k * 0.1, 4, [79, 83, 86, 91, 86, 91][k], 44, 0.4)
# 3) the nights – tip-toe pizzicato pulse, growing each night
for i, (t0, _) in enumerate(NIGHTS):
    cs = [['G', 'D'], ['Em', 'C'], ['G', 'D'], ['C', 'D']][i]
    section(t0, t0 + NSEG, cs, beat=0.3, arp_ch=7, arp_v=40 + 4 * i, pad_v=16 + 4 * i, bass=i >= 1, strings=i >= 2, pattern=(0, 2, 1, 3))
    motif(t0 + 0.15, 0.28, 44 + 5 * i, ch=4, oct_=12, seq=[(67, 1), (71, .5), (74, .5), (76, 2)] if i < 3 else [(74, 1), (72, .5), (71, .5), (69, 2)])
# 4) morning – held breath, then lift
chord(MORN, 'C', SEE - MORN, ch=2, v=26)
for k in range(8): nf(SEE - 0.5 + k * 0.1, 6, [55, 59, 62, 67][k % 4] + 12, 34 + k * 3, 0.4)
section(SEE, RUN, ['G', 'D'], beat=0.5, arp_ch=6, arp_v=38, pad_v=28, strings=True, pattern=(0, 2, 3, 2))
e = motif(RUN, 0.4, 68, ch=0, dbl=3)
e = motif(e, 0.42, 70, ch=0, dbl=3, seq=[(71, 1), (74, .5), (76, .5), (79, 1.5), (76, .5), (74, 2)])
section(RUN, JUMP, ['G', 'Em', 'C', 'D', 'G', 'C', 'D', 'G'], beat=0.5, arp_ch=6, arp_v=46, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
# 5) 2046 + thesis – the music box motif again, then the full theme to close
motif(JUMP + 0.2, 0.42, 52, ch=4, oct_=12)
section(JUMP, THESIS, ['C', 'D'], beat=0.55, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
e3 = motif(THESIS + 0.1, 0.5, 66, ch=0, dbl=3, seq=[(67, 1), (71, .5), (74, .5), (72, 1), (71, .5), (69, .5), (67, 3)])
section(THESIS, 30.0, ['C', 'D', 'Em', 'G'], beat=0.55, arp_ch=6, arp_v=42, pad_v=32, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
for j, n_ in enumerate([79, 83, 86, 91]): nf(e3 - 0.2 + j * 0.12, 4, n_, 44, 1.2)
print('theme ends', round(e3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0, extra={7: 45})), 0.62)
