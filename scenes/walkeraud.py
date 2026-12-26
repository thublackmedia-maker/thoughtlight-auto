import os; os.environ.setdefault('FT', '30')
from ascore import *
from walker import B2, B3, B4, CAR_IN, SEE, PUSH, LETGO, DOOR_OPEN, OUT, HUG
# Original theme (own melody + chords). Lonely solo piano -> hope -> warm full reprise.
ev = [('room', 0, 0, 300), ('clock', 0.4, 0.4, 1.0, 8), ('clink', B2 + 0.5, -0.2, 0.8), ('clock', B3 + 0.3, 0.3, 0.8, 2),
      ('bus', CAR_IN - 0.4, 0.5, 0.8), ('door', CAR_IN + 1.6, 0.6, 0.5), ('chime', SEE, 0.2, 0.8),
      ('steps', PUSH, 0.1, 0.6, 6, 0.33), ('whoosh', LETGO - 0.1, 0.0, 0.8),
      ('steps', LETGO + 0.4, 0.2, 0.8, 9, 0.48), ('creak', DOOR_OPEN - 0.3, 0.4, 0.8), ('chime', HUG, 0.2, 1.1), ('rustle', HUG + 0.1, 0.2, 0.7)]
foley(ev)
# lonely theme: A minor, a falling three-note sigh
def theme(t0, beat, v, ch=0, oct_=0):
    seq = [(76, 1), (74, 1), (72, 2), (71, 1), (72, 1), (69, 2), (72, 1), (71, 1), (69, 1), (67, 1), (69, 4)]
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.95); t += b * beat
    return t
theme(0.3, 0.36, 58)
section(0.3, B4, ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'Em'], beat=0.7, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
theme(B3 + 0.1, 0.36, 50, oct_=-12)
# day 41: hopeful lift
section(B4, PUSH, ['F', 'G', 'C', 'Am'], beat=0.6, arp_ch=1, arp_v=38, pad_v=24, pattern=(0, 2, 3, 4))
for k, n_ in enumerate([72, 74, 76, 79]): nf(SEE + k * 0.25, 4, n_ + 12, 46, 0.8)
# the walk: rising strings
section(PUSH, LETGO, ['F', 'G'], beat=0.66, arp_ch=1, arp_v=40, pad_v=30, strings=True)
section(LETGO, HUG, ['Am', 'F', 'G', 'G'], beat=0.56, arp_ch=6, arp_v=46, pad_v=34, bass=True, strings=True, pattern=(0, 2, 3, 2))
for k in range(10): nf(LETGO + 2.5 + k * 0.25, 6, [67, 71, 74, 79][k % 4], 34 + k * 3, 0.5)
# reunion: the same melody, now in C major, full and warm
def warm(t0, beat, v):
    seq = [(76, 1), (77, 1), (79, 2), (77, 1), (76, 1), (74, 2), (72, 1), (74, 1), (76, 1), (79, 1), (77, 2), (76, 2),
           (74, 1), (72, 1), (71, 1), (72, 1), (72, 4)]
    t = t0
    for n_, b in seq:
        nf(t, 0, n_, v, b * beat * 0.95); nf(t, 3, n_ - 12, v - 18, b * beat * 0.95); t += b * beat
    return t
end = warm(HUG + 0.05, 0.38, 72)
section(HUG, end, ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C'], beat=0.84, arp_ch=6, arp_v=48, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(end - 0.2 + j * 0.12, 4, n_, 46, 1.2)
chord(end, 'C', 30 - end, ch=2, v=30)
print('theme ends', round(end, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=0)), 0.62)
