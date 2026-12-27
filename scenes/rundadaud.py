import os; os.environ.setdefault('FT', '30')
from ascore import *
from rundad import S_RUN, PASS, PDUR, S_SCALE, NEEDLE, JUMP, S_BEDS, S_END
# Own chords and melody (no borrowed tunes).
ev = [('room', 0, 0, 300), ('clock', 0.6, 0.4, 1.0, 6)]
for c in [S_RUN, PASS[1][0], PASS[2][0], S_SCALE, S_BEDS, S_END]: ev.append(('whoosh', c - 0.12, 0.0, 0.8))
ev += [('click', NEEDLE[0] + 0.05, -0.3, 1.0), ('ding', NEEDLE[1], -0.3, 0.9), ('chime', JUMP + 0.05, 0.0, 1.1), ('rustle', S_BEDS + 0.6, 0.0, 0.8)]
foley(ev)
# running footsteps on pavement, panned with the runner
for (t0, *_r) in PASS:
    k = 0.0
    while k < PDUR - 0.1:
        put(footstep('concrete', 0.16), t0 + k, 1.0, (-0.8 + 1.6 * k / PDUR)); k += 0.315
k = 0.2
while k < 4.6:
    put(footstep('concrete', 0.1), S_END + k, 1.0, -0.2); k += 0.39
    put(footstep('concrete', 0.07), S_END + k - 0.18, 1.0, 0.2)

# A: the news – sparse minor piano
section(0.1, S_RUN, ['Am', 'F', 'C', 'G'], beat=0.875, arp_ch=1, arp_v=40, pad_v=20, pattern=(0, 2, 3, 2))
melody([(0.6, 76, 1.2), (2.4, 74, 0.8), (3.2, 72, 1.2), (5.0, 71, 0.8), (5.8, 72, 1.0)], ch=0, v=50)
# B: 5 AM runs – pulse grows each pass
for i, (t0, *_r) in enumerate(PASS):
    section(t0, t0 + PDUR, ['C', 'G', 'Am', 'F'], beat=0.33, arp_ch=6, arp_v=40 + i * 6, pad_v=22 + i * 5, bass=True, strings=(i == 2), pattern=(0, 2, 3, 4, 3, 2))
    for j, n_ in enumerate([76, 79, 81, 79]): nf(t0 + j * PDUR / 4, 0, n_ - (0 if i < 2 else -2), 46 + i * 5, PDUR / 4 * 0.9)
# C: the scale – held tension, then release
chord(S_SCALE, 'Dm', NEEDLE[0] - S_SCALE + 0.6, ch=2, v=36)
chord(NEEDLE[0] + 0.6, 'G', JUMP - NEEDLE[0] - 0.6, ch=2, v=46)
for k_ in range(10): nf(NEEDLE[0] + k_ * 0.16, 6, [55, 59, 62, 67][k_ % 4] + 12, 34 + k_ * 3, 0.4)
section(JUMP, S_BEDS, ['C', 'F'], beat=0.3, arp_ch=6, arp_v=54, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 4, 3, 2))
# D: two beds – warm strings + choir, music-box melody
section(S_BEDS, S_END, ['F', 'C', 'Am', 'G'], beat=0.69, arp_ch=6, arp_v=42, pad_v=32, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
seg = (S_END - S_BEDS) / 4
mel = [(0, 81, 0.6), (0.6, 79, 0.6), (1.2, 77, 1.0), (seg, 76, 0.6), (seg + 0.6, 77, 0.6), (seg + 1.2, 79, 1.0),
       (2 * seg, 76, 0.6), (2 * seg + 0.6, 72, 1.2), (3 * seg, 74, 0.6), (3 * seg + 0.6, 79, 1.2)]
melody([(S_BEDS + a, n_, d) for a, n_, d in mel], ch=0, v=58, dbl=4)
# E: one year later – full and bright
section(S_END, 30.0, ['C', 'G', 'Am', 'F'], beat=0.62, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 4, 3, 2))
melody([(S_END + 0.1, 79, 0.6), (S_END + 0.7, 81, 0.6), (S_END + 1.3, 84, 1.0), (S_END + 2.5, 83, 0.6), (S_END + 3.1, 79, 1.0), (S_END + 3.8, 81, 0.6), (S_END + 4.4, 77, 0.9)], ch=0, v=62, dbl=4)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
