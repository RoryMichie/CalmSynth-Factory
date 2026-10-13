# Resampled Growl

A resampled growl is played from a wavetable that is itself a recording of a moving sound, a period to a frame, and it is played by one LFO that restarts with every note and moves everything at once: where in the table the oscillator reads, a filter that turns from low pass through band pass to high pass as it opens, a sub that rises as the filter takes the bottom away, and two EQ bells that move against each other. This tutorial makes the table by resampling, then builds the instrument around it, as the seven resampled-growl presets measured in studies/growl-and-acid.md are built.

## 1. A saw through a chorus of seven

The table starts as a saw, for its even harmonics as well as its odd. After the voices, a unison effect of seven delayed copies, each delay swinging slowly by up to 19.7 ms (Serum's Hyper, at the settings the presets keep): every copy is the saw at a slightly moving pitch, and their sum is a comb whose notches slide across the harmonics. The slow swing moves the low harmonics hardly at all and the high ones a great deal, and because a notch is wider than one harmonic, neighbouring harmonics rise and fall together: the table's "watery" movement is broad shapes drifting through the spectrum, not each harmonic flickering on its own. A saw LFO, synced at a quarter hertz, falls from the table's last frame to its first over two bars on the frame input; with one frame in the table it does nothing yet.

```calmsynth
table harmonics WT1 "2 / (pi * h)" --phase 0
setting WT1 interpolation crossfade
insert saw free --name ramp
voicing ramp per-voice
setting ramp retrigger "every note"
setting ramp "tempo sync" on
set ramp frequency 0.25
modulate ramp audio WT1 frame 1 0
insert "unison effect" before master audio --name hyper
setting hyper copies 7
set hyper depth 19.74
set hyper rate 0.09
```

## 2. Four passes

Each resample plays a held F0 for a bar at a rate where a period is exactly a frame, and keeps the 256 periods as the new table: the sound as it moved, period by period. Under the falling ramp, each pass plays half of the table before it backwards at half speed, through the chorus again. The churn does not grow without end: halving the old table's speed halves its movement, and after two passes the table's movement settles. What the passes add is depth: each folds new shapes into the frames, the level of a typical harmonic moving 6 dB across the table after one pass and 11 dB after four. The chorus runs for a few seconds of silence before each pass, a length drawn from the seed, so each pass meets its sweep at another place; the table is brought to full scale as a whole, so its frames keep their levels against one another, and it keeps its fundamental.

```calmsynth
table resample WT1 --normalize table --pre-roll 2-8 --seed 1
table resample WT1 --normalize table --pre-roll 2-8 --seed 2
table resample WT1 --normalize table --pre-roll 2-8 --seed 3
table resample WT1 --normalize table --pre-roll 2-8 --seed 4
remove ramp
remove hyper
```

`table history WT1` reads it back: an equivalent detune of 3.2 cents, coherence from frame to frame of 0.98 in harmonics 16 to 31 and 0.67 in 64 to 127, lumpiness 2.7 dB, a slope of 4.9 dB an octave. The preset tables measure 3.0 to 4.7 cents, 0.93 to 0.98 and 0.38 to 0.75, 1.7 to 2.2 dB, and 4.3 dB an octave. What makes it watery is a further measure: the level of each harmonic, followed across the frames, rises and falls together with its neighbours', a correlation of 0.66 between neighbouring harmonics from the 32nd to the 63rd, against 0.63 to 0.81 in the presets' tables; a table made the same way with a unison of eight detuned copies in place of the chorus measures 0.1 there, each harmonic flickering alone, and sounds steadier and duller beside it.

## 3. The key moves the vowel down

The remap warp with a flat curve reads only part of each cycle, around its middle, and plays that part as the whole: every feature of the wave moves down by that share, and a small buzz is left where the cycle jumps back. A map from the key sets the share: nothing at C1 and below, rising to read only 0.19 of the cycle at C3, so a higher note keeps the weight of a low one instead of thinning out. The spectral warp "vocode" holds formants still in hertz by another road, without the buzz; the remap is what the presets use, and the buzz is part of their sound.

```calmsynth
mono retrigger
setting WT1 "warp mode" "remap once"
set WT1 "remap point 1 start" 0.5
set WT1 "remap point 2 start" 0.5
insert map free --name "key curve"
setting "key curve" entries 4
setting "key curve" lookup linear
set "key curve" "entry 1 in" -69
set "key curve" "entry 1 out" 0
set "key curve" "entry 2 in" -45
set "key curve" "entry 2 out" 0
set "key curve" "entry 3 in" -21
set "key curve" "entry 3 out" 0.81
set "key curve" "entry 4 in" 58
set "key curve" "entry 4 out" 1
modulate note key "key curve" in -69 58
modulate "key curve" out WT1 warp 0 1
```

## 4. The growl LFO

One MSEG, half a bar, from each note: a stroke to the top in a twentieth of the cycle, a dip to 0.4, a second rise to 0.9, and a fall to nothing. It moves the oscillator's frame through a fifth of the table. A second MSEG, two bars, rises slowly through half the table, so a held note keeps travelling to new vowels.

```calmsynth
insert mseg free --name growl
voicing growl per-voice
setting growl range "0 to 1"
setting growl retrigger "every note"
setting growl "tempo sync" on
setting growl "edge smoothing" none
setting growl points 5
set growl "point 1 start" 0
set growl "point 1 length" 0.0533
setting growl "point 1 curve" curved
set growl "point 1 halfway" 0.288
set growl "point 2 start" 1
set growl "point 2 length" 0.1867
setting growl "point 2 curve" linear
set growl "point 3 start" 0.406
set growl "point 3 length" 0.4578
setting growl "point 3 curve" curved
set growl "point 3 halfway" 0.254
set growl "point 4 start" 0.888
set growl "point 4 length" 0.3022
setting growl "point 4 curve" curved
set growl "point 4 halfway" 0.722
set growl "point 5 start" 0
set growl "point 5 length" 0.00001
insert mseg free --name drift
voicing drift per-voice
setting drift range "0 to 1"
setting drift retrigger "every note"
setting drift "tempo sync" on
setting drift "edge smoothing" none
setting drift points 3
set drift "point 1 start" 0
set drift "point 1 length" 4
setting drift "point 1 curve" curved
set drift "point 1 halfway" 0.724
set drift "point 2 start" 1
set drift "point 2 length" 0.00001
set drift "point 3 start" 0
set drift "point 3 length" 0.00001
modulate growl audio WT1 frame 0 0.211
modulate drift audio WT1 frame 0 0.52
```

## 5. The filter turns as it opens

The table goes 10.4 dB down into two state-variable stages, whose input is a soft clip, so that it saturates as much as it should and no more. Each stage's response is a morph of low pass, band pass, and high pass. The growl moves the cutoff from 48 Hz to 1 kHz, evenly in octaves through a function, and the morph from low pass to high pass on the same stroke. At the bottom of the stroke the growl is a low pass near 50 Hz, almost silent; at the top it is a high pass near 1 kHz with a resonant peak at the cutoff from the first stage's Q of 2.3. The mouth opening is both together: the peak climbs while the harmonics under it fall away. The voice sum is set to full level, as the effects after it expect.

```calmsynth
insert gain before "voice sum" audio --name "table level"
set "table level" dB -10.4
insert chamberlin before "voice sum" audio --name "growl filter"
insert chamberlin before "voice sum" audio --name "growl filter 2"
setting "growl filter" response "low band high"
setting "growl filter 2" response "low band high"
set "growl filter" Q 2.3
set "growl filter 2" Q 0.95
set "growl filter" cutoff 0
set "growl filter 2" cutoff 0
insert function free --name "cutoff curve"
setting "cutoff curve" formula "48 * 2 ^ (4.38 * x)"
modulate growl audio "cutoff curve" x 0 1
modulate "cutoff curve" out "growl filter" cutoff 48 1000.3
modulate "cutoff curve" out "growl filter 2" cutoff 48 1000.3
modulate growl audio "growl filter" morph 0 1
modulate growl audio "growl filter 2" morph 0 1
insert envelope free --name amp
voicing amp per-voice
set amp attack 0.036
set amp "attack halfway" 0.266
set amp sustain 1
set amp release 0.015
modulate amp level "voice sum" amplitude 0 1
set "voice sum" amplitude 1
```

## 6. The sub rises as the bottom goes

A sine at the note, its level resting at nothing and opened by the growl, so the fundamental comes in as the high pass takes the table's bottom away. It joins after every effect, so the compressor and the clipper never touch it.

```calmsynth
insert sine free --name sub
voicing sub per-voice
setting sub "key tracking" 1
setting sub "edge smoothing" smooth
insert gain free --name "sub level"
voicing "sub level" per-voice
connect sub audio "sub level" audio
set "sub level" amplitude 0
modulate growl audio "sub level" amplitude 0 0.112 --name "sub swell"
combines "sub swell" adds
modulate amp level "sub level" amplitude 0 1 --name "sub env"
combines "sub env" multiplies
```

## 7. Two bells, a compressor, and a clipped bottom

After the voices: a three-band compressor that lifts the quiet bands and holds the loud; two bells, each about 10 dB up, the lower rising from 93 to 509 Hz with the growl and the wide upper one falling from 20 kHz to 6.3 kHz, a second resonance climbing as a presence lift comes down; and beside the dry sound, a hard-clipped copy low-passed at 203 Hz and mixed in under it, so the bottom saturates and the top stays clean. The sub joins at the output.

```calmsynth
insert "three band" before master audio --name OTT
set OTT "low threshold" -25.5
set OTT "mid threshold" -27.4
set OTT "high threshold" -37.9
set OTT ratio 4
set OTT attack 0.09
set OTT release 0.09
insert bell before master audio --name "low bell"
set "low bell" gain 10.5
set "low bell" Q 1.56
set "low bell" frequency 0
insert function free --name "low bell path"
setting "low bell path" formula "93 * 5.47 ^ x"
modulate growl audio "low bell path" x 0 1
modulate "low bell path" out "low bell" frequency 93 508.7
insert bell before master audio --name "high bell"
set "high bell" gain 10.7
set "high bell" Q 0.22
set "high bell" frequency 0
insert function free --name "high bell path"
setting "high bell path" formula "20000 * 0.314 ^ x"
modulate growl audio "high bell path" x 0 1
modulate "high bell path" out "high bell" frequency 6280 20000
insert gain before master audio --name output
insert "dry wet" before output audio --name "clip mix"
insert "soft clipper" free --name clip
setting clip shape hard
set clip drive 12.35
connect "high bell" audio clip audio
insert chamberlin free --name "clip low pass"
set "clip low pass" cutoff 203
set "clip low pass" Q 0.733
connect clip audio "clip low pass" audio
insert gain free --name "clip level"
set "clip level" dB -12.04
connect "clip low pass" audio "clip level" audio
connect "clip level" audio "clip mix" wet
set "clip mix" "dry level" 0.80
set "clip mix" "wet level" 0.445
connect "sub level" audio output audio
```

## 8. Macros

Vowel moves the window through the table, up to 0.3 of it, to another set of shapes; grit drives the clipper 12 dB harder and raises the clipped bottom from under the dry to equal with it. Last, a ceiling, as the pack's other patches have: a soft clipper with no drive, which bends only what comes near full scale, and 5 dB off after it, both playing for all voices.

```calmsynth
insert macro free --name vowel
modulate vowel value WT1 frame 0 0.3
insert macro free --name grit
setting grit macro 2
modulate grit value "clip mix" "wet level" 0 0.555
modulate grit value clip drive 0 12
set output dB 12
insert "soft clipper" before master audio --name ceiling
voicing ceiling global
set ceiling drive 0
insert gain before master audio --name trim
voicing trim global
set trim dB -5
save "patches/dubstep essentials/Resampled Growl CL.calmsynth"
```

## 9. The family

### 9.1. Resampled Growl Echo

Two effects the presets move with the stroke. A sixteenth-note echo on each side, band-passed 605 Hz to 1.5 kHz, one repeat each, whose wet falls from 0.73 to almost nothing as the growl rises: the echoes fill the gaps between strokes and duck under them. And a flanging comb before the compressor, as loud as the dry sound, tuned 416 Hz and falling to 255 Hz as the growl rises: a second, metallic set of notches sliding down under the table's own.

```calmsynth
load "patches/dubstep essentials/Resampled Growl CL.calmsynth"
insert supertap free --name echo
setting echo "tempo sync" on
setting echo taps 2
set echo dry -120
set echo "tap 1 pan" -1
set echo "tap 2 pan" 1
set echo "tap 1 time" 0.1242
set echo "tap 2 time" 0.1266
set echo "tap 1 level" 0
set echo "tap 2 level" 0
set echo "tap 1 feedback" -146
set echo "tap 2 feedback" -146
setting echo "tap 1 filter" band
setting echo "tap 2 filter" band
set echo "tap 1 low cut" 605
set echo "tap 2 low cut" 605
set echo "tap 1 high cut" 1479
set echo "tap 2 high cut" 1479
insert "dry wet" before "low bell" audio --name "echo mix"
connect OTT audio echo audio
connect echo audio "echo mix" wet
insert function free --name "echo wet path"
setting "echo wet path" formula "sin(pi * (0.651 - 0.579 * x) / 2) ^ 2"
modulate growl audio "echo wet path" x 0 1
insert function free --name "echo dry path"
setting "echo dry path" formula "1 - sin(pi * (0.651 - 0.579 * x) / 2) ^ 4"
modulate growl audio "echo dry path" x 0 1
set "echo mix" "wet level" 0
set "echo mix" "dry level" 0
modulate "echo wet path" out "echo mix" "wet level" 0.012736564 0.72839373
modulate "echo dry path" out "echo mix" "dry level" 0.4694426 0.99983776
insert "dry wet" before OTT audio --name "flanger mix"
set "flanger mix" "dry level" 0.5
set "flanger mix" "wet level" 1
insert "feedback comb" free --name flanger
setting flanger form flange
setting flanger "loop filter" both
set flanger feedback -0.49
set flanger filter 1.683
set flanger drive 9.16
set flanger dry 0.336
set flanger wet -0.5
set flanger frequency 0
insert function free --name "flanger path"
setting "flanger path" formula "416 * 0.6116 ^ x"
modulate growl audio "flanger path" x 0 1
modulate "flanger path" out flanger frequency 254.4 416
connect "voice sum" audio flanger audio
connect flanger audio "flanger mix" wet
save "patches/dubstep essentials/Resampled Growl Echo CL.calmsynth"
```

### 9.2. Resampled Growl Quarter

The growl LFO a quarter bar, rising slowly for 0.7 of it and falling fast: a yawning stroke that closes with a snap, twice as often.

```calmsynth
load "patches/dubstep essentials/Resampled Growl CL.calmsynth"
setting growl points 3
set growl "point 1 start" 0
set growl "point 1 length" 0.35
setting growl "point 1 curve" curved
set growl "point 1 halfway" 0.6
set growl "point 2 start" 1
set growl "point 2 length" 0.15
setting growl "point 2 curve" curved
set growl "point 2 halfway" 0.35
set growl "point 3 start" 0
set growl "point 3 length" 0.00001
save "patches/dubstep essentials/Resampled Growl Quarter CL.calmsynth"
```

### 9.3. Resampled Growl Turn

A second MSEG, half a bar from each note, nothing for its first half and full for its second, moves the window a quarter of the table further on: each stroke speaks one vowel and then, halfway, another.

```calmsynth
load "patches/dubstep essentials/Resampled Growl CL.calmsynth"
insert mseg free --name turn
voicing turn per-voice
setting turn range "0 to 1"
setting turn retrigger "every note"
setting turn "tempo sync" on
setting turn "edge smoothing" none
setting turn points 3
set turn "point 1 start" 0
set turn "point 1 length" 0.5
set turn "point 2 start" 1
set turn "point 2 length" 0.5
set turn "point 3 start" 0
set turn "point 3 length" 0.00001
modulate turn audio WT1 frame 0 0.25
save "patches/dubstep essentials/Resampled Growl Turn CL.calmsynth"
```
