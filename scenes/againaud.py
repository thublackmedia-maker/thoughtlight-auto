import os; os.environ.setdefault('FT', '30')
from ascore import *
from again import (POCKET, SPOOL, TIE0, TIE1, MONT, ERAS, YARD, GRANDMA_OUT, CAR_IN, CAR_STOP, STEP_OUT, REACH, KNEEL, CARD, RING0, RING1, BACK, THESIS)
# Original 3/4 waltz theme ("the thread waltz") – own melody and chords.
THEME = [(76, 1), (79, 1), (84, 1), (83, 2), (81, 1), (79, 3), (76, 1), (77, 1), (79, 1), (81, 2), (74, 1), (79, 3)]
THEME_CH = ['C', 'G', 'C', 'C', 'Dm', 'G']
CODA = [(76, 1), (79, 1), (84, 1), (83, 2), (81, 1), (79, 3), (77, 1), (76, 1), (74, 1), (72, 3)]
CODA_CH = ['C', 'G', 'C', 'G', 'C']

def sing(seq, t0, chans, v, beat, oct_=0):
    t = t0
    for (n_, b) in seq:
        for ch, dv, o in chans: nf(t, ch, n_ + oct_ + o, v + dv, b * beat * 0.95)
        t += b * beat
    return t

def waltz(t0, chords, beat, ch=6, v=40, bass=True, pad=0):
    for i, c in enumerate(chords):
        a = t0 + i * 3 * beat; b, up = CH[c]
        if bass: nf(a, 5, b, 58, beat * 1.6)
        for k in (1, 2):
            for n_ in up: nf(a + k * beat, ch, n_ + 12, v - 6 * (k == 2), beat * 0.8)
        if pad: chord(a, c, 3 * beat, ch=2, v=pad)

ev = [('room', 0, 0, 300), ('rustle', POCKET - 0.3, -0.1, 0.6), ('rustle', SPOOL, 0.0, 0.8), ('rustle', TIE0 + 0.2, 0.0, 0.5), ('rustle', TIE0 + 0.7, 0.0, 0.5)]
ev += [('whoosh', MONT - 0.15, 0.0, 0.8)] + [('whoosh', e - 0.12, 0.0, 0.5) for e in ERAS[1:]] + [('whoosh', YARD - 0.15, 0.0, 0.8)]
ev += [('clink', YARD + 0.6, 0.3, 0.6), ('creak2', GRANDMA_OUT - 0.3, -0.7, 0.8), ('steps', GRANDMA_OUT, -0.5, 0.5, 4, 0.3)]
ev += [('bus', CAR_IN - 0.2, 0.7, 0.9), ('door', STEP_OUT - 0.1, 0.6, 0.8), ('steps', STEP_OUT + 0.3, 0.4, 0.45, 6, 0.32), ('rustle', KNEEL + 0.2, 0.1, 0.7),
       ('click', KNEEL + 0.6, 0.1, 0.8), ('chime', RING1, 0.0, 1.0), ('rustle', BACK + 0.3, 0.0, 0.6)]
foley(ev)
# 1) 1966: music-box theme over a harp waltz
B1 = (MONT - 0.5) / 18
end = sing(THEME, 0.25, [(0, 0, 0)], 60, B1)
waltz(0.25, THEME_CH, B1, ch=6, v=36, bass=False)
# 2) sixty years of kitchens: warm piano + cello, the theme an octave lower
seg = (YARD - MONT) / 8
for i, c in enumerate(['F', 'C', 'G', 'Am', 'F', 'C', 'Dm', 'G']):
    section(MONT + i * seg, MONT + (i + 1) * seg, [c], beat=seg / 1.5, arp_ch=1, arp_v=42, pad_v=26, bass=True, pattern=(0, 2, 3, 2, 1, 2))
sing(THEME[:6], MONT + 0.1, [(1, 6, -12)], 52, (YARD - MONT) / 2 / 9)
# 3) 2026 yard: light harp waltz while the lights go up
B3 = 0.42
waltz(YARD + 0.1, ['C', 'Am', 'F', 'G', 'C'], B3, ch=6, v=40, pad=22)
# 4) the car pulls in: held, rising chords
chord(CAR_IN, 'F', CAR_STOP - CAR_IN + 0.4, ch=2, v=34); chord(CAR_STOP + 0.2, 'Am', REACH - CAR_STOP, ch=2, v=36)
for k in range(6): nf(STEP_OUT + 0.2 + k * 0.3, 6, [57, 60, 64, 69][k % 4] + 12, 32 + k * 3, 0.6)
chord(REACH, 'F', KNEEL + 1.2 - REACH, ch=2, v=40); chord(KNEEL + 1.0, 'G', CARD - KNEEL - 0.8, ch=2, v=44)
nf(KNEEL + 0.7, 4, 79, 44, 0.8)
# 5) the ring: strings swell under the close-up
section(CARD, BACK, ['C', 'Am', 'F', 'G'], beat=0.7, arp_ch=6, arp_v=46, pad_v=40, strings=True, pattern=(0, 2, 3, 2))
for j, n_ in enumerate([72, 76, 79, 84]): nf(RING1 - 0.05 + j * 0.08, 4, n_ + 12, 56, 1.0)
# 6) coda: full waltz, theme with choir and strings
B6 = (29.6 - BACK - 0.1) / 15
t_end = sing(CODA, BACK + 0.1, [(0, 0, 0), (3, -14, 0), (4, -16, 12)], 68, B6)
waltz(BACK + 0.1, CODA_CH, B6, ch=6, v=46, pad=34)
for i, c in enumerate(CODA_CH): chord(BACK + 0.1 + i * 3 * B6, c, 3 * B6, ch=2, v=46)
chord(t_end - 3 * B6, 'C', 3.5, ch=3, v=30, octave=1)
print('coda ends', round(t_end, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
