import os; os.environ.setdefault('FT', '30')
from ascore import *
from hands import CUT_B, ENTER, SIGN1, CRACK1, CUT_C, TURN, SIGN0, SHATTER, SINGS, SIGNBACK, THESIS, NOTE_T
# Own music: an original concert "slow song" melody and chords (no existing song).
# What Dad hears is muffled (low-passed) while he is inside the glass; when it shatters the song opens up.
SONG = [(67, 1), (72, 1), (71, 1), (72, 1), (74, 2), (72, 2), (69, 1), (67, 1), (65, 1), (67, 1), (64, 4),
        (67, 1), (72, 1), (71, 1), (72, 1), (76, 2), (74, 2), (72, 1), (74, 1), (76, 1), (74, 1), (72, 4)]
SONG_CH = ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C']
UP = [(72, 1), (72, .5), (74, .5), (76, 1), (76, 1), (79, 1), (76, .5), (74, .5), (72, 2), (69, 1), (72, 1), (74, 1), (76, 1), (74, 2), (72, 2)]

def play(seq, t0, ch, v, beat, cut=None, oct_=0):
    t = t0
    for (n_, b) in seq:
        if n_ and (cut is None or t < cut):
            nf(t, ch, n_ + oct_, v, min(b * beat * 0.92, (cut - t) if cut else 99))
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
ev += [('whoosh', CUT_B - 0.1, 0.0, 0.6), ('creak', ENTER - 0.5, 0.7, 0.8), ('steps', ENTER, 0.6, 0.8, 5, 0.28), ('door', ENTER + 1.5, 0.8, 0.6),
       ('chime', SIGN1 + 0.1, -0.3, 0.6), ('clink', CRACK1, 0.3, 1.0), ('thud', CRACK1 + 0.45, 0.3, 0.8)]
ev += [('whoosh', CUT_C - 0.1, 0.0, 0.6), ('rustle', TURN, -0.2, 0.6)]
ev += [('clink', t0 + 0.65, 0.2, 0.55) for t0 in NOTE_T if t0 < SHATTER - 0.9]
ev += [('whoosh', SHATTER - 0.15, 0.0, 1.6), ('chime', SHATTER, 0.0, 1.2)] + [('clink', SHATTER + k * 0.06, (-1) ** k * 0.5, 1.3 - k * 0.08) for k in range(10)]
ev += [('rustle', SIGNBACK, 0.2, 0.6), ('chime', SIGNBACK + 0.1, 0.2, 0.7)]
foley(ev)

# 1) the concert: upbeat chorus (voice + piano + bass + light drums) – heard through glass after 2 s
B = 0.4
play(UP, 0.0, 0, 70, B); play(UP, 0.0, 3, 50, B, oct_=-12)
for i, c in enumerate(['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'G']):
    a = i * 0.75
    if a > CUT_B - 0.2: break
    section(a, a + 0.75, [c], beat=0.375, arp_ch=1, arp_v=48, pad_v=30, bass=True, strings=True, pattern=(0, 2, 3, 2))
for k in range(int((CUT_B - 0.3) / 0.375)):
    tk = k * 0.375
    nf(tk, 9, 36 if k % 2 == 0 else 38, 70 if k % 2 == 0 else 58, 0.1)
    nf(tk + 0.19, 9, 42, 36, 0.05)
# 2) 2014 kitchen: lone piano, gentle
section(CUT_B, CUT_C, ['Am', 'F', 'C', 'G', 'F', 'G'], beat=0.62, arp_ch=1, arp_v=38, pad_v=18, pattern=(0, 2, 3, 2))
for j, n_ in enumerate([76, 79, 84]): nf(SIGN1 + 0.3 + j * 0.25, 4, n_, 46, 0.8)
# 3) tonight: the slow song starts (still muffled for him)
bt = 0.5
song0 = CUT_C + 0.3
t_end = play(SONG, song0, 0, 60, bt)
play(SONG, song0, 3, 40, bt, oct_=-12)
for i in range(int((30 - song0) / (4 * bt)) + 1):
    a = song0 + i * 4 * bt
    c = SONG_CH[i % len(SONG_CH)]
    full = a >= SHATTER - 0.1
    section(a, a + 4 * bt, [c], beat=bt, arp_ch=6 if full else 1, arp_v=50 if full else 34, pad_v=38 if full else 22,
            bass=full, strings=full, choir=full and a > SINGS, pattern=(0, 2, 3, 2))
# each golden note that reaches him: a celesta ping (clear – it gets through)
for t0 in NOTE_T:
    if t0 < SHATTER - 0.9: nf(t0 + 0.65, 4, [84, 88, 91, 86][NOTE_T.index(t0) % 4], 52, 0.6)
for j, n_ in enumerate([72, 76, 79, 84, 88, 91, 96]): nf(SHATTER + 0.05 + j * 0.07, 4, n_, 60, 1.0)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.0 + j * 0.1, 4, n_, 40, 0.9)
print('song ends', round(t_end, 2))

score = render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=53, arp=0))
# what Dad hears: muffled while he is under the glass
tt = np.arange(len(score)) / SR
m = np.clip((tt - 1.8) / 0.6, 0, 1) * (1 - np.clip((tt - 5.6) / 0.4, 0, 1))
m = np.maximum(m, 0.75 * np.clip((tt - (CUT_C + 0.2)) / 0.5, 0, 1) * (1 - np.clip((tt - (SHATTER - 0.1)) / 0.15, 0, 1)))
muf = np.stack([lp(score[:, 0], 320), lp(score[:, 1], 320)], 1) * 2.2
score = score * (1 - m[:, None]) + muf * m[:, None]
finish(score, 0.62)
