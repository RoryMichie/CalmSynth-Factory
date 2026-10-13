# 909 Kick

The Roland TR-909's bass drum is built the other way round from the 808's. Where the 808 strikes a resonance and lets it ring, the 909 has an oscillator that sounds for as long as an envelope lets it, and a second envelope that sweeps the oscillator's pitch down from far above the note. That sweep is the whole idea: in a recording of the machine the first cycle is at 249 Hz and the note settles at 54 Hz a fifth of a second later, so what is heard is a thump that drops into a tone. The 909 adds a click of noise to the front, and its output stage holds the first fifty milliseconds level before the note falls away, which gives it its punch. Each is built here from the starting patch, and compared with a recording of the machine.

## 1. A triangle swept down

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The 909's oscillator makes a triangle-like wave, which the circuit rounds towards a sine. Measured against the recording, a triangle as it comes, nearly unrounded, has the harmonics the 909 has to within 3 dB through the eighth: the second harmonic 19 dB under the first, the third 29, the fourth 37. With key tracking at 0 the oscillator plays its own frequency, 53.8 Hz, whatever key is played.

```calmsynth
new "909 Kick.calmsynth"
replace WT1 saw
rename VA1 osc
setting osc shape triangle
setting osc "key tracking" 0
set osc frequency 53.8
```

The pitch envelope adds 236 Hz to that frequency at the start of each note and falls away exponentially, so the note begins at 290 Hz. Measured cycle by cycle, the 909's pitch above its note halves every 20 milliseconds, all the way down, which is an exponential fall reaching 60 dB in 0.2 seconds. The envelope plays one-shot so the length of the key does not cut the sweep short.

```calmsynth
insert envelope free
rename "free env1" "pitch env"
modulate "pitch env" level osc frequency 0 236
rename mod1 sweep
set "pitch env" attack 0
set "pitch env" sustain 0
setting "pitch env" "decay shape" exponential
set "pitch env" decay 0.2
setting "pitch env" mode one-shot
```

## 2. The shape and the fall

A lopsided shaper after the oscillator, driven only 1 dB with a bias of 0.15, adds the even harmonics a triangle lacks, the second above all. After it, a gain is the 909's VCA, and an envelope on its amplitude, multiplying from 0 to 1, lets the note fall exponentially, 60 dB in 0.62 seconds.

```calmsynth
insert "lopsided shaper" before "voice sum" audio
rename distortion1 shaper
set shaper drive 1
set shaper bias 0.15
insert gain before "voice sum" audio
rename gain1 VCA
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level VCA amplitude 0 1
set "amp env" attack 0
set "amp env" sustain 0
setting "amp env" "decay shape" exponential
set "amp env" decay 0.62
setting "amp env" mode one-shot
mono retrigger
```

Mono with retriggering starts the sweep and the fall afresh at every hit, as the machine's one circuit does.

## 3. Punch

In the recording the peaks of the first fifty milliseconds stay level, within half a dB, before the note begins to fall; an exponential fall alone starts falling at once. A soft clipper after the VCA, driven 9.5 dB, holds the loud start at its ceiling, and lets the note through untouched once it has fallen below. The note is level for its first few cycles and then falls, which is the 909's punch.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 punch
set punch drive 9.5
```

The punch, the amplitude envelope's time, and the shaper's drive and bias were set together by fitting them to the recording, which brought the heard difference from 5.4 dB on average to 3.7.

## 4. The click

The 909 mixes a short burst of noise into the front of the kick, the click its attack knob turns up. White noise through a high pass at 3 kHz, into a gain whose amplitude a fast envelope multiplies, falling 60 dB in 30 milliseconds, makes a tick that is over before the pitch has swept halfway. It goes into the punch with the oscillator, so the clipper hears both.

```calmsynth
insert "white noise" free
rename "free noise1" noise
insert "high pass" free
rename "free filter1" "click filter"
set "click filter" cutoff 3000
insert gain free
rename "free gain1" click
set click dB -18
connect noise audio "click filter" audio
connect "click filter" audio click audio
connect click audio punch audio
insert envelope free
rename "free env1" "click env"
modulate "click env" level click amplitude 0 1
set "click env" attack 0
set "click env" sustain 0
setting "click env" "decay shape" exponential
set "click env" decay 0.03
setting "click env" mode one-shot
```

At -18 dB the click brings the patch's air, above 5 kHz, to within 3 dB of the recording's in the first 50 milliseconds, where without it the patch was 4 dB short.

## 5. Velocity

An oscillator does not hear the velocity of itself, as a mallet does. The note's velocity goes into the VCA's dB and the click's, each from -12 dB at the softest to nothing at the hardest. A harder hit is louder and also drives the punch harder, so it is flatter and squarer at its front, as the 909's accent is.

```calmsynth
modulate note velocity VCA dB -12 0
modulate note velocity click dB -12 0
set "voice sum" dB 5
```

The voice sum's dB sets the patch's loudness for browsing.

## 6. Macros

Four macros: decay (macro 1), the 909's own decay knob; attack, its click; tune, which raises the note the sweep lands on; and drive, the punch pushed harder, for a kick that is all front.

Decay lengthens the amplitude's fall from 0.62 to 1.8 seconds. Attack raises the click by up to 12 dB. Tune raises the oscillator by up to 20 Hz, about six semitones, while the sweep still starts 236 Hz above wherever it lands. Drive pushes the punch 15 dB harder and takes the voice sum down 5 dB as it does.

```calmsynth
insert macro free
rename "free macro1" decay
modulate decay value "amp env" decay 0 1.2
modulate decay value "voice sum" dB 0 -3
insert macro free
rename "free macro1" attack
setting attack macro 2
modulate attack value click dB 0 12
insert macro free
rename "free macro1" tune
setting tune macro 3
modulate tune value osc frequency 0 20
insert macro free
rename "free macro1" drive
setting drive macro 4
modulate drive value punch drive 0 15
modulate drive value "voice sum" dB 0 -5
save "patches/drum/909 Kick CL.calmsynth"
```

## 7. The family

Each of these starts from 909 Kick and changes a few things.

### 7.1. 909 Kick Short

The decay knob turned down: the note falls 60 dB in 0.3 seconds, so the kick is the sweep and little after it, a tight kick for fast patterns. The attack macro's modulation of the click, mod7, reaches 9 dB rather than 12, as the shorter kick's click peaks nearer clipping. This was set against a short recording of the machine.

```calmsynth
load "patches/drum/909 Kick CL.calmsynth"
set "amp env" decay 0.3
set mod7 maximum 9
set "voice sum" dB 6.3
save "patches/drum/909 Kick Short CL.calmsynth"
```

### 7.2. 909 Kick Hard

The punch driven 20 dB and the click raised 10 dB: the front is flattened into something near a square for its first cycles, and the click cuts through, as a hard techno kick is.

```calmsynth
load "patches/drum/909 Kick CL.calmsynth"
set punch drive 20
set click dB -8
set "voice sum" dB 1
save "patches/drum/909 Kick Hard CL.calmsynth"
```

### 7.3. 909 Kick Deep

The note lowered to 45 Hz and the sweep made slower and narrower, from 180 Hz above, falling 60 dB in 0.3 seconds, with a longer fall: a rounder kick with more of its weight in the sub.

```calmsynth
load "patches/drum/909 Kick CL.calmsynth"
set osc frequency 45
set sweep maximum 180
set "pitch env" decay 0.3
set "amp env" decay 0.9
set "voice sum" dB 5
save "patches/drum/909 Kick Deep CL.calmsynth"
```
