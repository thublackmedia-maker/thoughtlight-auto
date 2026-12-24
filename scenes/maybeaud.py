import os; os.environ.setdefault('FT', '30')
from ascore import *
from maybe import ERAS, toss_times, T26, TAKE, LID, FAN, STETH, POP, HUG
# Original score (own chords, own melodies). 2012: music box. The years: lonely piano + strings.
# 2026: held breath, then a warm full theme when the "maybe" pops.
ev = [('room', 0, 0, 300), ('scratch', 0.2, -0.2, 0.5), ('scratch', 0.85, -0.2, 0.5)]
for i in range(4):
    a = ERAS[i][0]; tt = toss_times(i)
    ev += [('rustle', a + tt['crumple'], -0.1, 0.9), ('whoosh', a + tt['toss'], 0.2, 0.7), ('click', a + tt['catch'], 0.5, 0.8),
           ('rustle', a + tt['drop'] + 0.2, 0.6, 0.6)]
    if i > 0: ev += [('whoosh', a - 0.15, 0.0, 0.8)]
ev += [('steps', 3.4, 0.7, 0.7, 4, 0.22)]
ev += [('whoosh', T26 - 0.15, 0.0, 0.8), ('rustle', T26 + 0.3, 0.0, 0.7), ('steps', 17.55, 0.3, 0.7, 3, 0.26), ('thud', TAKE, 0.0, 0.6),
       ('rustle', LID, 0.0, 0.8), ('whoosh', FAN, 0.0, 1.0), ('rustle', FAN + 0.4, -0.2, 0.7), ('rustle', FAN + 0.8, 0.2, 0.7),
       ('clink', STETH + 0.1, 0.1, 1.0), ('chime', POP, 0.0, 1.1), ('ding', POP + 0.05, 0.0, 0.5), ('rustle', HUG, 0.0, 0.9)]
foley(ev)
# 1) 2012: music box over soft pad
section(0.0, 6.6, ['C', 'Am', 'F', 'G'], beat=0.55, arp_ch=1, arp_v=34, pad_v=20, pattern=(0, 2, 3, 2))
mb = [(0.2, 79), (0.75, 76), (1.3, 77), (1.85, 79), (2.4, 84), (3.2, 83), (3.75, 81), (4.3, 79), (4.85, 77), (5.4, 76), (5.95, 74)]
for (t_, n_) in mb: nf(t_, 4, n_ + 5, 54, 0.6)
# 2) the years: lonely piano, strings creep in
section(6.6, T26, ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'Em'], beat=0.62, arp_ch=1, arp_v=40, pad_v=24, strings=True, pattern=(0, 2, 3, 2))
melody([(6.8, 76, 0.9), (7.7, 74, 0.45), (8.15, 72, 1.0), (9.3, 69, 0.9), (10.2, 71, 0.45), (10.65, 72, 1.0), (11.8, 74, 0.9), (12.7, 72, 0.45), (13.15, 71, 0.8)], ch=0, v=52)
# 3) 2026: she got in – but still unsure (sparse, held)
section(T26, TAKE, ['F', 'C', 'Dm', 'G'], beat=0.8, arp_ch=1, arp_v=38, pad_v=26, pattern=(0, 2, 3, 2))
melody([(14.3, 72, 0.8), (15.1, 74, 0.8), (15.9, 76, 1.4), (17.3, 74, 1.2)], ch=0, v=50)
# 4) the shoebox: build
section(TAKE, POP, ['F', 'G', 'Am', 'G', 'F', 'G'], beat=0.42, arp_ch=6, arp_v=46, pad_v=32, bass=True, strings=True, pattern=(0, 2, 3, 2))
for k in range(10): nf(STETH + 0.1 + k * 0.16, 6, [60, 64, 67, 72][k % 4] + 12, 34 + k * 3, 0.4)
# 5) YES: warm full theme
section(POP, 29.4, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.6, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
theme = [(0.1, 79, 0.9), (1.0, 77, 0.45), (1.45, 76, 0.9), (2.35, 77, 0.45), (2.8, 79, 1.2), (4.1, 84, 0.9), (5.0, 83, 0.45), (5.45, 81, 0.9), (6.35, 79, 1.3)]
melody([(POP + a, n_, d) for (a, n_, d) in theme], ch=0, v=64, dbl=4)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.7 + j * 0.1, 4, n_, 44, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
