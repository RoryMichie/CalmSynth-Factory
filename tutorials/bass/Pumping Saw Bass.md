# Pumping Saw Bass

The bass of big-room pop EDM in the manner of Zedd: two saws a little apart, played as chords in the low register, through a low pass that an envelope plucks open at every chord, and ducked on every beat as if a kick drum's sidechain compressor were pulling it down. The two ideas are the quick filter pluck, which gives each chord a bright front over a full body, and the pump, an MSEG drawn as a sidechain's gain curve, in time with the track, on the voice sum's dB.

## 1. Two saws

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The starting patch's saw, pitched 10 cents down, and a second saw beside it 10 cents up. Twenty cents apart, the two beat a few times a second: enough to sound like two analog oscillators, not so much that a chord of them turns sour.

```calmsynth
new "Pumping Saw Bass.calmsynth"
replace WT1 saw
set VA1 pitch -0.1
insert saw beside VA1
set VA2 pitch 0.1
```

## 2. The amplitude envelope

A quick attack, a short decay to a sustain of 0.75, so each chord has a slightly louder front, and a release of 0.12 seconds, short enough that chords played in rhythm stay separate.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" decay 0.3
set "amp env" sustain 0.75
set "amp env" release 0.12
```

## 3. The filter pluck

The ladder low pass at 24 dB an octave, resting at 1400 Hz, is bright enough that a chord's body keeps its saw edge. Its drive of 4 dB thickens the saws a little as they go in. A second envelope adds up to 6000 Hz to the cutoff and falls exponentially, 60 dB in 0.4 seconds, with no sustain: each chord starts wide open and settles to the rest within a tenth of a second or two, which is heard as a quick pluck at its front.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 1400
set filter drive 4
set filter Q 1
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 6000
rename mod2 "pluck depth"
setting "filter env" "decay shape" exponential
set "filter env" attack 0.001
set "filter env" decay 0.4
set "filter env" sustain 0
```

## 4. The pump

A sidechain compressor keyed from a kick drum pulls the bass down at every kick, fast, and lets it come back up over most of the beat. An MSEG can draw that gain curve and play it in time, with no kick at all. Inserted free it is a loop for all voices; its range of 0 to 1 puts a modulation's minimum at its lowest level.

The drawing is three points. Point 1 starts at 1 and falls to point 2, at 0, in 0.01 seconds: the duck. Point 2 rises in a straight line to point 3, at 1, over 0.3 seconds: the recovery. Point 3 holds at 1 for 0.19 seconds and loops back to point 1. The lengths add up to 0.5 seconds, which with tempo sync on is a crotchet at any tempo, one pump a beat.

Its retrigger is "first note": the loop starts from its beginning when a note is played after silence, and runs on through the phrase, so a phrase that starts on a beat keeps pumping on the beat.

The MSEG modulates the voice sum's dB from -10 to 0. Because the modulation is in dB, the straight line of the recovery is a straight line in dB, as a compressor's release is.

```calmsynth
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
rename mod2 "pump depth"
set "voice sum" dB -4
```

The patch is poly, as it comes, so chords can be played on it; it is voiced and leveled for chords of three notes, root, fifth and octave, in the second octave.

## 5. Macros

Pump amount, the main gesture (named so, since the MSEG already has the name pump), deepens the duck from 10 dB to 24 dB. Cutoff raises the filter's rest by up to 3000 Hz, from a bright bass to a bass that is all edge. Pluck lengthens the filter envelope by up to 0.6 seconds, so the pluck becomes a sweep.

```calmsynth
insert macro free
rename "free macro1" "pump amount"
modulate "pump amount" value "pump depth" minimum 0 -14
insert macro free
rename "free macro1" cutoff
setting cutoff macro 2
modulate cutoff value filter cutoff 0 3000
insert macro free
rename "free macro1" pluck
setting pluck macro 3
modulate pluck value "filter env" decay 0 0.6
save "patches/bass/Pumping Saw Bass CL.calmsynth"
```

## 6. The family

Each starts from Pumping Saw Bass and changes a few things.

### 6.1. Pumping Saw Bass Eighths

Every length in the drawing halved: two pumps a beat, the busier eighth-note pump of a festival drop.

```calmsynth
load "patches/bass/Pumping Saw Bass CL.calmsynth"
set pump "point 1 length" 0.005
set pump "point 2 length" 0.15
set pump "point 3 length" 0.095
save "patches/bass/Pumping Saw Bass Eighths CL.calmsynth"
```

### 6.2. Saw Chord Stab

No sustain on the amplitude, so each chord dies away in 0.35 seconds whether the key is held or not: a stab that leaves the gaps of a syncopated rhythm empty. A stab on the beat would be ducked at its very front, where the pluck is, so the pump's depth is set to nothing; the pump amount macro still brings it in, up to 14 dB, for stabs played between the beats.

```calmsynth
load "patches/bass/Pumping Saw Bass CL.calmsynth"
set "amp env" sustain 0
set "amp env" decay 0.35
set "pump depth" minimum 0
set "voice sum" dB -5.5
save "patches/bass/Saw Chord Stab CL.calmsynth"
```

### 6.3. Pumping Saw Bass Wide

A chorus after the voice sum, its two copies swinging slowly either side of 12 milliseconds, spreads the chords across the stereo field for a breakdown, where the bass need not sit in the middle of the mix. The chorus's copies partly cancel the saws' low harmonics in the middle, so the voice sum comes up 3.5 dB to keep the patch's loudness.

```calmsynth
load "patches/bass/Pumping Saw Bass CL.calmsynth"
insert chorus before master audio
set chorus1 mix 0.4
set "voice sum" dB -0.5
save "patches/bass/Pumping Saw Bass Wide CL.calmsynth"
```
