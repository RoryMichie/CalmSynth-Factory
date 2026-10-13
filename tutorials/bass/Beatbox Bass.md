# Beatbox Bass

A beatboxer's bass is two sounds from one mouth: a "b", the lips bursting open, which lands like a kick, and then the lips buzzing on a low "ooh" for the note. This patch builds both. A sine with a falling pitch envelope is the burst, and stays on as the note's floor; a square through a formant filter held on u, opened a little at each note and driven hard, is the buzz of the lips; and the buzz swells in just after the burst, so each note is "b-wooh".

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. An envelope on the voice sum's amplitude multiplies it from 0 to 1, falling over 0.4 seconds from the burst to a sustain of 0.6, and letting go in a tenth of a second.

```calmsynth
new "Beatbox Bass.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" decay 0.4
set "amp env" sustain 0.6
set "amp env" release 0.1
```

## 2. The lips

VA1 becomes a square, a hollow buzz of odd harmonics, and goes through a formant filter named the lips, resting on the vowel u: two formants close together at 350 and 600 Hz and little above, the "ooh" of nearly closed lips. A soft clipper after it, driven 20 dB, flattens the quiet vowel into a rasp, the sound of lips buzzing against each other rather than a voice singing.

```calmsynth
setting VA1 shape square
insert formant before "voice sum" audio
rename formant1 lips
set lips vowel 4
insert "soft clipper" before "voice sum" audio
rename distortion1 buzz
set buzz drive 20
```

## 3. Opening the lips

An envelope takes the vowel from u back toward i, adding 0 down to -2, and lets it fall back to u. Its attack of 60 ms opens the mouth as the buzz comes in (section 5), and its decay is exponential, 0.3 seconds to fall 60 dB, so it closes again over a tenth of a second: the "w" between "b" and "ooh".

```calmsynth
insert envelope free
rename "free env1" "lip env"
modulate "lip env" level lips vowel 0 -2
rename mod2 "lip depth"
setting "lip env" "decay shape" exponential
set "lip env" attack 0.06
set "lip env" decay 0.3
set "lip env" sustain 0
```

## 4. The burst

Insert a gain beside the buzz, so it goes to the voice sum too, and a sine before the gain's audio input. A third envelope adds 0 to 24 semitones to the sine's pitch and falls in 0.12 seconds, exponentially: the sine starts two octaves up and drops to the note, the thump of a kick drum and of lips bursting open. The modulation is named drop depth, for a macro to reach. The sine stays on after the drop as the note's fundamental, which the formant filter leaves out. The note's velocity sets the burst's level over 12 dB, so a harder note hits harder; the gain's rest of 2.4 dB puts a note at velocity 0.8 at 0 dB.

```calmsynth
insert gain beside buzz
rename gain1 "thump level"
insert sine before "thump level" audio
rename VA2 thump
insert envelope free
rename "free env1" "thump env"
modulate "thump env" level thump pitch 0 24
rename mod2 "drop depth"
setting "thump env" "decay shape" exponential
set "thump env" decay 0.12
set "thump env" sustain 0
modulate note velocity "thump level" dB -12 0
set "thump level" dB 2.4
```

## 5. The buzz after the burst

A beatboxer's lips buzz only once they have burst. A gain before the buzz's audio input, between the lips and the clipper, multiplied from 0 to 1 by an envelope with an attack of 60 ms, holds the buzz back until the thump has landed. The clipper's drive makes the swell quicker than 60 ms, as it brings the buzz to full level long before the gate is fully open.

```calmsynth
insert gain before buzz audio
rename gain1 "lip gate"
insert envelope free
rename "free env1" "lip swell"
modulate "lip swell" level "lip gate" amplitude 0 1
set "lip swell" attack 0.06
set "lip swell" sustain 1
```

## 6. Playing it as a bass

One note at a time, every note bursting afresh. The voice sum's dB sets the patch's loudness.

```calmsynth
mono retrigger
set "voice sum" dB -3
```

## 7. Macros

Three macros: buzz, up to 12 dB more drive on the lips; open, which opens the lips twice as far at each note, to a, and for longer, a wider "bwah"; and punch, which starts the burst a further octave up and lengthens its drop from 0.12 to 0.3 seconds, a deeper kick.

```calmsynth
insert macro free
rename "free macro1" "buzz amount"
modulate "buzz amount" value buzz drive 0 12
insert macro free
rename "free macro1" open
setting open macro 2
modulate open value "lip depth" maximum 0 -2
modulate open value "lip env" decay 0 0.6
insert macro free
rename "free macro1" punch
setting punch macro 3
modulate punch value "thump env" decay 0 0.18
modulate punch value "drop depth" maximum 0 12
save "patches/bass/Beatbox Bass CL.calmsynth"
```

## 8. The family

Each of these starts from Beatbox Bass and changes one thing.

### 8.1. Beatbox Bass Oh

The lips resting on o, more open: the formants at 400 and 800 Hz with the upper ones only 12 dB down, so the note is "b-woh", louder in the mids and easier to hear on small speakers.

```calmsynth
load "patches/bass/Beatbox Bass CL.calmsynth"
set lips vowel 3
set "voice sum" dB -2.5
save "patches/bass/Beatbox Bass Oh CL.calmsynth"
```

### 8.2. Beatbox Bass Hit

The amplitude falling to nothing, exponentially, 60 dB in 0.9 seconds, so most of each note is gone in a quarter of a second: a short "bum", a kick and a bass note at once, for one-shot beatbox lines. With the body short, the burst stands out more, so it comes down 4 dB.

```calmsynth
load "patches/bass/Beatbox Bass CL.calmsynth"
set "amp env" decay 0.9
set "amp env" sustain 0
setting "amp env" "decay shape" exponential
set "thump level" dB -1.6
set "voice sum" dB 4
save "patches/bass/Beatbox Bass Hit CL.calmsynth"
```

### 8.3. Beatbox Bass Saw

A saw in place of the square, every harmonic where the square had only the odd ones: the buzz fills in between, brighter and rougher, a lip buzz with the throat behind it.

```calmsynth
load "patches/bass/Beatbox Bass CL.calmsynth"
setting VA1 shape saw
set "voice sum" dB -2
save "patches/bass/Beatbox Bass Saw CL.calmsynth"
```
