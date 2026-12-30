import os; os.environ.setdefault('FT', '30')
from ascore import *
from songs import B_START, BIRDS, JUMPS, DOOR_SON, WALK0, WALK1, HUG, THESIS_T
# Original music: own lullaby "Little bird, fly home" (own melody, own chords).
LULL = [(67, 1), (64, 1), (65, 1), (67, 2), (69, 1), (67, 1), (64, 1), (62, 2), (60, 1), (62, 1), (64, 1), (65, 1), (64, 1), (62, 1), (60, 3)]
PHRASE = LULL[:5]          # "Lit-tle bird, fly home"
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t
ev = [('room', 0, 0, 300), ('rustle', 3.3, 0.2, 0.6), ('whoosh', B_START - 0.2, 0.0, 0.9), ('room', B_START, 0, 160),
      ('clock', B_START + 0.4, 0.5, 0.8, 4)]
for b0, b1 in BIRDS:
    ev += [('bell', b0 - 0.1, -0.6, 0.7), ('whoosh', b0 + 0.1, -0.4, 0.8), ('rustle', b1, 0.3, 0.5)]
for a, b, h0, h1 in JUMPS: ev += [('tick', a + k * 0.08, 0.5, 0.6) for k in range(5)] + [('whoosh', a, 0.0, 0.5)]
ev += [('creak', DOOR_SON - 0.1, -0.6, 0.9), ('steps', WALK0, -0.3, 0.8, 5, 0.26), ('steps', WALK0 + 0.13, 0.3, 0.6, 5, 0.26),
       ('rustle', HUG, 0.0, 0.9), ('rustle', HUG + 0.3, 0.1, 0.6), ('chime', THESIS_T, 0.0, 0.9)]
foley(ev)
# 1) 1996 kitchen: mom sings the lullaby (soft voice + music box), warm major
section(0.1, B_START, ['C', 'F', 'G', 'C'], beat=0.6, arp_ch=6, arp_v=36, pad_v=24, pattern=(0, 2, 3, 2))
play(LULL, 0.6, [(3, -8, 0), (0, -18, 12)], 66, 0.32, cut=B_START - 0.2)
# 2) 2026 grey: sparse low piano, no melody
section(B_START, BIRDS[0][0], ['Am', 'Em', 'F', 'Em'], beat=0.7, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 1, 2))
# 3) each bird brings back one phrase of her song on celesta; the room warms a little more each time
for i, (b0, b1) in enumerate(BIRDS[:3]):
    end = JUMPS[i][0] if i < 3 else DOOR_SON
    section(b0, end, ['F', 'C', 'G', 'Am'][:2 + i % 2], beat=0.6, arp_ch=6, arp_v=34 + 4 * i, pad_v=20 + 4 * i, pattern=(0, 2, 3, 2))
    play(PHRASE, b1 + 0.1, [(4, -6, 12)] + ([(3, -14, 0)] if i >= 1 else []), 56 + 4 * i, 0.34)
section(BIRDS[3][0], DOOR_SON, ['F', 'G'], beat=0.55, arp_ch=6, arp_v=42, pad_v=30, pattern=(0, 2, 3, 2))
for k in range(8): nf(BIRDS[3][0] + 0.2 + k * 0.17, 6, [55, 59, 62, 67][k % 4] + 12, 32 + k * 3, 0.4)
# 4) the son sings the whole lullaby back – full, then strings + choir under the hug
t0 = DOOR_SON + 0.1
t1 = play(LULL, t0, [(3, 0, 0), (0, -10, 12), (5, -18, -12)], 72, 0.34)
seg = (t1 - t0) / 4
for i, c in enumerate(['C', 'F', 'G', 'C']):
    section(t0 + i * seg, t0 + (i + 1) * seg, [c], beat=0.6, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, pattern=(0, 2, 3, 2))
section(t1, 30.0, ['F', 'C', 'Am', 'G', 'F', 'C'], beat=0.62, arp_ch=6, arp_v=44, pad_v=38, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
play(LULL, t1 + 0.3, [(4, -8, 12)], 58, 0.44)
print('lullaby ends', round(t1, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
