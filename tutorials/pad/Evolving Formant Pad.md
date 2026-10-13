# Evolving Formant Pad

A pad that changes while it is held: the note starts round, a bright resonance climbs slowly through its harmonics like a vowel opening, and falls back, never quite repeating against the slow sway laid over it. This is the wavetable pad of the Waldorf PPG and Microwave and of every modern wavetable synth, where the table is a row of waves and a slow modulator moves through them. Here the table is written by a formula, so its every frame is known, and a drawn MSEG moves through it. It is built in CalmSynth from a saw straight into the voice sum.

## 1. The slow envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw.

```calmsynth
new "Evolving Formant Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 1.5
set "amp env" sustain 1
set "amp env" release 3
```

A one-and-a-half-second attack and a three-second release: the pad's own fade, before anything moves inside it.

## 2. A table of a moving resonance

Replace VA1 with a wavetable oscillator and write 64 frames by one formula. Every frame is a soft saw, each harmonic h at 0.3 / h, with a resonant hump added on top: a bell curve, in octaves, centred at harmonic 2 ^ (1.5 + 4.5 z), where z runs from 0 at the first frame to 1 at the last. So the hump sits near the third harmonic in frame 1 and climbs, a little each frame, to near the 64th in frame 64, as a resonant filter swept upwards would; but here it is drawn into the waves and follows the key exactly. The table is normalised so its loudest frame peaks at full scale.

```calmsynth
replace VA1 wavetable
table harmonics WT1 "(0.3 + 3 * exp(0 - (log2(h) - (1.5 + 4.5 * z)) ^ 2 / 0.18)) / h" --phase "0" --frames 1-64
table rename WT1 "moving formant"
table normalize WT1
setting WT1 unison 5
setting WT1 "random phase" 1
set WT1 detune 0.15
```

Five copies at 0.15 of a semitone give the pad its width and a gentle beat. `table show WT1` reads the brightness of each frame: the mean harmonic by power climbs from 3 in frame 1 to 23 in frame 64.

## 3. The MSEG that moves it

An MSEG inserted free is an LFO for all voices. Made per voice and restarted at every note, it is a drawn modulator that begins afresh with each note, so every chord evolves from its own beginning. Two points draw the journey: from 0 up to 1 over 5 seconds, then back down to 0 over 7, each segment curved slow at its start and end so it eases into and out of each turn. It loops, so a long held chord rises and falls every 12 seconds. With its range set to 0 to 1, a modulation from it starts at its minimum when the drawing is at 0.

```calmsynth
insert mseg free
rename "free MSEG1" evolve
voicing evolve per-voice
setting evolve retrigger "every note"
setting evolve range "0 to 1"
set evolve "point 1 start" 0
set evolve "point 1 length" 5
setting evolve "point 1 curve" "slow start/end"
set evolve "point 2 start" 1
set evolve "point 2 length" 7
setting evolve "point 2 curve" "slow start/end"
modulate evolve audio WT1 frame 0 1
```

A global sine at 0.23 Hz adds a sway of 0.08 of the table either way, at a rate that does not divide the MSEG's, so the movement never quite repeats.

```calmsynth
insert sine free
rename "free VA1" sway
set sway frequency 0.23
modulate sway audio WT1 frame -0.08 0.08
rename mod3 "sway depth"
```

## 4. Filter, chorus, room

At the top of the table the resonance climbs past 5 kHz on a high note. A 12 dB ladder low pass at 3500 Hz takes the edge off it, so the top of the sweep is bright rather than shrill. A chorus and a reverb after the voice sum finish it, the reverb modest.

```calmsynth
insert "ladder low pass 12 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 3500
set filter Q 0.7
insert chorus before master audio
set chorus1 mix 0.3
insert reverb before master audio
set reverb1 mix 0.18
set reverb1 decay 5
set "voice sum" dB -1.5
```

## 5. Macros

Brightness, the main gesture, opens the low pass, letting the resonance climb all the way. Speed plays the MSEG up to four times as fast: its connection multiplies, from 1 at the macro's 0, so the patch as designed is unchanged at 0. Sway deepens the sine's movement through the table. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" brightness
modulate brightness value filter cutoff 0 8000
insert macro free
rename "free macro1" speed
setting speed macro 2
modulate speed value evolve speed 1 4
insert macro free
rename "free macro1" "sway amount"
setting "sway amount" macro 3
modulate "sway amount" value "sway depth" minimum 0 -0.25
modulate "sway amount" value "sway depth" maximum 0 0.25
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Evolving Formant Pad CL.calmsynth"
```

## 6. The family

Each of these starts from Evolving Formant Pad and changes one thing or a few.

### 6.1. Evolving Vowel Pad

Two humps instead of one, written into the same table: one climbing from the third harmonic to the 24th, the other falling from the 32nd to the 8th. Passing each other halfway, they are heard as a vowel changing, as a voice's two lowest formants move between "oo" and "ee".

```calmsynth
load "patches/pad/Evolving Formant Pad CL.calmsynth"
table harmonics WT1 "(0.2 + 2 * exp(0 - (log2(h) - (1.5 + 3 * z)) ^ 2 / 0.1) + 1.5 * exp(0 - (log2(h) - (5 - 2 * z)) ^ 2 / 0.1)) / h" --phase "0" --frames 1-64
table rename WT1 "moving vowel"
table normalize WT1
save "patches/pad/Evolving Vowel Pad CL.calmsynth"
```

### 6.2. Evolving Formant Pad Slow

With the MSEG's two segments at 12 and 16 seconds, the journey through the table takes most of a minute: a held chord is a scene rather than a gesture. It stays longer in the duller, louder frames at the start, so the voice sum comes down a little.

```calmsynth
load "patches/pad/Evolving Formant Pad CL.calmsynth"
set evolve "point 1 length" 12
set evolve "point 2 length" 16
set "voice sum" dB -3
save "patches/pad/Evolving Formant Pad Slow CL.calmsynth"
```

### 6.3. Evolving Formant Pad Pulse

With the sway at 4 Hz in time with the music, eight times a bar at 120, and deeper, the resonance flickers in rhythm as it climbs: a pad that pulses under a groove.

```calmsynth
load "patches/pad/Evolving Formant Pad CL.calmsynth"
setting sway "tempo sync" on
set sway frequency 4
set "sway depth" minimum -0.15
set "sway depth" maximum 0.15
save "patches/pad/Evolving Formant Pad Pulse CL.calmsynth"
```
