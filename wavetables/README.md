# Wavetables

The factory's wavetables, each a WAV of 2048-sample frames as Serum writes them, which CalmSynth, Serum, and Vital read. A patch embeds its own copy of a table, so nothing here is needed to play a patch; the files are for starting new ones. tools/provenance/ records where every embedded table came from.

Each table below is made by a tutorial, whose steps are the commands that make it, and the tutorial saves the file. Frames are numbered from 1; in a formula, `z` runs from 0 at the first frame made to 1 at the last, `h` is a harmonic's number, and `x` a sample's place in the cycle, from 0 up to 1.

## 1. Formula tables

### 1.1. Analog Shapes

4 frames: sine, triangle, saw, square, each at a sine's power (RMS 0.707). Harmonic formulas, phase 0, one frame each (tutorials/lead/Analog Morph Lead.md):

* frame 1: `h == 1`
* frame 2: `if(h % 2 == 1, sqrt(1.5) * 8 / (pi * h) ^ 2 * (-1) ^ ((h - 1) / 2), 0)`
* frame 3: `sqrt(1.5) * 2 / (pi * h)`
* frame 4: `if(h % 2 == 1, sqrt(0.5) * 4 / (pi * h), 0)`

### 1.2. PWM Sweep

64 frames: a pulse narrowing from a half (a square) to a tenth, every frame at RMS 1. Harmonic formula, phase 0.25 (tutorials/pad/PWM Strings.md):

    4 / (pi * h) * sin(pi * h * (0.5 - 0.4 * z)) / (2 * sqrt((0.5 - 0.4 * z) * (0.5 + 0.4 * z)))

### 1.3. Drawbar Registrations

5 frames, tonewheel organ registrations with the 16' as harmonic 1, each at RMS 0.707 and with random phases. Harmonic formulas, phase `rand`, one frame each (tutorials/key/Drawbar Organ.md):

* frame 1, 00 8000 000: `h == 2`
* frame 2, 83 8000 000: `((h == 1) + (h == 2) + (h == 3) * db(-15)) / sqrt(2 + db(-30))`
* frame 3, 88 8000 000: `if(h <= 3, 1, 0) / sqrt(3)`
* frame 4, 88 8888 000: `if(h <= 4 or h == 6 or h == 8, 1, 0) / sqrt(6)`
* frame 5, 88 8888 888: `if(h <= 4 or (h % 2 == 0 and h <= 12) or h == 16, 1, 0) / sqrt(9)`

### 1.4. CZ Phase Saw

64 frames: Casio CZ phase distortion, a cosine read through a phase bent at a knee d = 0.5 * 0.02 ^ z, from a cosine to a rounded saw; every frame at peak 1 and RMS 0.707. Wave formula (tutorials/key/CZ Phase Keys.md):

    cos(tau * if(x < 0.5 * 0.02 ^ z, x / 0.02 ^ z, 0.5 + 0.5 * (x - 0.5 * 0.02 ^ z) / (1 - 0.5 * 0.02 ^ z)))

### 1.5. CZ Resonance

64 frames: the CZ's resonance wave, a cosine 1 to 16 times the note, restarted each cycle under a falling window, its DC taken away; a resonant peak climbing four octaves. Wave formula (tutorials/pluck/CZ Reso Pluck.md):

    (1 - x) * cos(tau * 2 ^ (4 * z) * x) - (1 - cos(tau * 2 ^ (4 * z))) / (tau * 2 ^ (4 * z)) ^ 2

### 1.6. Hard Sync Sweep

64 frames: a saw hard-synced at a ratio climbing from 1 to 8, its DC taken away. A harmonic formula on frame 1, then a wave formula over all 64 reading frame 1 (tutorials/lead/Hard Sync Lead.md):

    harmonics, phase 0:  2 / (pi * h)
    wave, frames 1-64:   wave(x * 2 ^ (3 * z), 1) - frac(2 ^ (3 * z)) * (1 - frac(2 ^ (3 * z))) / 2 ^ (3 * z)

### 1.7. Odd Even Morph

32 frames: a saw's odd harmonics alone (a square), through the saw, to its even harmonics alone (a saw an octave up), crossfaded at equal power and held at the saw's RMS, 0.577. Harmonic formula, phase 0 (tutorials/pluck/Hollow Octave Pluck.md):

    if(h % 2 == 1, cos(pi / 2 * z), sin(pi / 2 * z)) * 2 / (pi * h) / sqrt(0.75 * cos(pi / 2 * z) ^ 2 + 0.25 * sin(pi / 2 * z) ^ 2)

## 2. Tables from our own renders

### 2.1. FM Piano Strike

256 frames: patches/key/80s FM Piano CL.calmsynth resampled, `table resample --seconds 0.75`, which plays F4 for 0.75 seconds, a period to each frame, each frame brought to its own peak of 1. Its strike's tine in the first quarter of the frames, decaying toward a near sine by the last. It keeps the piano's DC, up to 0.14; a DC blocker after the oscillator takes it away (tutorials/pad/Reverse Piano Pad.md). If the piano patch changes, this table changes with it when the tutorial is replayed.
