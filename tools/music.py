#!/usr/bin/env python3
"""Telifsiz, koddan üretilen fon müziği. Her seed farklı tempo/ton/akor/melodi verir.
Kullanım: python3 tools/music.py SURE_SN SEED cikti.wav
"""
import sys
import numpy as np
import soundfile as sf

SR = 44100
PROGS = [
    [(0, [12, 16, 19]), (-5, [11, 14, 19]), (-3, [12, 16, 21]), (-7, [12, 17, 21])],   # I V vi IV
    [(-3, [12, 16, 21]), (-7, [12, 17, 21]), (0, [12, 16, 19]), (-5, [11, 14, 19])],   # vi IV I V
    [(0, [12, 16, 19]), (-3, [12, 16, 21]), (-7, [12, 17, 21]), (-5, [11, 14, 19])],   # I vi IV V
    [(-7, [12, 17, 21]), (0, [12, 16, 19]), (-5, [11, 14, 19]), (-3, [12, 16, 21])],   # IV I V vi
]
PENTA = [0, 2, 4, 7, 9, 12, 14, 16]


def main(dur, seed, out):
    rng = np.random.default_rng(seed)
    bpm = int(rng.choice([100, 106, 110, 114, 118, 122]))
    key = 48 + int(rng.integers(-3, 5))
    prog = PROGS[int(rng.integers(len(PROGS)))]
    beat = 60 / bpm
    n_total = int(SR * dur)
    L = np.zeros(n_total); R = np.zeros(n_total)

    def add(sig, t, pan=0.0, g=1.0):
        i = int(t * SR)
        if i >= n_total:
            return
        j = min(n_total, i + len(sig))
        s = sig[: j - i] * g
        L[i:j] += s * (1 - max(0, pan)); R[i:j] += s * (1 + min(0, pan))

    def env(n, a, d):
        t = np.arange(n) / SR
        return np.minimum(1, t / a) * np.exp(-t / d)

    def nf(m):
        return 440 * 2 ** ((m - 69) / 12)

    def kick():
        n = int(.35 * SR); t = np.arange(n) / SR
        f = 50 + 90 * np.exp(-t * 30)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)

    def clap():
        n = int(.25 * SR); t = np.arange(n) / SR
        x = np.convolve(rng.standard_normal(n), [1, -0.9], 'same')
        return x * np.exp(-t * 18) * 0.33

    def hat(open_=False):
        n = int((.18 if open_ else .05) * SR); t = np.arange(n) / SR
        x = np.diff(np.concatenate([[0], rng.standard_normal(n)]))
        return x * np.exp(-t * (15 if open_ else 70)) * 0.11

    def pluck(m, d=.35, g=.24):
        n = int(d * SR); t = np.arange(n) / SR; f = nf(m)
        s = np.sin(2*np.pi*f*t) + .5*np.sin(4*np.pi*f*t) + .25*np.sin(6*np.pi*f*t)
        return s * env(n, .004, .12) * g

    def pad(ms, d, g=.055):
        n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
        for m in ms:
            for det in (-0.08, 0.08):
                f = nf(m) * 2 ** (det / 12); s += 2 * ((t * f) % 1) - 1
        # tek kutuplu alçak geçiren filtre (vektörel)
        a = 0.06
        from scipy.signal import lfilter  # noqa
        y = lfilter([a], [1, -(1 - a)], s)
        e = np.minimum(1, t / .25) * np.minimum(1, (d - t) / .3)
        return y * e * g

    def bass(m, d, g=.32):
        n = int(d * SR); t = np.arange(n) / SR; f = nf(m)
        return (np.sin(2*np.pi*f*t) + .3*np.sin(4*np.pi*f*t)) * env(n, .005, .35) * g

    melody = [int(key + 24 + rng.choice(PENTA)) for _ in range(16)]
    bar = 4 * beat
    nb = int(dur / bar) + 1
    for b in range(nb):
        t0 = b * bar
        root, ch = prog[b % 4]
        add(pad([key + c for c in ch], bar), t0)
        intro = b < 1
        for k in range(4):
            tb = t0 + k * beat
            if not intro or k >= 2:
                add(kick(), tb, g=.9)
            if not intro and k in (1, 3):
                add(clap(), tb)
            for h in (0, .5):
                add(hat(h == .5 and k == 3), tb + h * beat, pan=.3 if h else -.3)
            add(bass(key + root - 12 + (0 if k % 2 == 0 else 12), beat * .9), tb + (0 if k % 2 == 0 else beat * .5))
        if 2 <= b < nb - 1:
            for k in range(4):
                m = melody[(b % 4) * 4 + k]
                add(pluck(m), t0 + k * beat, pan=.2)
                add(pluck(m + 12, .25, .07), t0 + k * beat + beat * .75, pan=-.3)
    mix = np.stack([L, R], 1)
    fade = int(1.5 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    mix /= np.max(np.abs(mix)) * 1.1
    sf.write(out, mix, SR)
    print(f"müzik: {bpm} BPM, ton {key}, seed {seed} -> {out}")


if __name__ == "__main__":
    main(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
