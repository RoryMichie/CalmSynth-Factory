# Split 808

A shaper on the whole note flattens the fundamental along with everything else: the harder it drives, the more the sub turns into a square, and a squared sub has less low end for its peak than a sine. Many of the commercial presets keep the two apart instead: a clean sine for the fundamental, and beside it a copy driven hard, with its own fundamental taken out, for the harmonics. Serum does it by sending its sub oscillator past the effects; here the voice sum's output is split into two paths after it. This tutorial builds that split and measures what it buys.

## 1. Two paths

The note leaves the voice sum by two paths. One goes straight to the output, the clean sub. The other goes through a hard clipper driven 24 dB, which clips the sine almost to a square, then a high pass at 120 Hz, which takes most of that square's fundamental away and keeps its odd harmonics, then a gain, which sets how loud the grit sits under the sub. Both paths meet at a gain called output, which sets the patch's loudness.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
insert "hard clipper" free
rename "free distortion1" grit
set grit drive 24
insert "high pass" free
rename "free filter1" "grit filter"
set "grit filter" cutoff 120
insert gain free
rename "free gain1" "grit level"
set "grit level" dB -15
connect "voice sum" audio grit audio
connect grit audio "grit filter" audio
connect "grit filter" audio "grit level" audio
connect "grit level" audio master audio
insert gain before master audio
rename gain1 output
```

## 2. What the split keeps

Measured on a held F1: the 3rd harmonic 13 dB under the fundamental, the 5th 17, the 7th 22, the 9th 28, every even one absent, as the clipper is symmetric. That is as much as the tube shaper's grit at the top of its travel, and the upper harmonics are stronger, falling as a square's do. But the crest factor stays at a sine's 3.0 dB where the tube's falls to 1.7, because the sub is untouched: the peak is the sine's, and the grit adds loudness above it without adding to it much. Through a high pass at 100 Hz the patch loses 7.6 LU, against the tube's 11 and the sine's 21.

## 3. The grit macro

The grit macro raises the grit level by up to 8 dB, until the 3rd harmonic is nearly as loud as the sub, and takes 5 dB off the output as it goes.

```calmsynth
insert macro free
rename "free macro1" "grit amount"
setting "grit amount" macro 4
modulate "grit amount" value "grit level" dB 0 8 --name "grit boost"
modulate "grit amount" value output dB 0 -5 --name "grit trim"
set output dB 0
save "patches/modern 808s/Split 808 CL.calmsynth"
```

## 4. The family

### 4.1. Split Fold 808

The grit path's clipper becomes a sine wavefolder: past full scale the wave folds back on itself, and with 18 dB of drive it folds several times a cycle. The harmonics it makes do not fall away steadily as a square's do; they bunch high, so the grit is a bright, glassy buzz over the sub: the 3rd to the 9th harmonics all sit about 41 dB under the fundamental, and the energy is higher up, where the 3rd of a square would be. The grit is 6 dB lower than the clipper's for the same loudness, and still the patch loses only 5.6 LU through the 100 Hz high pass.

```calmsynth
load "patches/modern 808s/Split 808 CL.calmsynth"
setting grit shape "sine fold"
set grit drive 18
set "grit level" dB -21
save "patches/modern 808s/Split Fold 808 CL.calmsynth"
```

### 4.2. Split Wide 808

The unison effect on the grit path alone: copies of the grit held sharp and flat by a few cents, spread across the stereo field. The sub stays in the middle, mono, as a club system wants it; only the harmonics are wide. The unison is all wet, with only 0.3 of the grit dry beside it, and its Dimension, a stereo delay, mixed in at half. The copies add, and peak together at the start of a deep drop, so the grit level comes down 7 dB, to -22. Measured on a held F1 the 3rd and 5th harmonics are 24 and 23 dB under the fundamental and the sides are 20 dB under the middle: the width is all in the harmonics, where the commercial presets with width sit at about 12 dB with louder grit. Every other patch here is mono.

```calmsynth
load "patches/modern 808s/Split 808 CL.calmsynth"
insert unison before "grit level" audio
set unison1 wet 1
set unison1 dry 0.3
set unison1 "dimension mix" 0.5
set "grit level" dB -22
save "patches/modern 808s/Split Wide 808 CL.calmsynth"
```

### 4.3. Split Tonal 808

The grit raised 18 dB and its high pass moved down to 100 Hz, so the 3rd harmonic is 7 dB louder than the fundamental and the 5th 2 dB louder: the note reads as its twelfth, a fifth above the octave, with the sub under it. This is the tonal family of the presets, and it loses half a LU through the 100 Hz high pass, nothing. A square through a high pass has spikes at its edges, so the crest factor rises to 9 dB, and the output comes down 14 dB to keep the peak under the library's limit; the grit macro has less room, 3 dB.

```calmsynth
load "patches/modern 808s/Split 808 CL.calmsynth"
set "grit level" dB 3
set "grit filter" cutoff 100
set output dB -14
set "grit boost" maximum 3
set "grit trim" maximum -3
save "patches/modern 808s/Split Tonal 808 CL.calmsynth"
```
