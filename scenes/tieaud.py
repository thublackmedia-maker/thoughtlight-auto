import os; os.environ.setdefault('FT', '30')
from ascore import *
from tie import T_ROOM, T_GRAB, T_SHOE, T_RUN, T_GYM2, DOOR, HAND, UP, STEP1, STEP2, SHOES, T_WED, T_ASK, T_DANCE2
# Original score (own chords + own melodies).
# Gym: a soft 3/4 slow-dance song for the others, thin and far away for her. Bedroom: plucky, a little
# comic. Door: held breath. Dance: the slow-dance song becomes hers, warm. 2041: same theme, full.
ev = [('room', 0, 0, 300)]
ev += [('rustle', 0.4, -0.3, 0.5)]
ev += [('whoosh', T_ROOM - 0.12, 0.0, 0.8), ('steps', T_ROOM + 0.3, 0.1, 0.5, 6, 0.48), ('rustle', T_GRAB, 0.5, 1.0), ('click', T_GRAB + 0.4, 0.5, 0.6),
       ('thud', T_SHOE, 0.4, 0.6), ('thud', T_SHOE + 0.2, 0.4, 0.6), ('creak', T_RUN, 0.7, 0.8), ('steps', T_RUN + 0.1, 0.7, 1.0, 4, 0.14)]
ev += [('whoosh', T_GYM2 - 0.12, 0.0, 0.8), ('creak', DOOR - 0.05, 0.7, 1.0), ('steps', DOOR + 0.35, 0.5, 1.1, 8, 0.2),
       ('chime', HAND, -0.2, 0.8), ('rustle', UP, -0.2, 0.8), ('thud', STEP1, 0.0, 0.5), ('thud', STEP2, 0.0, 0.5),
       ('whoosh', SHOES - 0.1, 0.0, 0.8), ('chime', SHOES + 0.1, 0.0, 1.0)]
ev += [('whoosh', T_WED - 0.12, 0.0, 0.9), ('steps', T_ASK, 0.3, 0.6, 4, 0.24), ('rustle', T_ASK + 0.7, 0.4, 0.7), ('chime', T_DANCE2 + 0.1, 0.0, 1.0)]
foley(ev)
# own slow-dance theme in 3/4 (beat, midi, beats)
THEME = [(0, 72, 1), (1, 76, 1), (2, 79, 1), (3, 77, 2), (5, 76, 1), (6, 74, 2), (8, 72, 1), (9, 69, 2), (11, 71, 1),
         (12, 72, 1), (13, 76, 1), (14, 79, 1), (15, 81, 2), (17, 79, 1), (18, 77, 1), (19, 76, 1), (20, 74, 1), (21, 72, 3)]
WCH = ['C', 'F', 'Am', 'G', 'C', 'F', 'G', 'C']      # one chord per bar of 3
def waltz(t0, beat, v, ch_mel, chords=WCH, bars=8, mel=True, dbl=None, bassv=0, padv=20, arpv=30):
    for b in range(bars):
        c = chords[b % len(chords)]; a = t0 + b * 3 * beat; bass_n, up = CH[c]
        if bassv: nf(a, 5, bass_n, bassv, 3 * beat)
        nf(a, 1, bass_n + 12, arpv + 4, beat * 1.2)
        for j in (1, 2):
            for n_ in up: nf(a + j * beat, 1, n_, arpv - 6, beat * 0.8)
        chord(a, c, 3 * beat, ch=2, v=padv)
    if mel:
        for (bt, n_, d) in THEME:
            if bt < bars * 3: nf(t0 + bt * beat, ch_mel, n_, v, d * beat * 0.95);
            if dbl is not None and bt < bars * 3: nf(t0 + bt * beat, dbl, n_ - 12, v - 8, d * beat * 0.95)
# 1) gym: the others' song, quiet music box (far away for her)
waltz(0.0, 0.42, 44, 4, bars=5, padv=16, arpv=24)
section(6.0 - 0.3, T_ROOM, ['Am'], beat=0.6, arp_ch=1, arp_v=26, pad_v=16, pattern=(0, 2, 3, 2))
# 2) bedroom: plucky comic piano (staccato), rising when he grabs the tie
seq = [72, 76, 74, 77, 76, 72, 74, 71]
for k in range(16):
    tt = T_ROOM + 0.15 + k * 0.165
    if tt < T_GRAB: nf(tt, 1, seq[k % 8], 52 - 6 * (k % 2), 0.12)
for k in range(4): chord(T_ROOM + 0.15 + k * 0.66, ['C', 'G', 'Am', 'F'][k], 0.6, ch=2, v=22)
for k in range(10): nf(T_GRAB + k * 0.13, 6, [60, 64, 67, 72, 76][k % 5] + 12, 40 + k * 3, 0.3)
chord(T_GRAB, 'F', T_SHOE - T_GRAB, ch=2, v=34); chord(T_SHOE, 'G', T_GYM2 - T_SHOE, ch=2, v=40)
for k in range(6): nf(T_RUN + k * 0.1, 1, 79 + [0, 2, 4, 5, 7, 12][k], 54, 0.15)
# 3) back in the gym: last song (slow, sparse), door = held suspended chord
section(T_GYM2, DOOR, ['Am', 'F'], beat=0.6, arp_ch=1, arp_v=30, pad_v=18, pattern=(0, 2, 3, 2))
chord(DOOR, 'F', 1.2, ch=2, v=34); chord(DOOR + 1.0, 'G', HAND - DOOR - 1.0, ch=2, v=40)
for k in range(8): nf(DOOR + 0.2 + k * 0.2, 6, [55, 59, 62, 67][k % 4] + 12, 32 + k * 3, 0.4)
# 4) the dance: theme becomes theirs – first clumsy (piano), then warm on the shoes (strings)
b = 0.44
waltz(UP - 0.1, b, 56, 0, chords=WCH, bars=2, padv=24, arpv=32)
waltz(SHOES, 0.42, 62, 0, bars=3, dbl=4, bassv=56, padv=34, arpv=40)
for j, n_ in enumerate([84, 88, 91, 96]): nf(T_WED - 0.5 + j * 0.08, 4, n_, 40, 0.6)
# 5) 2041: same theme, fuller, choir under the thesis
waltz(T_WED + 0.1, 0.5, 58, 0, bars=4, dbl=4, bassv=58, padv=38, arpv=40)
section(T_WED + 0.1 + 12 * 0.5, 29.6, ['F', 'G', 'C'], beat=0.6, arp_ch=6, arp_v=46, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
melody([(T_WED + 6.2, 79, 1.0), (T_WED + 7.2, 77, 0.5), (T_WED + 7.7, 76, 1.0), (T_WED + 8.7, 74, 0.5), (T_WED + 9.2, 72, 1.6)], ch=0, v=60, dbl=4)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 40, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
