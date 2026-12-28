import os; os.environ.setdefault('FT', '30')
from ascore import *
from goodmorning import A_END, B1, B2, B3, C0, D0, E0, GIVE, TAKE, OPEN, BURST, BUZZ, THESIS, ARR, SRC
# Original theme (own melody + chords, C major): a five-note "good morning" motif that the phone
# seems to sing each morning; thin and busy through the college years, hushed at night, then in full
# when the book opens, and once more – softly – when the text goes back to Dad.

def buzz(t, pan=0.0, w=1.0):
    for j in range(2):
        n = int(0.26 * SR); tt_ = np.arange(n) / SR
        put(norm(np.sign(np.sin(2 * np.pi * 170 * tt_)) * (0.5 + 0.5 * np.sin(2 * np.pi * 26 * tt_))) * env(n, 0.01, 0.05) * 0.045 * w, t + j * 0.34, 1.0, pan)

ev = [('room', 0, 0, 500)]
# --- hook
buzz(0.55, 0.0); ev += [('ding', 0.9, 0.0, 0.5), ('rustle', 2.3, 0.2, 0.6), ('whoosh', 3.2, 0.3, 0.6), ('rustle', 3.5, 0.2, 0.4)]
# --- montage: buzz + ding each morning, soft pops as the texts stack up
for t0, dl in ((B1, 0.3), (B2, 0.3), (B3, 0.85)):
    ev += [('whoosh', t0 - 0.08, 0.0, 0.45)]
    buzz(t0 + dl, -0.1); ev += [('ding', t0 + dl + 0.12, 0.0, 0.45)]
for i, a in enumerate(ARR):
    if a is not None and SRC[i] is not None: ev += [('click', a, 0.4, 0.25)]
put(page(0.5), B1 + 1.3, 1.0, -0.3)
# rain against the window in 2021
n = int((B3 - B2) * SR); rain = norm(hp(rng.standard_normal(n), 2500)) * np.minimum(1, np.arange(n) / (0.3 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.3 * SR)) * 0.035
put(rain, B2, 1.0, -0.4)
ev += [('rustle', B2 + 1.3, 0.1, 0.5)]
ev += [('rustle', B3 + 1.2, 0.1, 0.5)]
# --- 2023 night: pages and little sparkles as the texts pour into the book
ev += [('whoosh', C0 - 0.08, 0.0, 0.45), ('clock', C0 + 0.2, 0.4, 0.8, 2)]
for j in range(8): ev += [('click', 13.45 + j * 0.18, 0.2, 0.2)]
for j in range(4): put(page(0.35), 13.6 + j * 0.35, 1.0, -0.2)
ev += [('rustle', 15.0, 0.0, 0.5)]
# --- graduation day
ev += [('whoosh', D0 - 0.08, 0.0, 0.45), ('creak', D0 + 0.0, -0.6, 0.8), ('steps', D0 + 0.15, -0.4, 0.8, 5, 0.24)]
ev += [('rustle', GIVE + 0.1, 0.0, 0.5), ('thud', TAKE + 0.35, 0.1, 0.4)]
put(page(0.8), OPEN, 1.0, 0.1)
ev += [('whoosh', BURST - 0.05, 0.0, 1.0), ('chime', BURST, 0.0, 1.0), ('rustle', BURST + 0.1, 0.1, 0.8)]
for j in range(10): ev += [('click', BURST + 0.05 + j * 0.08, (j % 3 - 1) * 0.5, 0.2)]
# --- next morning
ev += [('whoosh', E0 - 0.08, 0.0, 0.45)]
buzz(BUZZ, 0.1); ev += [('ding', BUZZ + 0.15, 0.1, 0.55), ('rustle', BUZZ + 0.6, 0.1, 0.4)]
put(robin(0.35), E0 + 0.3, 1.0, 0.6); put(robin(0.3), BUZZ + 2.0, 1.0, -0.5)
foley(ev)

MOTIF = [(67, 1), (72, 1), (76, 1), (74, 1), (72, 2)]          # "good mor-ning, kid-do"
ANS = [(69, 1), (72, 1), (74, 1.5), (72, .5), (71, 1), (67, 1), (72, 2)]
def tune(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    t = t0
    for n_, b in (seq or MOTIF):
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
# 1) hook – soft morning piano, the motif on the celesta when the text appears
section(0.1, A_END, ['C', 'G', 'Am', 'F'], beat=0.6, arp_ch=1, arp_v=36, pad_v=16, pattern=(0, 2, 3, 2))
tune(0.95, 0.26, 52, ch=4, oct_=12)
# 2) the years – a light running pulse; the motif on each morning
section(A_END, B3, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G'], beat=0.32, arp_ch=1, arp_v=38, pad_v=20, bass=True, pattern=(0, 2, 1, 3, 2, 4, 3, 2))
tune(B1 + 0.45, 0.2, 46, ch=4, oct_=12)
tune(B2 + 0.45, 0.2, 46, ch=4, oct_=12)
# 2022 – the pulse falls away, minor
section(B3, C0, ['Am', 'F', 'C', 'G'], beat=0.6, arp_ch=6, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
tune(B3 + 1.0, 0.3, 44, ch=4, oct_=12, seq=[(69, 1), (72, 1), (76, 1), (74, 1), (72, 2)])
# 3) 2023 night – hushed, the motif slowly as the book fills
section(C0, D0, ['F', 'C', 'Dm', 'G'], beat=0.55, arp_ch=6, arp_v=30, pad_v=18, strings=True, pattern=(0, 2, 3, 2))
tune(C0 + 0.5, 0.36, 40, ch=4, oct_=12)
# 4) graduation day – warm build, then everything when the book opens
section(D0, OPEN, ['C', 'Am', 'F', 'G'], beat=0.5, arp_ch=6, arp_v=36, pad_v=24, pattern=(0, 2, 3, 2))
tune(D0 + 0.6, 0.4, 42, ch=6, oct_=12, seq=[(72, 1), (71, 1), (69, 1), (67, 3)])
for k in range(6): nf(OPEN + k * 0.06, 4, [72, 76, 79, 84, 88, 91][k], 40 + k * 3, 0.6)
e = tune(BURST + 0.05, 0.34, 64, ch=0, dbl=3)
e = tune(e, 0.34, 64, ch=0, dbl=3, seq=ANS)
section(BURST, E0, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.5, arp_ch=6, arp_v=46, pad_v=32, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
# 5) the next morning – the motif once more, softly, in his phone, then home
section(E0, THESIS, ['F', 'C'], beat=0.6, arp_ch=1, arp_v=30, pad_v=18, pattern=(0, 2, 3, 2))
tune(BUZZ + 0.2, 0.3, 54, ch=4, oct_=12)
e2 = tune(THESIS + 0.1, 0.42, 58, ch=0, dbl=3, seq=[(67, 1), (72, 1), (76, 1), (74, 1), (79, 1.5), (76, .5), (72, 2.5)])
section(THESIS, 29.6, ['F', 'G', 'Am', 'F', 'G', 'C'], beat=0.55, arp_ch=6, arp_v=40, pad_v=28, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(min(e2, 28.6) + j * 0.12, 4, n_, 40, 1.2)
print('theme ends', round(e2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=10, arp=0)), 0.6)
