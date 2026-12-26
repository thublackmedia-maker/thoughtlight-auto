import os; os.environ.setdefault('FT', '30')
from ascore import *
from uplift import DOOR_OPEN, RUN, SAY_UP, SWING0, TOUCH, ERAS, ASK, TOO, LEAVE, TOUCHMARK, PARADE, SAY2, LIFT0, LIFT1, SEE, MEMORY, THESIS
# Original theme (own melody + chords): a bouncy music-box "up" motif (rising fifth), a slowing
# montage, a bare piano for "I'm too big", a soft march for the parade, then the motif in full warmth.
ev = [('room', 0, 0, 300), ('creak', DOOR_OPEN - 0.05, 0.6, 0.7), ('door', DOOR_OPEN + 0.9, 0.6, 0.4),
      ('steps', DOOR_OPEN + 0.3, 0.4, 0.8, 5, 0.3), ('steps', RUN, -0.4, 0.5, 4, 0.16),
      ('whoosh', SWING0 + 0.1, 0.0, 1.0), ('chime', TOUCH, -0.3, 0.9),
      ('whoosh', ERAS[1] + 0.3, 0.0, 0.6), ('rustle', ERAS[2] + 0.3, 0.0, 0.6), ('rustle', ERAS[3] + 0.4, 0.0, 0.4),
      ('steps', LEAVE, -0.3, 0.6, 5, 0.3), ('door', LEAVE + 1.4, -0.6, 0.35),
      ('whoosh', LIFT0 + 0.1, 0.0, 0.9), ('chime', SEE, -0.2, 1.0), ('rustle', LIFT0 + 0.2, 0.0, 0.6)]
foley(ev)
# soft parade drum from the street (foley thuds + ticks), only until the lift
t = PARADE + 0.2
while t < SEE + 0.4:
    put(thud(0.25) * 0.5, t, 1.0, -0.2); put(tick(0.4) * 0.25, t + 0.25, 1.0, -0.2); t += 0.5

def motif(t0, beat, v, ch=0, oct_=0, dbl=None, seq=None):
    seq = seq or [(67, .5), (74, 1.5), (72, .5), (71, .5), (69, 1), (67, .5), (74, 1.5), (76, .5), (74, .5), (72, 2)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 16, b * beat * 0.92)
        t += b * beat
    return t
# 2012: music box, playful
motif(0.3, 0.42, 60, ch=4)
section(0.3, ERAS[0], ['G', 'C', 'G', 'D', 'G', 'C', 'D', 'G'], beat=0.5, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
motif(SWING0 + 0.6, 0.38, 64, ch=4, oct_=12)
# montage: the motif again, slower each year
section(ERAS[0], ERAS[3], ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.6, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
motif(ERAS[0] + 0.1, 0.5, 54, ch=0)
# 2024: "I'm too big" – bare minor piano
section(ERAS[3], PARADE, ['Am', 'F', 'Dm', 'Em'], beat=0.7, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
motif(TOO + 0.2, 0.55, 46, ch=0, oct_=-12, seq=[(74, 1), (72, 1), (71, 1), (69, 3)])
# 2048: gentle march colours, held breath before the word
section(PARADE, SAY2, ['C', 'F', 'C', 'G'], beat=0.5, arp_ch=1, arp_v=32, pad_v=22, pattern=(0, 2, 1, 2))
chord(SAY2, 'F', LIFT0 - SAY2, ch=2, v=34)
for k in range(8): nf(LIFT0 - 0.1 + k * 0.14, 6, [55, 59, 62, 67][k % 4] + 12, 34 + k * 3, 0.4)
# the lift: the motif, full and warm
end = motif(LIFT1 - 0.1, 0.46, 72, ch=0, dbl=3)
end = motif(end, 0.5, 70, ch=0, dbl=3, seq=[(67, .5), (74, 1.5), (76, .5), (78, .5), (79, 3)])
section(LIFT0 + 0.2, end, ['C', 'G', 'Am', 'F', 'C', 'D', 'G', 'G'], beat=0.6, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([79, 83, 86, 91]): nf(end - 0.2 + j * 0.12, 4, n_, 46, 1.2)
chord(end, 'G', 30 - end, ch=2, v=30)
print('theme ends', round(end, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0)), 0.62)
