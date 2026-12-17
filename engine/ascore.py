# quick score + foley builder on top of akit
from akit import *
def foley(events):
    for e in events:
        k, t = e[0], e[1]; pan = e[2] if len(e) > 2 else 0.0; w = e[3] if len(e) > 3 else 1.0
        if k == 'step': put(footstep('wood', 0.18 * w), t, 1.0, pan)
        elif k == 'steps':   # ('steps', t0, pan, w, n, dt)
            n, dt = e[4], e[5]
            for i in range(n): put(footstep('wood', 0.18 * w), t + i * dt, 1.0, pan)
        elif k == 'door': put(door_close(0.4 * w), t, 1.0, pan)
        elif k == 'creak': put(door_creak(0.8, 0.8 * w), t, 1.0, pan)
        elif k == 'rustle': put(rustle(0.4, 1.0 * w), t, 1.0, pan)
        elif k == 'clink': put(clink(0.25 * w), t, 1.0, pan)
        elif k == 'thud': put(thud(0.35 * w), t, 1.0, pan)
        elif k == 'ding': put(ding() * w, t, 1.0, pan)
        elif k == 'scratch': put(scratch(0.8 * w) * 2.2, t, 1.0, pan)
        elif k == 'creak2': put(creak(0.6 * w), t, 1.0, pan)
        elif k == 'tick': put(tick(0.6 * w), t, 1.0, pan)
        elif k == 'click': put(click(0.4 * w), t, 1.0, pan)
        elif k == 'coin': put(coin(0.6 * w) * 0.6, t, 1.0, pan)
        elif k == 'clock':   # ('clock', t0, pan, w, n)
            for i in range(e[4]): put(clock(i % 2 == 0) * 0.06 * w, t + i, 1.0, pan)
        elif k == 'bell':
            n = int(1.6 * SR); tt_ = np.arange(n) / SR
            x = sum(np.sin(2 * np.pi * f * tt_) * np.exp(-tt_ / d) for f, d in ((1046, 0.5), (1318, 0.4), (2093, 0.25)))
            for j in range(2): put(norm(x) * 0.12 * w, t + j * 0.55, 1.0, pan)
        elif k == 'bark':
            n = int(0.22 * SR); tt_ = np.arange(n) / SR; f = 420 - 200 * tt_ / tt_[-1]
            x = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + 0.6 * rng.standard_normal(n), 1600) * env(n, 0.01, 0.12)
            put(norm(x) * 0.22 * w, t, 1.0, pan)
        elif k == 'bus':
            n = int(2.0 * SR); x = lp(rng.standard_normal(n), 300) * np.sin(np.pi * np.arange(n) / n) ** 2
            put(norm(x) * 0.18 * w, t, 1.0, pan); put(norm(hp(rng.standard_normal(int(0.4 * SR)), 2000)) * env(int(0.4 * SR), 0.01, 0.2) * 0.05, t + 1.0, 1.0, pan)
        elif k == 'whoosh':
            n = int(0.7 * SR); x = bp(rng.standard_normal(n), 500, 4000) * np.sin(np.pi * np.arange(n) / n) ** 2
            put(norm(x) * 0.1 * w, t, 1.0, pan)
        elif k == 'chime':
            for j, n_ in enumerate([84, 88, 91, 96]): nf(t + j * 0.09, 4, n_, int(50 * w), 0.7)
        elif k == 'room':   # ambience bed
            x = norm(lp(rng.standard_normal(N), e[3] if len(e) > 3 else 400)) * 0.015
            sfx[:, 0] += x; sfx[:, 1] += np.roll(x, 600)

def section(t0, t1, chords, beat=0.6, arp_ch=1, arp_v=46, pad_v=30, bass=False, strings=False, choir=False, pattern=(0, 2, 1, 3, 2, 4, 3, 2), half=True):
    """chords spread evenly over [t0,t1]"""
    seg = (t1 - t0) / len(chords)
    for i, c in enumerate(chords):
        a = t0 + i * seg; bass_n, up = CH[c]; tones = [bass_n + 12] + up + [up[0] + 12]
        step = beat / 2 if half else beat; k = 0
        while k * step < seg - 0.04:
            nf(a + k * step, arp_ch, tones[pattern[k % len(pattern)]], arp_v - (4 if k % 2 else 0), step * 2.4); k += 1
        chord(a, c, seg, ch=2, v=pad_v)
        if bass: nf(a, 5, bass_n, 64, seg)
        if strings: chord(a, c, seg, ch=2, v=pad_v + 18)
        if choir: chord(a, c, seg, ch=3, v=32, octave=1)
def melody(notes, ch=0, v=62, dbl=None):
    for (t, n_, d) in notes:
        nf(t, ch, n_, v, d)
        if dbl is not None: nf(t, dbl, n_ - 12, v - 6, d)
def setup_std(fs, sfid, lead=10, arp=0, extra=None):
    progs = {0: lead, 1: arp, 2: 49, 3: 52, 4: 8, 5: 42, 6: 46}
    if extra: progs.update(extra)
    for ch, p in progs.items(): fs.program_select(ch, sfid, 0, p)
    for ch in range(9): fs.cc(ch, 91, 95)
    for ch, v in [(0, 78), (1, 96), (2, 84), (3, 56), (4, 80), (5, 84), (6, 82), (7, 90), (8, 90)]: fs.cc(ch, 7, v)
