#!/usr/bin/env python3
"""Side-by-side reference gate for launch films, demos and trailers (launch-film.md section 7).

Puts our cut next to one or more reference films at matched story beats and measures what the eye and ear
feel (motion, cut rate, brightness, colour, loudness), so the verdict is "does it hold up next to the
reference", never a model's 1-10 score. Model scores ran 3 to 6 points above the owner on every demo so far.

  python ref_compare.py --ours cut.mp4 --ref Teamble=ref1.mp4 --ref iBanPay=ref2.mp4 --out cmp/
        [--beats 0.08,0.3,0.55,0.8,0.97]       relative positions (default), or
        [--at "ours=0.6,3.5,6.2;Teamble=8.1,25.2,52.8;iBanPay=2.8,12,30.1"]   exact seconds per film
        [--old old_cut.mp4]                     adds the previous cut as a column, labelled OLD

Writes cmp/sheet.jpg (rows = beats, columns = films, every tile the same size) and cmp/REPORT.md (the
numbers, then the gaps). Exit 0 always: the sheet is read by a person or the reviewing model side by side,
and the gaps are facts to fix, not a score. Needs ffmpeg, ffprobe, numpy, Pillow.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def probe(p):
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate',
                                   '-of', 'json', p], capture_output=True, text=True, check=True).stdout)
    v = next(s for s in j['streams'] if s['codec_type'] == 'video')
    n, d = v['r_frame_rate'].split('/')
    return float(j['format']['duration']), v['width'], v['height'], float(n) / float(d), any(s['codec_type'] == 'audio' for s in j['streams'])

def frames(p, fps=10, w=96, h=54):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps={fps},scale={w}:{h}:flags=area', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)

def cuts(p):
    o = subprocess.run(['ffmpeg', '-v', 'info', '-i', p, '-vf', "select='gt(scene,0.32)',showinfo", '-an', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r'pts_time:([\d.]+)', o)]

def loud(p):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = [(float(a), float(b)) for a, b in re.findall(r't:\s*([\d.]+)\s+TARGET.*?M:\s*(-?[\d.]+)', o)]
    g = lambda k: (re.findall(k + r':\s+(-?[\d.]+)', o) or ['nan'])[-1]
    top = max(m, key=lambda x: x[1]) if m else (float('nan'), float('nan'))
    quiet = sum(1 for _, v in m if v < -45) / max(1, len(m))
    return dict(I=float(g('I')), LRA=float(g('LRA')), peak=float(g('Peak')), loudest_at=top[0], silent_pct=100 * quiet)

def sfx(p):
    """Sound events the ear counts: onsets per minute (spectral flux peaks) and how far each one jumps above the bed.
    Dec 2026: the owner called a demo 'too loud, bad SFX' at 168 onsets/min and a +7 dB median lift; the references sat
    at 41-70/min and +3-4 dB."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    n, h = 512, 256
    if len(x) < n * 4: return dict(onsets_min=float('nan'), sfx_lift=float('nan'))
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::h] * np.hanning(n)
    S = np.abs(np.fft.rfft(fr, axis=1))
    flux = np.maximum(0, np.diff(np.log1p(S * 10), axis=0)).sum(axis=1)
    rms = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-9)
    thr = np.median(flux) * 3.0
    pk = [i for i in range(1, len(flux) - 1) if flux[i] > thr and flux[i] == flux[max(0, i - 8):i + 8].max()]
    lift = [rms[i + 1] - np.median(rms[max(0, i - 60):i + 1]) for i in pk]
    return dict(onsets_min=60 * len(pk) / (len(x) / 16000), sfx_lift=float(np.median(lift)) if lift else 0.0,
                sfx_lift_p90=float(np.percentile(lift, 90)) if lift else 0.0)

def harsh(p):
    """Harsh transients: how far the 2-6 kHz band jumps over its own 1 s running median, in 20 ms windows, plus true peak.
    Dec 2026: the owner got a headache on studio headphones from one snare/crash hit in a film whose loudness and
    onset numbers all passed. It sat +12.6 dB over its band median; iBanPay +11.3, Teamble +10.5 (p99 about +7.7)."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '32000', '-f', 's16le', '-'],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    n = 640
    if len(x) < n * 60: return dict(harsh_max=float('nan'), harsh_p99=float('nan'))
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / 32000); X[(f < 2000) | (f > 6000)] = 0
    b = np.fft.irfft(X, len(x))[:len(x) // n * n].reshape(-1, n)
    e = 20 * np.log10(np.sqrt((b ** 2).mean(axis=1)) + 1e-9)
    pad = np.pad(e, 25, mode='edge'); med = np.median(np.lib.stride_tricks.sliding_window_view(pad, 51), axis=1)
    ex = np.where(med > e.max() - 35, e - med, -99)  # only where a bed is playing: a hit out of silence is not harshness
    ex[:25] = ex[-25:] = -99                         # the first and last 0.5 s have no running median to compare with
    return dict(harsh_max=float(ex.max()), harsh_p99=float(np.percentile(ex[ex > -99], 99)), harsh_at=float(np.argmax(ex) * n / 32000))

def stats(p):
    dur, W, H, fps, has_a = probe(p)
    f = frames(p)
    luma = (0.2126 * f[..., 0] + 0.7152 * f[..., 1] + 0.0722 * f[..., 2])
    diff = np.abs(np.diff(luma, axis=0)).mean(axis=(1, 2)) if len(f) > 1 else np.zeros(1)
    rg, yb = f[..., 0] - f[..., 1], 0.5 * (f[..., 0] + f[..., 1]) - f[..., 2]
    colourful = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
    c = cuts(p)
    s = dict(duration=round(dur, 2), size=f'{W}x{H}', fps=round(fps, 2), cuts=len(c), cuts_per_10s=round(10 * len(c) / dur, 2),
             motion=round(float(diff.mean()), 2), still_pct=round(100 * float((diff < 0.6).mean()), 1),
             luma=round(float(luma.mean()), 1), black_pct=round(100 * float((luma.mean(axis=(1, 2)) < 25).mean()), 1),
             colourful=round(colourful, 1))
    s.update({k: round(v, 1) for k, v in (loud(p) if has_a else dict(I=float('nan'))).items()})
    if has_a: s.update({k: round(v, 1) for k, v in sfx(p).items()}); s.update({k: round(v, 1) for k, v in harsh(p).items()})
    if not has_a: s['audio'] = 'NONE'
    return s

def grab(p, t, w, h):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t):.3f}', '-i', p, '-frames:v', '1', '-vf',
                          f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x101214',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (w, h), raw) if len(raw) == w * h * 3 else Image.new('RGB', (w, h), (40, 0, 0))

def font(sz):
    for f in ['DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'arialbd.ttf']:
        try: return ImageFont.truetype(f, sz)
        except OSError: pass
    return ImageFont.load_default()

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--ours', required=True); a.add_argument('--old'); a.add_argument('--ref', action='append', default=[])
    a.add_argument('--out', required=True); a.add_argument('--beats', default='0.08,0.3,0.55,0.8,0.97'); a.add_argument('--at')
    a.add_argument('--tile', default='480x270')
    o = a.parse_args()
    films = [('OURS', o.ours)] + ([('OLD', o.old)] if o.old else []) + [tuple(r.split('=', 1)) for r in o.ref]
    os.makedirs(o.out, exist_ok=True)
    S = {n: stats(p) for n, p in films}
    at = {}
    if o.at:
        for part in o.at.split(';'):
            k, v = part.split('='); at['OURS' if k.lower() == 'ours' else 'OLD' if k.lower() == 'old' else k] = [float(x) for x in v.split(',')]
    rel = [float(x) for x in o.beats.split(',')]
    rows = max([len(v) for v in at.values()] + [len(rel)])
    tw, th = map(int, o.tile.split('x')); pad, head = 10, 34
    sheet = Image.new('RGB', (pad + len(films) * (tw + pad), head + rows * (th + pad + 18) + pad), (16, 18, 20))
    d = ImageDraw.Draw(sheet); f1, f2 = font(20), font(14)
    for c, (n, p) in enumerate(films):
        x = pad + c * (tw + pad); d.text((x, 8), n, fill=(240, 236, 228), font=f1)
        ts = at.get(n) or [r * S[n]['duration'] for r in rel]
        for r, t in enumerate(ts[:rows]):
            y = head + r * (th + pad + 18)
            sheet.paste(grab(p, t, tw, th), (x, y)); d.text((x, y + th + 2), f'{t:.2f} s', fill=(150, 158, 162), font=f2)
    sheet.save(os.path.join(o.out, 'sheet.jpg'), quality=88)

    refs = [n for n, _ in films if n not in ('OURS', 'OLD')]
    keys = ['duration', 'size', 'cuts_per_10s', 'motion', 'still_pct', 'luma', 'black_pct', 'colourful', 'I', 'LRA', 'peak', 'loudest_at', 'silent_pct',
            'onsets_min', 'sfx_lift', 'sfx_lift_p90', 'harsh_max', 'harsh_p99', 'harsh_at']
    L = ['# Reference gate', '', 'Rows are what the viewer feels. motion = mean frame-to-frame change (0-255 luma at 10 fps);',
         'still_pct = share of moments with no visible change; I/LRA/peak = EBU R128 of the mix.', '',
         '| metric | ' + ' | '.join(n for n, _ in films) + ' |', '|---|' + '---|' * len(films)]
    for k in keys: L.append(f'| {k} | ' + ' | '.join(str(S[n].get(k, '')) for n, _ in films) + ' |')
    gaps = []
    if refs:
        med = lambda k: float(np.median([S[n][k] for n in refs if isinstance(S[n].get(k), (int, float)) and S[n][k] == S[n][k]] or [np.nan]))
        us = S['OURS']
        if us['motion'] < 0.6 * med('motion'): gaps.append(f"motion {us['motion']} vs reference median {med('motion'):.2f}: the camera or the picture moves too little")
        if us['still_pct'] > med('still_pct') + 15: gaps.append(f"still moments {us['still_pct']}% vs {med('still_pct'):.0f}%: holds with nothing moving")
        if us.get('audio') == 'NONE': gaps.append('no audio track: references carry music and designed hits')
        elif us['I'] == us['I'] and us['I'] < med('I') - 4: gaps.append(f"mix {us['I']} LUFS vs {med('I'):.1f}: too quiet next to the references")
        if us.get('silent_pct', 0) > med('silent_pct') + 15: gaps.append(f"silence {us['silent_pct']}% of the film vs {med('silent_pct'):.0f}%")
        if us['colourful'] < 0.5 * med('colourful'): gaps.append(f"colourfulness {us['colourful']} vs {med('colourful'):.1f}: reads flat and grey")
        if us.get('onsets_min', 0) > 1.6 * med('onsets_min'): gaps.append(f"sound events {us['onsets_min']}/min vs {med('onsets_min'):.0f}: too many hits, every click is sounded")
        if us.get('sfx_lift', 0) > med('sfx_lift') + 2: gaps.append(f"sound events jump {us['sfx_lift']} dB over the bed vs {med('sfx_lift'):.1f}: SFX too loud against the music")
        if us.get('harsh_max', 0) > med('harsh_max') + 1: gaps.append(f"harsh hit at {us['harsh_at']} s: 2-6 kHz jumps {us['harsh_max']} dB over its bed vs {med('harsh_max'):.1f} in the references; tame it (de-ess the bus, lower that cue, soften the bed's snare/crash)")
        if us.get('harsh_p99', 0) > med('harsh_p99') + 1: gaps.append(f"bright transients p99 {us['harsh_p99']} dB vs {med('harsh_p99'):.1f}: the whole mix is spiky up top, tiring on headphones")
        if us.get('peak', -99) > -1: gaps.append(f"true peak {us['peak']} dBTP: keep it at or under -1")
    L += ['', '## Gaps against the references', ''] + ([f'- {g}' for g in gaps] or ['- none measured; now judge the sheet: would a stranger put OURS in the same league as each reference, beat by beat?'])
    L += ['', '## How to read the sheet', '',
          'Look along each row: is OURS showing a real product surface as large, as lit and as composed as the reference at the',
          'same story beat? Any row where it is not is a fix before anyone sees the cut. No number replaces this look.']
    open(os.path.join(o.out, 'REPORT.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[5:5 + len(keys) + 2])); print(*(['gaps:'] + gaps if gaps else ['gaps: none measured']), sep='\n  ')
    print('sheet ->', os.path.join(o.out, 'sheet.jpg'))

if __name__ == '__main__':
    sys.exit(main())
