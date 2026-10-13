# Airy Noise Pad

A pad made of breath: noise, tuned. A comb filter is a short delay fed back on itself, one period of the note long, so whatever goes in rings at the note and its harmonics; fed noise, it gives back a breathy, pitched hiss, somewhere between wind and a flute, and how long it rings decides which of the two it is nearer. A slow, chaotic wind of modulation moves its brightness so that it never sits still. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. The envelope and the noise

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A slow envelope, as for any pad; then replace VA1 with pink noise, which has equal power in every octave and so sounds even rather than hissy. The noise module is per voice and stereo, each side its own noise, so every note is wide from the start.

```calmsynth
new "Airy Noise Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1.2
set "amp env" sustain 1
set "amp env" release 3
replace VA1 "pink noise"
```

## 2. The comb tunes it

The comb, inserted before the voice sum's audio, follows the key: its delay is one period of the note. Its decay is how long its ringing takes to fall 60 dB. At 0.3 seconds the noise is pitched but still breathy; wholly wet, at a mix of 1, only the tuned noise is heard.

```calmsynth
insert comb before "voice sum" audio
set comb1 decay 0.3
set comb1 mix 1
```

Measured on a held C4, the comb's output reads as C4 with a periodicity of 0.96, its first sixteen harmonics within about 13 dB of each other: a bright, even tone made of noise.

## 3. Shaping the band

A high pass at 250 Hz takes the rumble out of the lowest notes, and a low pass at 5000 Hz, here called air, sets how much breath is on top.

```calmsynth
insert "high pass" before "voice sum" audio
rename filter1 "low cut"
set "low cut" cutoff 250
insert "low pass" before "voice sum" audio
rename filter1 air
set air cutoff 5000
```

## 4. Wind

The Lorenz module is a chaotic modulator: its outputs swing between two sides, lingering on each, never quite repeating. At a speed of 0.15 it moves over many seconds, like gusts. Its x output moves the air cutoff 3000 Hz either way, and its z output, which rises and falls in loops of its own, moves the comb's decay 0.15 seconds either way, so the tone comes in and out of focus as the brightness wanders.

```calmsynth
insert lorenz free
rename "free Lorenz1" wind
set wind speed 0.15
modulate wind x air cutoff -3000 3000
rename mod2 "gust depth"
modulate wind z comb1 decay -0.15 0.15
```

A harder note blows harder: the velocity opens the air by up to 2000 Hz more.

```calmsynth
modulate note velocity air cutoff 0 2000
```

## 5. Chorus and room

```calmsynth
insert chorus before master audio
set chorus1 mix 0.3
insert reverb before master audio
set reverb1 mix 0.2
set reverb1 decay 5
set "voice sum" dB -9.5
```

Measured over a chord held 12 seconds, the brightness wanders between about 900 Hz and 2.2 kHz at no steady rate, and the top octave, above 6 kHz, moves by 34 dB.

## 6. Macros

Tone, the main gesture, lengthens the comb's ringing, from breath toward a whistling, flute-like note; a comb that rings longer is louder, measured at 6.5 dB more at the top, so it lowers the voice sum as it goes. Air opens the low pass. Gusts deepens the wind's sweep of the air. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" tone
modulate tone value comb1 decay 0 1.2
modulate tone value "voice sum" dB 0 -6
insert macro free
rename "free macro1" "air amount"
setting "air amount" macro 2
modulate "air amount" value air cutoff 0 6000
insert macro free
rename "free macro1" gusts
setting gusts macro 3
modulate gusts value "gust depth" minimum 0 -2000
modulate gusts value "gust depth" maximum 0 2000
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Airy Noise Pad CL.calmsynth"
```

## 7. The family

Each of these starts from Airy Noise Pad and changes one thing or a few.

### 7.1. Breath Flute Pad

With the comb ringing for a second and a half, the noise becomes a tone with breath around it, a pan flute's or an ocarina's sound held as a chord. A longer ring is louder, so the voice sum comes down.

```calmsynth
load "patches/pad/Airy Noise Pad CL.calmsynth"
set comb1 decay 1.5
set "voice sum" dB -15
save "patches/pad/Breath Flute Pad CL.calmsynth"
```

### 7.2. Wind Pad

With only a third of the tuned noise mixed in and the wind blowing twice as fast, the pitch is a ghost in the wind: a texture that hints at a chord rather than playing it. The untuned noise is far quieter than the comb's ringing, so the voice sum comes up 7 dB.

```calmsynth
load "patches/pad/Airy Noise Pad CL.calmsynth"
set comb1 mix 0.35
set wind speed 0.3
set "voice sum" dB -2.5
save "patches/pad/Wind Pad CL.calmsynth"
```

### 7.3. Airy Noise Pad Hollow

With the comb's negative switch on, its feedback is turned over, and it rings only at the odd harmonics of a note an octave down: the breath becomes hollow and woody, a clarinet's colour, and the chord sits an octave lower. Measured, a C4 reads as C3, its even harmonics 18 to 26 dB under its odd ones.

```calmsynth
load "patches/pad/Airy Noise Pad CL.calmsynth"
setting comb1 negative on
save "patches/pad/Airy Noise Pad Hollow CL.calmsynth"
```
