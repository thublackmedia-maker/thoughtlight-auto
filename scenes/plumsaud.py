import os; os.environ.setdefault('FT', '30')
from ascore import *
from plums import A_END, SEGS, NOBOX, LIDS_UP, DRIVE, HOME, TURN, LAD_UP, CLIMB, HAND, THESIS
# Original theme (own melody + chords, F major): a plain music-box/guitar "orchard" tune at dawn, a busy
# ticking pulse in the city, a hushed minor turn when no box comes, then the tune in full when the son climbs.
ev = [('room', 0, 0, 600)]
# --- dawn orchard 2016: birds, leaves, plums dropping into the box, marker on the lid
for j, tb in enumerate((0.4, 1.9, 3.6)): put(robin(0.5), tb, 1.0, 0.5 if j % 2 else -0.4)
put(cardinal_song(0.4), 2.6, 1.0, 0.6)
for j in range(3): ev += [('rustle', 0.3 + j * 1.1, 0.1, 0.4), ('thud', 1.0 + j * 1.1, -0.3, 0.35)]
for j in range(4): ev += [('scratch', 3.75 + j * 0.25, -0.2, 0.35)]
# --- the years
for (kind, t0, t1, yr) in SEGS:
    ev += [('whoosh', t0 - 0.08, 0.0, 0.5)]
    if kind == 'office':
        ev += [('thud', t0 + 0.33, 0.2, 0.7)]
        for j in range(int((t1 - t0) / 0.13)): put(key(0.35), t0 + 0.1 + j * 0.13, 1.0, -0.1)
        if yr == 2024:
            for j in range(3):   # the phone buzzes; he lets it ring
                n = int(0.32 * SR); tt_ = np.arange(n) / SR
                put(norm(np.sign(np.sin(2 * np.pi * 180 * tt_)) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * tt_))) * env(n, 0.01, 0.05) * 0.05, t0 + j * 0.4, 1.0, 0.4)
        ev += [('click', t1 - 0.45, -0.5, 0.6)]
    else:
        put(robin(0.4), t0 + 0.2, 1.0, 0.5)
        ev += [('rustle', t0 + 0.3, 0.1, 0.4), ('thud', t0 + 1.0, -0.3, 0.3), ('creak2', t0 + 0.5, 0.1, 0.5)]
# --- 2026 no box
ev += [('whoosh', NOBOX - 0.08, 0.0, 0.5), ('clock', NOBOX + 0.2, 0.4, 1.0, 3)]
for j in range(3): ev += [('rustle', LIDS_UP + j * 0.35, 0.0, 0.5)]
# --- drive
ev += [('whoosh', DRIVE - 0.08, 0.0, 0.5), ('bus', DRIVE, 0.0, 1.0)]
# --- home 2026
put(robin(0.45), HOME + 0.3, 1.0, -0.5); put(cardinal_song(0.4), HOME + 2.2, 1.0, 0.5)
for j in range(6): ev += [('step', HOME + 0.1 + j * 0.23, 0.5, 0.5)]
ev += [('creak2', LAD_UP + 0.1, 0.1, 0.6), ('thud', LAD_UP + 0.8, 0.2, 0.5)]
for j in range(3): ev += [('creak2', CLIMB + j * 0.18, 0.1, 0.4)]
for j in range(3): ev += [('thud', CLIMB + 1.0 + j * 0.6, -0.2, 0.3)]
for j in range(4): ev += [('scratch', HAND + 0.15 + j * 0.2, 0.1, 0.35)]
ev += [('chime', HAND + 0.9, 0.0, 0.8)]
put(robin(0.4), THESIS + 1.5, 1.0, 0.6)
foley(ev)

def tune(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    seq = seq or [(65, 1), (69, .5), (72, .5), (74, 1), (72, 1), (69, 1.5), (67, .5), (65, 2)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
ANS = [(69, 1), (67, .5), (65, .5), (67, 1), (62, 1), (65, 3)]
# 1) dawn 2016 – gentle, open
section(0.1, A_END, ['F', 'C', 'Dm', 'Bb'], beat=0.55, arp_ch=1, arp_v=40, pad_v=18, pattern=(0, 2, 3, 2))
e = tune(0.3, 0.3, 54, ch=4, oct_=12)
tune(e + 0.1, 0.32, 50, ch=4, oct_=12, seq=ANS)
# 2) the years – a city pulse that keeps going
section(A_END, NOBOX, ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Gm', 'C'], beat=0.32, arp_ch=1, arp_v=38, pad_v=20, bass=True, pattern=(0, 2, 1, 3, 2, 4, 3, 2))
for j in range(int((NOBOX - A_END) / 0.32)): put(tick(0.3) * 0.08, A_END + j * 0.32, 1.0, 0.0)
for (kind, t0, t1, yr) in SEGS:
    if kind == 'orchard': tune(t0 + 0.1, 0.24, 46, ch=4, oct_=12, seq=[(65, 1), (69, .5), (72, .5), (74, 2)])
# 3) no box – the pulse stops, sparse minor piano
section(NOBOX, DRIVE, ['Dm', 'Bb', 'Gm', 'A'], beat=0.7, arp_ch=6, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
tune(LIDS_UP, 0.5, 38, ch=6, oct_=12, seq=[(69, 1), (67, 1), (65, 2), (64, 2)])
# 4) the drive – a slow lift
section(DRIVE, HOME, ['Bb', 'C'], beat=0.4, arp_ch=6, arp_v=36, pad_v=24, strings=True, pattern=(0, 2, 3, 2))
# 5) home – soft, then the tune in full when he climbs
section(HOME, CLIMB, ['F', 'Dm', 'Bb', 'C'], beat=0.6, arp_ch=6, arp_v=32, pad_v=20, pattern=(0, 2, 3, 2))
tune(HOME + 0.4, 0.5, 40, ch=6, oct_=12, seq=[(72, 1), (69, 1), (67, 1), (65, 3)])
e2 = tune(CLIMB + 0.05, 0.33, 64, ch=0, dbl=3)
e2 = tune(e2, 0.34, 66, ch=0, dbl=3, seq=[(65, 1), (69, .5), (72, .5), (77, 1), (76, 1), (74, 1.5), (72, .5), (74, 1)])
e3 = tune(e2, 0.34, 64, ch=0, dbl=3, seq=ANS)
section(CLIMB, e3, ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb', 'F'], beat=0.5, arp_ch=6, arp_v=46, pad_v=32, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([77, 81, 84, 89]): nf(e3 - 0.2 + j * 0.12, 4, n_, 44, 1.2)
if e3 < 30: chord(e3, 'F', 30 - e3, ch=2, v=30)
print('theme ends', round(e3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0, arp=24)), 0.6)
