"""QA gate for a finished posting copy.
Usage: python3 engine/qa.py out/<slug>.mp4
Writes out/<slug>.qa.json and out/<slug>.sheet.jpg (12-frame contact sheet for the visual review).
Exit code 0 only when every automatic check passes. A video may enter the queue only when this
passes AND the visual checklist in PLAYBOOK.md has been answered YES for every line.
"""
import json, os, re, subprocess, sys

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout + r.stderr

def main(path):
    base = os.path.splitext(path)[0]
    checks = {}
    pr = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path]) or '{}')
    v = [s for s in pr.get('streams', []) if s['codec_type'] == 'video']
    a = [s for s in pr.get('streams', []) if s['codec_type'] == 'audio']
    dur = float(pr.get('format', {}).get('duration', 0))
    size_mb = os.path.getsize(path) / 1e6
    checks['video_stream'] = bool(v)
    checks['audio_stream'] = bool(a)
    if v:
        s = v[0]; num, den = s['r_frame_rate'].split('/'); fps = float(num) / float(den)
        checks['resolution_1080x1920'] = (s['width'], s['height']) == (1080, 1920)
        checks['fps_30'] = abs(fps - 30) < 0.1
        checks['h264_yuv420p'] = s['codec_name'] == 'h264' and s.get('pix_fmt') == 'yuv420p'
    checks['duration_25_to_32s'] = 25 <= dur <= 32
    checks['size_under_20MB'] = size_mb < 20
    # loudness
    ln = run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128', '-f', 'null', '-'])
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', ln); lufs = float(m[-1]) if m else -99
    m = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', ln)
    checks['loudness_-19_to_-13_LUFS'] = -19 <= lufs <= -13
    # black frames (allow the final 1.2 s fade)
    bl = run(['ffmpeg', '-hide_banner', '-i', path, '-vf', 'blackdetect=d=0.5:pix_th=0.06', '-an', '-f', 'null', '-'])
    blacks = [(float(x), float(y)) for x, y in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', bl)]
    checks['no_black_gaps'] = all(s0 >= dur - 1.6 for s0, _ in blacks)
    # frozen picture longer than 2.5 s (animation must keep moving)
    fr = run(['ffmpeg', '-hide_banner', '-i', path, '-vf', 'freezedetect=n=0.0008:d=2.5', '-an', '-f', 'null', '-'])
    freezes = re.findall(r'freeze_start: ([\d.]+)', fr)
    checks['no_frozen_segments'] = len(freezes) == 0
    # first second must not be dark (hook visible immediately)
    sig = run(['ffmpeg', '-hide_banner', '-ss', '0.5', '-i', path, '-frames:v', '1', '-vf', 'signalstats,metadata=print', '-f', 'null', '-'])
    m = re.search(r'YAVG=([\d.]+)', sig); yavg = float(m.group(1)) if m else 0
    checks['first_second_visible'] = yavg > 25
    # contact sheet
    ts = [0.6, 2.5, 5, 7.5, 10, 12.5, 15, 17.5, 20, 22.5, 25, 28]
    tiles = []
    for i, t in enumerate(ts):
        f = f'{base}.qa{i:02d}.jpg'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', path, '-frames:v', '1', '-vf', 'scale=270:480', f])
        tiles.append(f)
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + sum([['-i', f] for f in tiles], []) +
                   ['-filter_complex', ''.join(f'[{i}]' for i in range(12)) + 'xstack=inputs=12:layout=' +
                    '|'.join(f'{(i % 6) * 270}_{(i // 6) * 480}' for i in range(12)), f'{base}.sheet.jpg'])
    for f in tiles: os.remove(f)
    ok = all(checks.values())
    rep = dict(file=path, ok=ok, duration=round(dur, 2), size_mb=round(size_mb, 1), lufs=lufs, black=blacks, freezes=freezes,
               first_frame_luma=yavg, checks=checks, sheet=f'{base}.sheet.jpg')
    json.dump(rep, open(f'{base}.qa.json', 'w'), indent=1)
    print(json.dumps(rep, indent=1))
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main(sys.argv[1])
