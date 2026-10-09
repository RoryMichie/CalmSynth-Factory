# Climbing Peak Saw

A thick saw played as chords, with a resonant peak running up and down its harmonics in time with the music. The tone is a wavetable written by one formula: a saw with a peak that climbs through its harmonics from the first frame to the last. Moving the frame sweeps the peak as a resonant filter's would, with two differences. Nothing above the peak is cut, so the sound stays bright all through the sweep and the peak is heard as a moving wah rather than a filter closing. And the peak sits at the same harmonic of every note, always the same height, as a filter's would if it tracked the keys fully, so every note of a chord is coloured alike. A synced LFO on the frame is the wub.

## 1. The table by formula

Replace the starting saw with a wavetable oscillator and write 64 frames with one harmonic formula. `2 / (pi * h)` is a saw of full scale. The factor after it is 1 everywhere but near one harmonic, where it rises to 5, 14 dB: a bump shaped as a bell curve in octaves, 0.35 of an octave wide, centred on harmonic 2 ^ (1 + 5 z). `z` runs from 0 at the first frame to 1 at the last, so the peak sits on the second harmonic in frame 1 and climbs to the 64th by frame 64. The phase formula 0 starts every harmonic as a sine. The table's peak is then about 2; normalizing it brings the loudest frame to 1 and keeps the frames' levels against one another. The table is renamed for what it is.

```calmsynth
new "Climbing Peak Saw.calmsynth"
replace VA1 wavetable
table harmonics WT1 "2 / (pi * h) * (1 + 4 * exp(0 - ((log2(h) - (1 + 5 * z)) / 0.35) ^ 2))" --phase 0 --frames 1-64
table normalize WT1
table rename WT1 "climbing peak"
```

`table show WT1` reads the brightness, the mean harmonic by power, climbing from 2.6 at frame 1 to 8.6 at frame 57: the peak carries the sound's weight up through the harmonics.

## 2. Thickness

Five unison copies, 0.15 semitones apart at the outside and each starting at a random phase, make each note of a chord a small choir of saws. Five rather than nine keeps a four-note chord from turning to a wash.

```calmsynth
setting WT1 unison 5
set WT1 detune 0.15
setting WT1 "random phase" 1
```

## 3. The amplitude envelope

An envelope on the voice sum's amplitude, multiplying it from 0 to 1, with a 5 ms attack so the chords start cleanly and a 0.2 second release so they let go without clicking.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.005
set "amp env" release 0.2
```

## 4. The wub

A triangle LFO, one for each voice and starting afresh with each note, moves the frame from 0 to 0.7 and back: the peak climbs from the second harmonic to about the 22nd and falls again. Synced at 4 Hz it is a quaver at any tempo. The frame rests at 0.05 so the bottom of each stroke still has a little colour. The edge smoothing is off, as for any VA oscillator used as an LFO.

```calmsynth
insert triangle free
rename "free VA1" wub
voicing wub per-voice
setting wub retrigger "every note"
setting wub "tempo sync" on
setting wub "edge smoothing" none
set wub frequency 4
modulate wub audio WT1 frame 0 0.7
rename mod2 "wub depth"
set WT1 frame 0.05
```

`movement` of a held C minor triad, with the whole patch built, reads the brightness moving 1.3 octaves at 4 Hz, from about 590 Hz to 1.7 kHz.

## 5. Finishing: OTT, clipper, and a little space

A multiband compressor after the voice sum begins set as OTT; at 0.5 it brings the quiet top of each stroke up to meet the peak, a glassy finish. A soft clipper after it at 3 dB of drive rounds off the peaks four chords' worth of unison stack up, and a gain after that sets the level the patch leaves at. A reverb last, at a mix of 0.12, gives the chords a room without washing out their rhythm.

```calmsynth
insert multiband before master audio
rename multiband1 OTT
set OTT depth 0.5
insert reverb before master audio
rename reverb1 room
set room mix 0.12
insert "soft clipper" before room audio
rename distortion1 clipper
set clipper drive 3
insert gain before room audio
rename gain1 output
set output dB -3
set "voice sum" dB 4
```

## 6. Macros

Four macros: where the colour sits (colour, moving the frame's rest up to 0.35, so every stroke starts and ends higher in the harmonics), how fast the wub runs (speed, from a quaver at 4 Hz up to a semiquaver at 8), how far apart the unison's copies are (detune, up to 0.6 semitones at the outside, so they beat faster and the chord blurs), and how much room (space, the reverb's mix up to 0.42).

```calmsynth
insert macro free
rename "free macro1" colour
modulate colour value WT1 frame 0 0.3
insert macro free
rename "free macro1" speed
setting speed macro 2
modulate speed value wub frequency 0 4
insert macro free
rename "free macro1" detune
setting detune macro 3
modulate detune value WT1 detune 0 0.45
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value room mix 0 0.3
save "patches/bass/Climbing Peak Saw CL.calmsynth"
```

## 7. The family

Each of these starts from Climbing Peak Saw and changes one thing or a few.

### 7.1. Climbing Peak Saw Triplet

The wub at quaver triplets, 6 Hz synced, the swung roll many future bass drops use.

```calmsynth
load "patches/bass/Climbing Peak Saw CL.calmsynth"
set wub frequency 6
save "patches/bass/Climbing Peak Saw Triplet CL.calmsynth"
```

### 7.2. Climbing Peak Saw Stabs

The amplitude falls to nothing in half a second, so each chord is a stab with the wub heard only in its first strokes: chords played on the beat leave room for the kick and snare between them.

```calmsynth
load "patches/bass/Climbing Peak Saw CL.calmsynth"
set "amp env" decay 0.5
set "amp env" sustain 0
set "voice sum" dB 7
save "patches/bass/Climbing Peak Saw Stabs CL.calmsynth"
```

### 7.3. Climbing Peak Saw Glass

No wub: the frame held at 0.45, where the peak sits near the 22nd harmonic, for a steady, glassy chord that sits under a vocal. The colour macro still moves the peak.

```calmsynth
load "patches/bass/Climbing Peak Saw CL.calmsynth"
set "wub depth" maximum 0
set WT1 frame 0.45
save "patches/bass/Climbing Peak Saw Glass CL.calmsynth"
```
