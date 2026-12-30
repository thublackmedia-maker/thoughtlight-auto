import os; os.environ.setdefault('FT', '30')
from ascore import *
from mirror import ASK1, ASK2, MIR0, MIR1, TELL1, TELL2, METER, TURN, HAND0, HAND1, LAUGH, THESIS_T
# Original music (own chords + own melody "Kind eyes"), no samples.
THEME = [(64, 1), (67, 1), (69, 2), (67, 1), (64, 1), (62, 2), (60, 1), (62, 1), (64, 1), (67, 1), (65, 2), (64, 2)]
def play(seq, t0, chans, v, beat, cut=None):
    t = t0
    for (n_, b) in seq:
        if cut is None or t < cut:
            for ch, dv, o in chans: nf(t, ch, n_ + o, v + dv, b * beat * 0.92)
        t += b * beat
    return t
ev = [('room', 0, 0, 180), ('room', 0, 0, 120), ('bus', 0.2, 0.0, 0.5), ('bus', 9.0, 0.0, 0.4),
      ('whoosh', MIR0 - 0.15, 0.0, 1.2), ('chime', MIR0 + 1.0, 0.0, 0.8), ('whoosh', MIR1 - 0.15, 0.0, 1.0),
      ('click', METER, 0.4, 1.4), ('ding', METER + 0.05, 0.4, 0.5), ('rustle', TURN, 0.2, 0.7), ('rustle', HAND1, -0.2, 0.6),
      ('bus', 25.6, 0.0, 0.5), ('chime', THESIS_T, 0.0, 0.9)]
for k in range(10): ev.append(('tick', 0.6 + k * 1.2, 0.5, 0.35))     # meter / indicator ticks
foley(ev)
# 1) the city sings, he sits in grey: sparse minor piano with a music-box sparkle
section(0.1, ASK1, ['Am', 'F', 'C', 'G'], beat=0.62, arp_ch=1, arp_v=34, pad_v=18, pattern=(0, 2, 3, 2))
for k in range(6): nf(1.0 + k * 1.3, 6, [76, 79, 81, 79, 76, 74][k], 30, 0.8)
# 2) the question: almost nothing, low and slow
section(ASK1, MIR0, ['Dm', 'Am', 'Em', 'F'], beat=0.8, arp_ch=1, arp_v=28, pad_v=16, pattern=(0, 2, 1, 2))
# 3) mirror: suspended shimmer that opens into major
chord(MIR0, 'F', 1.4, ch=2, v=30); chord(MIR0 + 1.4, 'C', 1.6, ch=2, v=40); chord(MIR0 + 3.0, 'G', MIR1 - MIR0 - 3.0, ch=2, v=44)
for k in range(12): nf(MIR0 + 0.5 + k * 0.3, 6, [72, 76, 79, 84][k % 4], 30 + k * 2, 0.6)
play(THEME[:6], MIR0 + 1.4, [(4, -8, 12)], 54, 0.36)
# 4) he tells him: warm theme on piano, strings come in
t1 = play(THEME, TELL1, [(0, -6, 0), (4, -16, 12)], 64, 0.3)
section(MIR1, METER, ['F', 'C', 'Am', 'G'], beat=0.6, arp_ch=6, arp_v=40, pad_v=30, strings=True, pattern=(0, 2, 3, 2))
# 5) meter off, cocoa, laughter: full and bright
section(METER, THESIS_T, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.56, arp_ch=6, arp_v=48, pad_v=38, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
play(THEME, TURN, [(0, 0, 0), (3, -10, 0), (4, -12, 12)], 70, 0.27)
# 6) thesis: choir + strings, theme once more
section(THESIS_T, 30.0, ['F', 'C', 'G', 'C'], beat=0.66, arp_ch=6, arp_v=42, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
play(THEME, THESIS_T + 0.3, [(4, -8, 12), (0, -14, 0)], 58, 0.36)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
