import os; os.environ.setdefault('FT', '30')
from ascore import *
from ourwindow import HOOK_END, MONT, MSEG, NEW, WALK, PLUG, ASK, BOX, HUG, STICK, OUT, THESIS
# Music: own hushed music-box motif for the dark window, sparse minor piano for the moves, and
# "O Tannenbaum" (traditional German folk melody, public domain) when the lights come on.
ev = [('room', 0, 0, 500)]
# hook: winter street, quiet
ev += [('whoosh', 0.2, 0.3, 0.5)]
# montage: each move – suitcase set down, a new sticker slapped on
for (t0, year, wall, n) in MONT:
    ev += [('whoosh', t0 - 0.08, 0.0, 0.5), ('thud', t0 + 0.15, 0.2, 0.6), ('rustle', t0 + 0.45, 0.2, 0.6), ('click', t0 + 0.55, 0.2, 0.9)]
# new house
ev += [('whoosh', NEW - 0.08, 0.0, 0.5), ('rustle', NEW + 0.3, 0.2, 0.4)]
ev += [('steps', WALK + 0.35, 0.2, 0.6, 8, 0.29)]
ev += [('rustle', PLUG - 0.9, -0.3, 0.5), ('click', PLUG - 0.1, -0.3, 1.2), ('chime', PLUG, 0.0, 1.0)]
ev += [('creak2', ASK + 0.2, 0.0, 0.5), ('step', ASK + 0.5, 0.0, 0.6), ('steps', ASK + 0.7, 0.1, 0.5, 3, 0.3)]
ev += [('steps', BOX + 0.05, 0.1, 0.5, 3, 0.3), ('rustle', BOX + 0.9, 0.0, 0.6), ('rustle', BOX + 1.6, -0.1, 0.5)]
ev += [('rustle', HUG + 0.1, 0.0, 0.8), ('chime', STICK, 0.3, 0.9), ('whoosh', OUT - 0.08, 0.0, 0.6)]
foley(ev)
for k in range(5):     # soft winter wind outside, hook + ending
    put(water(2.6, 0.35) * 0.35, k * 1.0, 1.0, 0.0)
for k in range(5):
    put(water(2.6, 0.35) * 0.3, OUT + k * 1.0, 1.0, 0.0)

def play(seq, t0, beat, v, ch=0, oct_=0, dbl=None):
    t = t0
    for n_, b in seq:
        if n_: nf(t, ch, n_ + oct_, v, b * beat * 0.92)
        if n_ and dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 14, b * beat * 0.92)
        t += b * beat
    return t
# 1) the dark window – own motif, music box, lonely
section(0.1, HOOK_END, ['Am', 'F', 'C', 'G'], beat=0.6, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 2, 3, 2))
play([(76, 1), (74, .5), (72, .5), (69, 1.5), (0, .5), (72, 1), (71, .5), (69, .5), (67, 2)], 0.4, 0.45, 50, ch=0)
# 2) the moves – sparse minor piano, a ticking pulse
for i, (t0, *_r) in enumerate(MONT):
    cs = [['Am', 'Em'], ['F', 'Dm'], ['Dm', 'E']][i] if 'E' in CH else [['Am', 'Em'], ['F', 'Dm'], ['Dm', 'Am']][i]
    section(t0, t0 + MSEG, cs, beat=0.45, arp_ch=1, arp_v=34 + 2 * i, pad_v=16 + 2 * i, pattern=(0, 2, 3, 2))
    play([(69, 1), (67, 1), (64, 2)] if i < 2 else [(65, 1), (64, 1), (62, 2)], t0 + 0.2, 0.35, 42, ch=0)
# 3) the new house – a cautious, hopeful turn
section(NEW, PLUG - 0.2, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.55, arp_ch=1, arp_v=36, pad_v=20, pattern=(0, 2, 3, 2))
play([(64, 1), (67, 1), (72, 2), (71, 1), (67, 1), (69, 2)], NEW + 0.5, 0.42, 44, ch=0)
for k in range(6): nf(PLUG - 0.6 + k * 0.08, 4, [72, 76, 79, 84, 88, 91][k], 34 + k * 4, 0.5)
# 4) lights on – O Tannenbaum (public domain), gentle first time
TANN = [(55, 1), (60, .75), (60, .25), (60, 1.5), (62, .5), (64, .75), (64, .25), (64, 1.5), (64, .5),
        (62, .5), (64, .5), (65, 1), (59, 1), (62, 1), (60, 3)]
TCH = [(0, 'G'), (1, 'C'), (4, 'C'), (7, 'Am'), (9, 'G'), (11, 'C')]
def tann(t0, beat, v, full=False):
    end = play(TANN, t0, beat, v, ch=0, oct_=12, dbl=4)
    for j, (b0, c) in enumerate(TCH):
        b1 = TCH[j + 1][0] if j + 1 < len(TCH) else 14
        section(t0 + b0 * beat, t0 + b1 * beat, [c], beat=beat, arp_ch=1, arp_v=40 + (8 if full else 0), pad_v=26 + (10 if full else 0),
                bass=full, strings=full, choir=full and b0 >= 7, pattern=(0, 2, 3))
    return end
e1 = tann(PLUG + 0.05, 0.4, 58)
# 5) next year's box – the melody again, warm and full, swelling into the ending
e2 = tann(max(e1 + 0.1, BOX + 1.0), 0.44, 70, full=True)
section(e2, 29.4, ['F', 'C', 'G', 'C'], beat=0.6, arp_ch=1, arp_v=44, pad_v=34, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
play([(72, 1), (76, 1), (79, 1), (84, 3)], e2 + 0.2, 0.5, 60, ch=0, dbl=4)
for j, n_ in enumerate([84, 88, 91, 96]): nf(OUT + 0.1 + j * 0.1, 4, n_, 46, 1.0)
print('tann ends', round(e1, 2), round(e2, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid, lead=10, arp=0)), 0.62)
