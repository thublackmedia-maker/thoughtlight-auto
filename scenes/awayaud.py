import os; os.environ.setdefault('FT', '30')
from ascore import *
CH['Bm'] = (35, [50, 54, 59])
from away import YEARS, CUT, SEE, DROP, RUN0, HUG
# Original score (own melody + chords), D major. Music box for the far-apart years,
# a held breath at the gate, full strings + choir for the hug.
def phrase(t0, notes, ch=0, v=60, beat=0.5, dbl=None):
    t = t0
    for (n_, b) in notes:
        if n_: nf(t, ch, n_, v, b * beat * 0.95)
        if n_ and dbl is not None: nf(t, dbl, n_ - 12, v - 10, b * beat * 0.95)
        t += b * beat
    return t
# little "birthday" motif, own (not the copyrighted birthday song)
BDAY = [(74, .5), (76, .5), (78, 1), (76, .5), (74, .5), (71, 1)]
P_SAD = [(78, 1), (76, 1), (74, 1), (73, 1), (71, 2)]
P_HUG = [(74, 1), (78, 1), (81, 2), (83, 1), (81, 1), (78, 2), (76, 1), (78, 1), (74, 4)]
P_END = [(81, 1), (78, 1), (76, 1), (74, 1), (76, 2), (74, 4)]
ev = [('room', 0, 0, 350)]
ev += [('rustle', 0.4, -0.2, 0.6), ('steps', 1.25, 0.2, 0.7, 4, 0.28), ('door', 2.35, 0.6, 0.9), ('whoosh', 2.3, 0.4, 1.0)]
for (y0, _, _) in YEARS:
    ev += [('ding', y0 + 0.12, -0.1, 0.5), ('coin', y0 + 1.95, 0.4, 1.0), ('chime', y0 + 1.72, -0.3, 0.6)]
ev += [('rustle', 13.0, 0.3, 0.7), ('whoosh', 14.0, 0.3, 1.0)]
ev += [('steps', CUT + 1.0, 0.3, 0.5, 6, 0.36), ('thud', DROP + 0.33, 0.2, 1.0), ('steps', RUN0, 0.0, 0.9, 6, 0.16), ('rustle', HUG, 0.0, 1.0),
       ('chime', 22.4, 0.0, 1.0)]
foley(ev)
# 1) goodbye: sparse piano
section(0.0, 3.4, ['Bm', 'G'], beat=0.8, arp_ch=1, arp_v=36, pad_v=18, pattern=(0, 2, 3, 2))
phrase(0.3, P_SAD, ch=0, v=54, beat=0.5)
# 2) the four years: music box birthday motif each year over a gentle loop
for i, (y0, _, _) in enumerate(YEARS):
    section(y0, y0 + 2.6, ['D', 'A', 'Bm', 'G'][i % 4:] + ['D', 'A', 'Bm', 'G'][:i % 4], beat=0.65, arp_ch=1, arp_v=38 + 2 * i, pad_v=20 + 2 * i, pattern=(0, 2, 3, 2))
    phrase(y0 + 0.2, BDAY, ch=4, v=48, beat=0.32)
# 3) year four, "shh": tiptoe celesta
section(13.0, CUT + 0.2, ['G', 'A'], beat=0.5, arp_ch=6, arp_v=40, pad_v=22, pattern=(0, 2, 3, 2))
for k in range(5): nf(13.1 + k * 0.38, 4, [81, 83, 85, 86, 88][k], 44, 0.3)
# 4) school afternoon: light, then the held breath when he sees her
section(CUT + 0.2, SEE, ['D', 'G', 'D', 'A'], beat=0.55, arp_ch=1, arp_v=40, pad_v=22, pattern=(0, 2, 3, 2))
chord(SEE, 'G', 0.9, ch=2, v=36); chord(SEE + 0.9, 'A', HUG - SEE - 0.9, ch=2, v=46)
for k in range(10): nf(RUN0 + k * 0.1, 6, [57, 61, 64, 69][k % 4] + 12, 36 + k * 3, 0.35)
# 5) the hug: full strings, choir, own melody
section(HUG, 25.0, ['D', 'Bm', 'G', 'A'], beat=0.6, arp_ch=6, arp_v=50, pad_v=38, strings=True, bass=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
phrase(HUG + 0.1, P_HUG, ch=0, v=66, beat=0.4, dbl=1)
# 6) thesis: resolve on D
section(25.0, 30.0, ['G', 'A', 'D'], beat=0.6, arp_ch=6, arp_v=48, pad_v=38, strings=True, bass=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
phrase(25.2, P_END, ch=0, v=62, beat=0.55, dbl=1)
for j, n_ in enumerate([74, 78, 81, 86]): nf(28.4 + j * 0.12, 4, n_, 46, 1.0)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
