import os; os.environ.setdefault('FT', '30')
from ascore import *
from halfway import ERAS, SNOW, DOOROPEN, PICK, SHUTTER, HERWALK, MEET, STOOL_DOWN, SIT_T, LID, OFFER, THESIS_T
# Own score. A light F-major "noon walk" (piano arp + music-box tune of my own) for 1985 and the years;
# each year jump is a soft chime and the tune slows a little. 2026: snow wind, the tune drops to D minor
# and thins out; when she picks up his stool the harmony climbs (Bb-C-Dm-C), and the meeting lands on a
# warm full F major with strings and choir. Foley only from ascore.foley + akit generators.

# ---- foley
ev = [('room', 0, 0, 350)]
ev += [('creak', 0.05, -0.8, 0.7), ('steps', 0.3, -0.6, 0.9, 12, 0.24), ('ding', 3.4, 0.5, 0.25), ('clink', 4.4, 0.4, 0.8), ('rustle', 4.6, 0.4, 0.6)]
for i, s0 in enumerate(ERAS):
    ev += [('whoosh', s0 - 0.25, 0.0, 0.8), ('steps', s0 + 0.1, -0.5, 0.6, [7, 6, 5, 4][i], [0.27, 0.32, 0.38, 0.45][i])]
ev += [('creak', DOOROPEN, -0.8, 0.9), ('steps', 14.2, -0.6, 0.35, 5, 0.5), ('steps', 17.3, -0.3, 0.35, 8, 0.5),
       ('thud', PICK + 0.3, 0.5, 0.5), ('steps', HERWALK, 0.5, 0.45, 11, 0.32), ('thud', STOOL_DOWN + 0.1, 0.1, 0.6),
       ('rustle', SIT_T + 0.5, 0.0, 0.7), ('clink', LID, 0.0, 1.0), ('chime', LID + 0.1, 0.0, 0.8), ('rustle', OFFER + 0.2, 0.1, 0.6)]
foley(ev)
# shutter rattling down
for k in range(8): put(rattle(0.5) * 0.5, SHUTTER + k * 0.09, 1.0, 0.6)
# snow wind bed from the cut to 2026
g = wind_gust(30.0 - SNOW, 0.6)
tt = np.arange(len(g)) / SR
g = g * np.clip(tt / 0.6, 0, 1) * (1 - 0.6 * np.clip((tt - (MEET - SNOW)) / 2.0, 0, 1))
put(norm(g) * 0.05, SNOW, 1.0, 0.0)

# ---- music
TUNE = [(0, 72, 1), (1, 74, 0.5), (1.5, 76, 0.5), (2, 77, 1), (3, 76, 1), (4, 74, 1.5), (5.5, 72, 0.5), (6, 74, 2),
        (8, 76, 1), (9, 77, 0.5), (9.5, 79, 0.5), (10, 81, 1), (11, 79, 1), (12, 77, 1), (13, 76, 1), (14, 77, 2)]
def tune(t0, beat, v=58, ch=0, upto=99, tr=0):
    for (b, n_, d) in TUNE:
        if b < upto: nf(t0 + b * beat, ch, n_ + tr, v, d * beat * 0.95)

# 1) 1985 – bright, bouncing
section(0.0, 5.3, ['F', 'C', 'Dm', 'Bb'], beat=0.44, arp_ch=1, arp_v=44, pad_v=24, bass=True, pattern=(0, 2, 3, 2))
tune(0.15, 0.33, 60)
# 2) the years – same tune, a little slower each era
for i, s0 in enumerate(ERAS):
    bt = [0.3, 0.33, 0.37, 0.42][i]
    section(s0, s0 + 2.0, [['F', 'C'], ['Dm', 'Bb'], ['F', 'C'], ['Bb', 'C']][i], beat=0.5 + 0.05 * i, arp_ch=1, arp_v=40 - 2 * i, pad_v=24, bass=True, pattern=(0, 2, 3, 2))
    tune(s0 + 0.05, bt, 54 - 3 * i, upto=[8, 6, 5, 4][i])
    for j, n_ in enumerate([84, 88, 91]): nf(s0 + j * 0.08, 4, n_, 38, 0.6)
# 3) 2026 – snow, D minor, sparse
section(SNOW, PICK, ['Dm', 'Bb', 'Gm', 'A'], beat=0.7, arp_ch=1, arp_v=32, pad_v=20, pattern=(0, 2, 3, 2))
melody([(SNOW + 0.4, 69, 1.2), (SNOW + 1.7, 67, 0.9), (SNOW + 2.7, 65, 1.4)], ch=0, v=44)
# 4) she picks up his stool – the climb
section(PICK, MEET, ['Bb', 'C', 'Dm', 'C', 'Bb', 'C'], beat=0.5, arp_ch=6, arp_v=42, pad_v=28, bass=True, strings=True, pattern=(0, 2, 3, 2, 1, 2))
tune(HERWALK + 0.2, 0.42, 52, upto=8, tr=-12)
# 5) they meet – full and warm
section(MEET, THESIS_T, ['F', 'C', 'Dm', 'Bb'], beat=0.5, arp_ch=6, arp_v=50, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
tune(MEET + 0.1, 0.25, 64)
# 6) thesis
section(THESIS_T, 29.4, ['Bb', 'F', 'C', 'F'], beat=0.6, arp_ch=6, arp_v=46, pad_v=36, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2))
melody([(THESIS_T + 0.2, 72, 1.0), (THESIS_T + 1.2, 74, 0.6), (THESIS_T + 1.8, 76, 1.0), (THESIS_T + 2.9, 77, 1.6), (THESIS_T + 4.5, 72, 1.8)], ch=0, v=56)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 46, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
