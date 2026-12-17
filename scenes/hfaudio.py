import os; os.environ.setdefault('FT', '30')
from ascore import *
from half import ERAS, ANNIV
ev = [('room', 0, 0, 380)]
for (e0, yr, item, col) in ERAS:
    if e0 > 0: ev += [('whoosh', e0 - 0.15, 0.0, 0.6)]
    if item == 'CHOCOLATE': ev += [('tick', e0 + 0.45, 0.0, 1.2), ('rustle', e0 + 0.2, 0.0, 0.5)]
    elif item == 'BLANKET': ev += [('rustle', e0 + 0.6, 0.0, 1.3)]
    elif item == 'SOUP': ev += [('clink', e0 + 0.6, 0.0, 0.8)]
    else: ev += [('clink', e0 + 0.6, 0.0, 0.7)]
    ev += [('clink', e0 + 1.15, 0.2, 0.4)]
ev += [('clink', 17.0, 0.2, 0.9), ('clink', 17.3, 0.2, 0.6), ('rustle', 18.0, 0.0, 0.6), ('rustle', 22.7, 0.0, 1.0), ('clock', 14.6, -0.5, 1.2, 3)]
foley(ev)
# music: warm piano waltz through the decades (F major), hush, then swell on "I noticed"
B = 0.4
section(0.3, 14.2, ['F', 'Dm', 'Bb', 'C', 'F', 'Dm', 'Bb', 'C'], beat=B * 3, arp_ch=1, arp_v=48, pad_v=28, pattern=(0, 2, 3, 2, 3, 2), half=False)
mel = []
tt0 = 0.3
for (n_, b) in [(72, 2), (69, 1), (70, 2), (67, 1), (69, 3), (65, 3), (72, 2), (74, 1), (72, 2), (70, 1), (69, 6),
                (72, 2), (69, 1), (70, 2), (67, 1), (69, 3), (65, 3), (67, 2), (69, 1), (70, 2), (67, 1), (65, 6)]:
    mel.append((tt0, n_ + 12, b * B * 0.95)); tt0 += b * B
melody([m for m in mel if m[0] < 14.0], ch=0, v=58)
chord(14.5, 'Dm', 2.4, ch=2, v=30); chord(16.9, 'Bb', 1.7, ch=2, v=36); chord(18.6, 'C', 1.4, ch=2, v=44)
for j, n_ in enumerate([84, 88, 91, 96]): nf(20.0 + j * 0.1, 4, n_, 52, 0.7)
section(20.0, 30.2, ['F', 'Dm', 'Bb', 'C', 'F'], beat=B * 3, arp_ch=1, arp_v=54, pad_v=44, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 3, 2), half=False)
tt0 = 20.0; mel2 = []
for (n_, b) in [(72, 2), (69, 1), (70, 2), (67, 1), (69, 3), (65, 3), (72, 2), (74, 1), (77, 2), (76, 1), (77, 6)]:
    mel2.append((tt0, n_ + 12, b * B * 0.95)); tt0 += b * B
melody(mel2, ch=0, v=70, dbl=1)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
