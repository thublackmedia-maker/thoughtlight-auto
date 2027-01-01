import os; os.environ.setdefault('FT', '30')
from ascore import *
from voice import S_B, ERAS, S_C, S_D, S_E, PRESS, GHOST, TURN, HUG, THESIS
# Original score (own melody + chords). "Her voice" is a short music-box motif that plays every time
# the message plays; in 2026 it breaks off, and at Christmas it returns in full.
VOICE = [(67, 1), (72, 1), (71, 1), (69, 1), (67, 2)]
ANSWER = [(64, 1), (65, 1), (67, 1), (72, 1), (71, 2)]

def play(seq, t0, ch, v, beat=0.16, oct_=0, dbl=None):
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.95 + 0.1)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 10, b * beat * 0.95)
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
ev += [('click', 0.55, -0.1, 1.0), ('click', 2.25, -0.1, 0.8), ('steps', 1.9, 0.2, 0.4, 2, 0.3)]
for t0, _, _ in ERAS: ev += [('click', t0 + 0.2, -0.1, 0.9)]
ev += [('clock', S_C + 0.2, -0.4, 1.0, 6), ('click', S_C + 0.9, -0.1, 1.0), ('tick', S_C + 1.0, -0.1, 0.8), ('click', S_C + 2.2, -0.1, 1.0), ('tick', S_C + 2.3, -0.1, 0.6),
       ('creak', S_C + 3.4, -0.7, 0.6)]
ev += [('tick', S_D + 0.3, 0.2, 0.5), ('rustle', S_D + 1.0, -0.2, 0.5), ('rustle', S_D + 2.4, -0.2, 0.5)]
ev += [('rustle', S_E + 0.6, -0.1, 0.8), ('rustle', S_E + 1.6, 0.0, 0.6), ('whoosh', PRESS - 0.05, 0.0, 1.0), ('chime', PRESS + 0.05, 0.0, 1.0),
       ('chime', GHOST + 0.4, 0.4, 0.7), ('rustle', HUG + 0.1, 0.0, 1.0)]
foley(ev)

# 1) 1978 dawn + the decades: warm, moving; the voice motif at every press
section(0.2, S_C, ['C', 'Am', 'F', 'G', 'C', 'Am', 'F', 'G'], beat=0.56, arp_ch=1, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
play(VOICE, 0.7, 4, 60, oct_=12)
for t0, _, _ in ERAS: play(VOICE, t0 + 0.3, 4, 58, oct_=12)
# 2) 2026: sparse minor piano; the motif tries and stops after two notes
section(S_C, S_D, ['Am', 'F', 'Dm', 'Em'], beat=0.8, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
play(VOICE[:2], S_C + 1.0, 4, 44, oct_=12, beat=0.3)
play([(64, 2), (62, 2), (60, 3), (59, 4)], S_C + 3.0, 0, 44, beat=0.42)
# 3) the night desk: hopeful build, motif appears slowly as the voice is rescued
section(S_D, S_E, ['F', 'G', 'Em', 'Am', 'F', 'G'], beat=0.56, arp_ch=6, arp_v=36, pad_v=22, pattern=(0, 2, 3, 2))
play(VOICE, S_D + 2.2, 4, 50, oct_=12, beat=0.3)
# 4) Christmas: held, quiet – then the press
chord(S_E, 'F', 1.4, ch=2, v=28); chord(S_E + 1.4, 'Dm', 1.2, ch=2, v=30); chord(S_E + 2.6, 'G', PRESS - S_E - 2.6, ch=2, v=36)
for k in range(6): nf(S_E + 1.2 + k * 0.22, 6, [55, 59, 62, 67][k % 4] + 12, 30 + k * 3, 0.5)
play(VOICE, PRESS + 0.1, 4, 66, oct_=12, beat=0.2)
t1 = play(VOICE + ANSWER + [(72, 4)], GHOST + 0.6, 0, 66, beat=0.36, dbl=3)
section(PRESS, 29.2, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.64, arp_ch=6, arp_v=48, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 46, 1.0)
print('theme ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
