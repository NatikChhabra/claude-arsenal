#!/usr/bin/env python3
"""tone_match.py: rank TONE3000 captures against the guitar on a record, by measurement, before favouriting any.

    uv run --with librosa --with soundfile --with torch --with neural-amp-modeler python tone_match.py \
        --ref stem.wav --from 0 --to 12.6 --tone <slug> [--tone <slug> ...] [--di di.wav] [--work DIR]
    uv run --with librosa --with soundfile python tone_match.py --selftest

  --ref    the record's guitar: separate it first (demucs -n htdemucs_6s, take guitar.wav) and pick a stretch where
           the guitar part you want plays (a solo intro is ideal).
  --tone   a TONE3000 tone slug, the part after /tones/ in its URL (e.g. marshall-jmp-50-lead-1969-plexi-a2-65578).
           Every model in the tone is fetched (public files endpoint, no sign-in) and rendered.
  --di     a dry guitar take to push through every model. Default: a plucked-string DI that plays the melody
           pitch-tracked from --ref, so every candidate plays the same notes as the record.

Prints, for the record and for each model, then a ranked list (closest first):
  up       median level of harmonics 5-10 against the fundamental on sustained notes, dB. The gain measure:
           about -30 clean, -20 edge of breakup, -15 crunch, -10 classic rock lead, above -6 high gain.
  tail     harmonics 8-10, dB (fizz). tilt  band levels 1-2k / 2-4k / 4-8k against 400-1000 Hz, dB.
  dyn      90th minus 20th percentile loudness while playing, dB (low = compressed, sustaining).
Score = |up| + |tail| + 0.5*|dyn| + 0.25*|tilt 4-8k| differences. Gain (up, tail) matters most because the
capture fixes it; brightness can be moved with the amp's EQ, the pickup and the tone knob, so it weighs less.
Limits: the default DI is synthetic and level -12 dBFS peak, so treat the ranking as relative, not absolute; the
record's mix EQ and reverb also sit in its numbers. Read-only on inputs. Exit 0, or 1 on a failed selftest.
"""
import argparse, json, os, re, subprocess, sys, types

T3 = "https://www.tone3000.com"


def models_for(slug, work):
    """List (id, name, file) for a tone and download each .nam into work/models."""
    html = subprocess.run(["curl", "-sL", f"{T3}/tones/{slug}"], capture_output=True, text=True).stdout
    html = html.replace('\\"', '"')
    found = list(dict.fromkeys(re.findall(r'\{"id":(\d+),"name":"([^"]*)","model_url":"r2://models/([^"]+\.nam)"', html)))
    os.makedirs(os.path.join(work, "models"), exist_ok=True)
    out = []
    for mid, name, fname in found:
        p = os.path.join(work, "models", f"{mid}.nam")
        if not os.path.exists(p):
            subprocess.run(["curl", "-sL", "-o", p, f"{T3}/api/files/models/{mid}/{fname}"], check=True)
        out.append((slug, mid, name, p))
    return out


def load_model(path):
    sys.modules.setdefault("tkinter", types.ModuleType("tkinter"))   # nam imports tkinter for its trainer GUI
    from nam.models import init_from_nam
    d = json.load(open(path))
    sr = d.get("sample_rate", 48000)
    if d.get("architecture") == "SlimmableContainer":                  # A2: sizes inside one file, take the full one
        d = sorted(d["config"]["submodels"], key=lambda s: s["max_value"])[-1]["model"]
    return init_from_nam(d), sr


def render(model_path, x, sr):
    import torch, librosa
    m, msr = load_model(model_path)
    xx = librosa.resample(x, orig_sr=sr, target_sr=msr) if sr != msr else x
    with torch.no_grad():
        return m(torch.tensor(xx, dtype=torch.float32)).numpy(), msr


def melody_di(ref, sr, seconds):
    """Plucked-string DI playing the melody pitch-tracked from the reference, peak -12 dBFS."""
    import numpy as np, librosa
    f0, vf, _ = librosa.pyin(ref, fmin=300, fmax=1100, sr=sr, frame_length=4096, hop_length=480)
    t = librosa.times_like(f0, sr=sr, hop_length=480)
    midi = np.where(vf, np.round(librosa.hz_to_midi(np.nan_to_num(f0, nan=1.0))), 0)
    notes, cur = [], None
    for i, m in enumerate(midi):
        if cur and m == cur[0]:
            cur[2] = t[i]
            continue
        if cur and cur[2] - cur[1] > 0.12:
            notes.append(cur)
        cur = [m, t[i], t[i]] if m > 0 else None
    if cur:
        notes.append(cur)
    out, rng = np.zeros(int((seconds + 1) * sr)), np.random.default_rng(0)
    for m, a, b in notes:
        n_per = int(sr / librosa.midi_to_hz(m))
        buf = np.convolve(rng.uniform(-1, 1, n_per), np.ones(3) / 3, "same")
        n = int((max(b - a, 0.2) + 0.3) * sr)
        s = np.empty(n)
        for i in range(n):                                             # Karplus-Strong string
            v = buf[i % n_per]
            s[i] = v
            buf[i % n_per] = 0.4985 * (v + buf[(i + 1) % n_per])
        s *= np.minimum(1, np.linspace(1, 0, n) * 4)
        st = int(a * sr)
        out[st:st + n] += s[:max(0, len(out) - st)]
    return out / (abs(out).max() + 1e-9) * 10 ** (-12 / 20)


def feats(y, sr):
    import numpy as np, librosa
    y = y / (abs(y).max() + 1e-9)
    S = np.abs(librosa.stft(y, n_fft=4096, hop_length=1024)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=4096)
    rms = np.sqrt(S.sum(0))
    L = 10 * np.log10(S[:, rms > np.percentile(rms, 40)].mean(1) + 1e-12)
    band = lambda a, b: float(L[(f >= a) & (f < b)].mean())
    ref = band(400, 1000)
    tilt = [round(band(a, b) - ref, 1) for a, b in [(1000, 2000), (2000, 4000), (4000, 8000)]]
    r = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    rdb = 20 * np.log10(r[r > r.max() * 0.05] + 1e-9)
    dyn = round(float(np.percentile(rdb, 90) - np.percentile(rdb, 20)), 1)
    f0, vf, vp = librosa.pyin(y, fmin=150, fmax=1000, sr=sr, frame_length=4096, hop_length=1024)
    A, prof = np.sqrt(S), []
    for i in np.where(vf & (vp > 0.6))[0]:
        if i >= A.shape[1]:
            continue
        h = []
        for k in range(1, 11):
            sel = (f > k * f0[i] * 0.97) & (f < k * f0[i] * 1.03)
            h.append(A[sel, i].max() if sel.any() and k * f0[i] < sr / 2 - 200 else 0)
        if h[0] > 0:
            prof.append(20 * np.log10(np.array(h) / h[0] + 1e-6))
    if not prof:
        return dict(up=None, tail=None, tilt=tilt, dyn=dyn, notes=0)
    p = np.median(prof, 0)
    return dict(up=round(float(p[4:10].mean()), 1), tail=round(float(p[7:10].mean()), 1), tilt=tilt, dyn=dyn,
                notes=len(prof))


def score(a, b):
    if a["up"] is None or b["up"] is None:
        return 999.0
    return round(abs(a["up"] - b["up"]) + abs(a["tail"] - b["tail"]) + 0.5 * abs(a["dyn"] - b["dyn"])
                 + 0.25 * abs(a["tilt"][2] - b["tilt"][2]), 1)


def selftest():
    import numpy as np
    sr = 22050
    t = np.arange(sr * 2) / sr
    clean = 0.5 * np.sin(2 * np.pi * 440 * t)
    driven = np.tanh(8 * clean)
    fc, fd = feats(clean, sr), feats(driven, sr)
    ok = fc["up"] is not None and fd["up"] is not None and fd["up"] > fc["up"] + 10
    print("selftest", "PASS" if ok else "FAIL", fc["up"], fd["up"])
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref"); ap.add_argument("--from", dest="t0", type=float, default=0.0)
    ap.add_argument("--to", dest="t1", type=float); ap.add_argument("--tone", action="append", default=[])
    ap.add_argument("--di"); ap.add_argument("--work", default="tone_match_work"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    import librosa, soundfile as sf
    sr = 48000
    ref, _ = librosa.load(a.ref, sr=sr, mono=True, offset=a.t0, duration=(a.t1 - a.t0) if a.t1 else None)
    fr = feats(ref, sr)
    print("record".ljust(48), fr)
    if a.di:
        di, _ = librosa.load(a.di, sr=sr, mono=True)
    else:
        di = melody_di(ref, sr, len(ref) / sr)
        os.makedirs(a.work, exist_ok=True)
        sf.write(os.path.join(a.work, "melody_di.wav"), di, sr)
    rows = []
    for slug in a.tone:
        for slug_, mid, name, path in models_for(slug, a.work):
            y, msr = render(path, di, sr)
            fm = feats(y, msr)
            rows.append((score(fr, fm), name, slug_, fm))
            print(name[:48].ljust(48), fm)
    print("\nRanked, closest to the record first:")
    for s, name, slug, fm in sorted(rows):
        print(f"{s:6.1f}  {name}  ({slug})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
