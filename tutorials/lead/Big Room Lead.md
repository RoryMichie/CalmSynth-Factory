# Big Room Lead

The festival lead of big-room house, around 2013: a wide stack of detuned saws with hollow squares an octave above it, driven, with a big reverb behind, and a "zap" at the front of every note. The two ideas are the octave stack, which makes one note sound like a chord of saws and squares that fills a stadium, and a pitch envelope falling an octave in a few hundredths of a second, which gives each note a laser-like attack that cuts through the drums.

## 1. Saws below, squares above

A wavetable oscillator with a saw table and seven copies half a semitone out at the outermost: wider than a trance supersaw, as the style is. Beside it a second with a square table, every odd harmonic h at 1 / h, three copies a little detuned, an octave up. The squares have no even harmonics, so the octave above is heard as a hollow, reedy edge on top of the saws rather than as a second saw.

```calmsynth
new "Big Room Lead.calmsynth"
insert wavetable beside VA1
remove VA1
table harmonics WT1 "1 / h"
table rename WT1 saw
setting WT1 unison 7
set WT1 detune 0.5
setting WT1 "random phase" 1
insert wavetable beside WT1
table harmonics WT2 "if(h % 2 == 1, 1 / h, 0)"
table rename WT2 square
setting WT2 unison 3
set WT2 detune 0.2
setting WT2 "random phase" 1
set WT2 pitch 12
```

## 2. The amplitude envelope

A fast attack, a slight fall to a sustain of 0.8, and a release of 0.3 seconds.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" decay 0.4
set "amp env" sustain 0.8
set "amp env" release 0.3
```

## 3. The zap

A second envelope, with no attack and no sustain, falls exponentially, 60 dB in 0.12 seconds, and adds up to 12 semitones to both oscillators' pitch. Each note starts an octave up and drops into tune: halfway there in about 5 milliseconds, all but there by 50. Too quick to be heard as a slide, it is heard as a bright "zap" welded to the front of the note.

```calmsynth
insert envelope free
rename "free env1" "zap env"
setting "zap env" "decay shape" exponential
set "zap env" attack 0
set "zap env" decay 0.12
set "zap env" sustain 0
modulate "zap env" level WT1 pitch 0 12
rename mod2 "zap depth"
modulate "zap env" level WT2 pitch 0 12
rename mod2 "high zap depth"
```

## 4. Drive, low cut, and reverb

A soft clipper driven 8 dB glues the saws and squares into one sound and holds down the peaks their random phases make. A high pass at 180 Hz takes the low end out, where the lead would fight the kick and the bass. A lush reverb with a 3.5-second decay, mixed in at 0.15, gives the stadium; it is modest by default, and a macro brings in more.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 8
insert "high pass" before "voice sum" audio
rename filter1 "low cut"
set "low cut" cutoff 180
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.15
set reverb decay 3.5
set "voice sum" dB -4
```

## 5. Macros

Zap, the main gesture, adds up to another octave to the zap's depth, two octaves in all, for a harder laser. Drive adds up to 12 dB of drive. Space adds to the reverb's mix and raises the voice sum to keep the loudness.

```calmsynth
insert macro free
rename "free macro1" zap
modulate zap value "zap depth" maximum 0 12
modulate zap value "high zap depth" maximum 0 12
insert macro free
rename "free macro1" "drive amount"
setting "drive amount" macro 2
modulate "drive amount" value drive drive 0 12
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb mix 0 0.25
modulate space value "voice sum" dB 0 2.5
save "patches/lead/Big Room Lead CL.calmsynth"
```

## 6. The family

Each starts from Big Room Lead and changes a few things.

### 6.1. Big Room Stab

No sustain, the note falling away in 0.25 seconds: the lead as a stab for the offbeat chords and short hooks of a drop.

```calmsynth
load "patches/lead/Big Room Lead CL.calmsynth"
set "amp env" sustain 0
set "amp env" decay 0.25
set "voice sum" dB 1
save "patches/pluck/Big Room Stab CL.calmsynth"
```

### 6.2. Big Room Screech

The soft clipper made a wavefolder and driven harder, and the zap slower, falling over 0.3 seconds: the saws fold into a screaming, metallic edge and each note dives in from above audibly, the harder, "screech" end of the style.

```calmsynth
load "patches/lead/Big Room Lead CL.calmsynth"
setting drive shape fold
set drive drive 10
set "zap env" decay 0.3
set "voice sum" dB -4
save "patches/lead/Big Room Screech CL.calmsynth"
```

### 6.3. Big Room Lead Pumped

The sidechain pump of Pumping Saw Bass on the lead: an MSEG drawn as a sidechain's gain curve, a duck in 0.01 seconds, a straight recovery in dB over 0.3, and a hold, 0.5 seconds in all, one crotchet with tempo sync on. It modulates the voice sum's dB from -10 to 0, so the lead ducks on every beat as if the kick were keyed into it, and starts its loop afresh when a note follows silence.

```calmsynth
load "patches/lead/Big Room Lead CL.calmsynth"
insert mseg free
rename "free MSEG1" pump
setting pump "tempo sync" on
setting pump retrigger "first note"
setting pump range "0 to 1"
setting pump points 3
set pump "point 1 start" 1
set pump "point 1 length" 0.01
set pump "point 2 start" 0
set pump "point 2 length" 0.3
set pump "point 3 start" 1
set pump "point 3 length" 0.19
modulate pump audio "voice sum" dB -10 0
set "voice sum" dB -1
save "patches/lead/Big Room Lead Pumped CL.calmsynth"
```
