import os; os.environ.setdefault('FT', '30')
from ascore import *
from breakfast import S_NOW, S_FLY, S_DAWN, S_BED, WAKE, DADWAKE, HUG, THESIS
# Original lullaby theme (own melody + chords), C major.
B = 0.42
THEME = [(64, 1), (67, 1), (72, 2), (71, 1), (67, 1), (69, 2), (65, 1), (69, 1), (72, 1), (71, 1), (67, 4)]
ANSWER = [(64, 1), (65, 1), (67, 2), (69, 1), (67, 1), (64, 2), (62, 1), (64, 1), (65, 1), (62, 1), (60, 4)]

def play(seq, t0, ch, v, beat=B, oct_=0, dbl=None):
    t = t0
    for n_, b in seq:
        nf(t, ch, n_ + oct_, v, b * beat * 0.95)
        if dbl is not None: nf(t, dbl, n_ + oct_ - 12, v - 10, b * beat * 0.95)
        t += b * beat
    return t

ev = [('room', 0, 0, 300)]
# 2006 kitchen: plate set down, giggle-light chime
ev += [('steps', 0.6, -0.2, 0.6, 5, 0.34), ('clink', 2.9, 0.2, 1.0), ('chime', 3.2, 0.3, 0.6)]
# 2026: two plates placed, a third that isn't
ev += [('clink', S_NOW + 1.2, 0.0, 0.8), ('clink', S_NOW + 2.3, 0.1, 0.8), ('clock', S_NOW + 0.5, -0.4, 1.0, 5)]
# night flight
ev += [('whoosh', S_FLY + 0.2, -0.5, 1.2), ('whoosh', S_FLY + 1.3, 0.5, 0.9)]
# 5:40 AM: key, door, soft steps, pan, plates
ev += [('click', S_DAWN + 0.05, -0.7, 1.0), ('creak', S_DAWN + 0.15, -0.7, 0.8), ('steps', S_DAWN + 0.35, -0.5, 0.5, 3, 0.33),
       ('door', S_DAWN + 2.0, -0.7, 0.35), ('scratch', S_DAWN + 2.1, -0.2, 0.5), ('scratch', S_DAWN + 2.7, -0.2, 0.4),
       ('steps', S_DAWN + 3.45, 0.0, 0.5, 2, 0.25), ('clink', S_DAWN + 5.7, 0.2, 0.7)]
# bedroom
ev += [('rustle', WAKE, 0.1, 0.8), ('rustle', DADWAKE, -0.1, 0.7), ('rustle', HUG + 0.2, 0.2, 1.0), ('chime', HUG + 0.3, 0.0, 0.9)]
foley(ev)

# 1) warm music-box memory
t1 = play(THEME, 0.3, 4, 58, oct_=12)
section(0.3, 0.3 + 16 * B, ['C', 'G', 'Am', 'F'], beat=B * 2, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
# 2) 2026: the same theme, slow, alone on piano in minor colour
section(S_NOW, S_FLY, ['Am', 'F', 'C', 'Em'], beat=0.7, arp_ch=1, arp_v=32, pad_v=18, pattern=(0, 2, 3, 2))
play([(64, 2), (67, 1), (69, 3), (67, 1), (64, 1), (62, 4)], S_NOW + 0.4, 0, 46, beat=0.48)
# 3) night flight: lift
chord(S_FLY, 'Dm', 1.2, ch=2, v=34); chord(S_FLY + 1.2, 'G', S_DAWN - S_FLY - 1.2, ch=2, v=40)
for k in range(10): nf(S_FLY + 0.2 + k * 0.2, 6, [62, 67, 71, 74][k % 4] + 12, 30 + k * 2, 0.5)
# 4) 5:40 AM: quiet, tiptoe pulse
section(S_DAWN, S_BED, ['F', 'C', 'Dm', 'G'], beat=0.56, arp_ch=1, arp_v=30, pad_v=16, pattern=(0, 3, 2, 3))
# 5) bedroom: theme returns, growing to full at the hug
section(S_BED, HUG, ['F', 'G', 'Am', 'F', 'G'], beat=0.6, arp_ch=6, arp_v=40, pad_v=26, strings=True, pattern=(0, 2, 3, 2))
play(THEME[:6], S_BED + 0.8, 4, 54, oct_=12, beat=0.5)
t3 = play(THEME[:6] + [(72, 4)], HUG + 0.1, 0, 66, beat=0.42, dbl=3)
section(HUG, 29.0, ['C', 'G', 'Am', 'F', 'C', 'G', 'C'], beat=0.66, arp_ch=6, arp_v=48, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 46, 1.0)
print('theme ends', round(t3, 2))
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
