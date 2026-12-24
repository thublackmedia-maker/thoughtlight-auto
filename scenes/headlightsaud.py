import os; os.environ.setdefault('FT', '30')
from ascore import *
from headlights import FLASH1, FLASH2, STOPT, TURN, HUG, MEDAL, SEASONS
# Original score (own chords / own melodies). Night: lonely piano over a soft engine hum and running feet.
# 2012 memory: music-box tune. Race day: build, then a warm full theme for the hug.
ev = [('room', 0, 0, 160)]
ev += [('steps', 0.2, 0.25, 0.55, 37, 0.35)]                    # her feet on the sidewalk
ev += [('click', 5.15, -0.5, 1.0), ('click', 5.55, -0.5, 1.0)]  # headlights blink: "no"
ev += [('whoosh', FLASH1 - 0.2, 0.0, 1.0), ('chime', FLASH1, 0.0, 0.9), ('bell', FLASH1 + 0.6, 0.3, 0.6)]
ev += [('whoosh', FLASH2 - 0.2, 0.0, 1.0), ('steps', FLASH2 + 0.1, 0.2, 0.6, 8, 0.33)]
ev += [('chime', STOPT - 0.3, 0.3, 1.0), ('click', TURN + 0.5, -0.4, 1.2), ('click', TURN + 0.9, -0.4, 1.2),
       ('steps', TURN + 0.35, 0.1, 0.6, 5, 0.3), ('rustle', HUG, 0.0, 0.9), ('ding', MEDAL + 0.85, 0.0, 0.5)]
foley(ev)
for (a0, nm, kind) in SEASONS:
    if kind == 'rain': put(water(2.1, 1.0), a0, 1.0, 0.0)
    if kind == 'leaves': put(rustle(1.2, 0.8), a0 + 0.2, 1.0, 0.2)
# soft engine hum under the night scenes
n = int(FLASH1 * SR); hum = lp(rng.standard_normal(n), 90) * (0.9 + 0.1 * np.sin(np.arange(n) / SR * 2 * np.pi * 0.7))
put(norm(hum) * 0.05, 0.0, 1.0, -0.4)
# 1) night: lonely piano
section(0.0, 6.8, ['Am', 'F', 'C', 'G'], beat=0.85, arp_ch=1, arp_v=40, pad_v=20, pattern=(0, 2, 3, 2))
melody([(0.4, 76, 0.8), (1.3, 74, 0.4), (1.7, 72, 1.2), (3.4, 72, 0.8), (4.3, 74, 0.4), (4.7, 76, 0.8), (5.5, 79, 1.2)], ch=0, v=50)
# 2) seasons: same chords, strings come in
section(6.8, FLASH1, ['Am', 'F', 'C', 'G', 'Am', 'F'], beat=0.7, arp_ch=1, arp_v=44, pad_v=26, strings=True, bass=True, pattern=(0, 2, 3, 2))
melody([(7.0, 76, 0.7), (7.7, 77, 0.35), (8.05, 76, 0.7), (8.9, 72, 1.0), (10.0, 74, 0.7), (10.7, 76, 0.35), (11.05, 79, 1.0), (12.1, 76, 1.0)], ch=0, v=56)
# 3) 2012 memory: music box
section(FLASH1, FLASH2, ['C', 'Am', 'F', 'G'], beat=0.55, arp_ch=1, arp_v=34, pad_v=22, pattern=(0, 2, 3, 2))
mb = [(0, 84), (0.27, 88), (0.54, 91), (0.81, 88), (1.08, 86), (1.62, 84), (2.16, 81), (2.43, 84), (2.7, 88), (3.24, 86), (3.51, 84), (3.78, 83), (4.05, 84)]
for (dt, n_) in mb: nf(FLASH1 + 0.1 + dt, 4, n_, 58, 0.5)
# 4) race day: build
section(FLASH2, STOPT, ['F', 'G', 'Am', 'G'], beat=0.42, arp_ch=6, arp_v=48, pad_v=34, bass=True, strings=True, pattern=(0, 2, 3, 2))
for k in range(8): nf(FLASH2 + 0.4 + k * 0.33, 5, [41, 43, 45, 43][k % 4], 66, 0.3)
# finish line: held suspended chord while she turns
chord(STOPT, 'F', TURN - STOPT + 0.4, ch=2, v=40); chord(TURN + 0.4, 'G', HUG - TURN - 0.4, ch=2, v=46)
for k in range(8): nf(TURN + 0.1 + k * 0.18, 6, [55, 59, 62, 67][k % 4] + 12, 36 + k * 3, 0.4)
# 5) the hug: warm full theme
section(HUG, 29.4, ['C', 'G', 'Am', 'F', 'C', 'G'], beat=0.62, arp_ch=6, arp_v=50, pad_v=40, bass=True, strings=True, choir=True, pattern=(0, 2, 3, 2, 1, 2))
t0 = HUG
theme = [(0, 76, 0.9), (0.9, 74, 0.45), (1.35, 72, 0.9), (2.25, 74, 0.9), (3.15, 76, 0.45), (3.6, 79, 1.3), (5.0, 81, 0.9), (5.9, 79, 0.45), (6.35, 76, 1.2)]
melody([(t0 + a, n_, d) for (a, n_, d) in theme], ch=0, v=64, dbl=4)
for j, n_ in enumerate([84, 88, 91, 96]): nf(28.6 + j * 0.1, 4, n_, 46, 0.9)
finish(render(EV, lambda fs, sfid: setup_std(fs, sfid)), 0.62)
