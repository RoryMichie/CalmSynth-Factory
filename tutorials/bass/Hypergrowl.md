# Hypergrowl

The hypergrowl is the growl of melodic dubstep and colour bass as Au5 makes it in Serum: a thick detuned square resampled into a wavetable, the table resampled again and again until its frames are each a different, noisy-looking cycle, and then a slice of those frames swept by an LFO with a resonant high pass riding the same LFO. Each frame is a period of a sound that was moving, so sweeping through them makes the harmonics churn and the pitch waver a little, which is what makes it talk. Two ideas carry it: resampling a patch into its own table, and a growl LFO moving the frame and a filter together.

## 1. The source: a detuned square

Replace the starting saw with a wavetable oscillator. A new one plays a single frame, a sine; a harmonic formula writes a square over it, the odd harmonics at 4 over pi h, which is exactly a square of full scale. Ten unison copies a tenth of a semitone apart from the outermost to the middle, each starting at a random phase, make it thick and slowly beating.

```calmsynth
new "Hypergrowl.calmsynth"
replace VA1 wavetable
table harmonics WT1 "if(h % 2 == 1, 4 / (pi * h), 0)" --phase 0
setting WT1 unison 10
setting WT1 "random phase" 1
set WT1 detune 0.1
```

## 2. A ramp on the frame

Resampling plays the patch for one bar of a held F0 and keeps each of its 256 periods as a frame, so the table is the sound as it moved through that bar. If something moves the frame while it plays, each pass plays back the table the last pass made. A falling ramp synced to two bars does it evenly: in the resample's one bar it reads half the last table straight through, so each pass keeps the last one's order and stays coherent rather than turning to noise. A saw LFO inserted free rises from its lowest to its highest; mapping it from 1 down to 0 makes it fall. With tempo sync on, 0.25 Hz is a cycle every two bars at any tempo.

```calmsynth
insert saw free
rename "free VA1" ramp
voicing ramp per-voice
setting ramp retrigger "every note"
setting ramp "tempo sync" on
set ramp frequency 0.25
modulate ramp audio WT1 frame 1 0
```

With one frame in the table the ramp does nothing yet; it starts to matter on the second pass.

## 3. Resampling, five times

Each resample plays the patch as it now stands, the unison over whatever the table holds, and makes the result the table. Five passes fill the frames with the unison's beating piled up five times over, so each frame is a different cycle. Resampling over and over also tilts the spectrum a little each pass; flattening after each pass brings every frame back to a saw's slope of -6 dB an octave while keeping the fine detail, so the table neither dulls nor brightens as it goes.

```calmsynth
table resample WT1
table flatten WT1
table resample WT1
table flatten WT1
table resample WT1
table flatten WT1
table resample WT1
table flatten WT1
table resample WT1
table flatten WT1
```

The table is now 256 frames, each brought to its own peak of 1.

## 4. From noisy frames to a growl

The ramp and the unison were for making the table, not for playing it: remove the ramp and set the unison back to one copy. Then, as Au5 does, take out every frame's fundamental, which a sub will give cleanly, bring each frame to full scale again, and keep only a stretch of about fifty frames from the middle, frames 100 to 150, where the table has settled.

```calmsynth
remove ramp
setting WT1 unison 1
table harmonics WT1 "if(h == 1, 0, a)"
table normalize WT1 --each
table remove WT1 151 256
table remove WT1 1 99
```

`table show WT1` now gives 51 frames, each with its harmonics spread evenly between odd and even and a brightness near the tenth harmonic: on their own they sound like a buzz with no clear vowel. The vowel comes from moving through them.

## 5. The growl filter and the sub

A gain before the voice sum gives the growl a level of its own, and a ladder high pass before the gain is the growl's filter. A sine beside the gain goes straight to the voice sum: it is the sub, the fundamental the table no longer has, and the high pass never touches it.

```calmsynth
insert gain before "voice sum" audio
rename gain1 "growl level"
set "growl level" dB 6
insert "ladder high pass" before "growl level" audio
rename ladder1 "growl filter"
set "growl filter" cutoff 0
set "growl filter" Q 2
insert sine beside "growl level"
rename VA1 sub
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.05
```

The filter's cutoff rests at 0 because the growl LFO will set it.

## 6. The growl LFO

A triangle LFO, one for each voice and starting afresh with every note, moves the frame from the first of the fifty to the last and back, and opens the high pass from 100 to 1200 Hz on the same stroke. Synced at 2 Hz it is a crotchet at any tempo. As the frame moves, the harmonics churn and the high pass, with its resonance at Q 2, carves out the bottom of the growl and puts a peak where it cuts, which the ear hears as the mouth opening and closing.

```calmsynth
insert triangle free
rename "free VA1" growl
voicing growl per-voice
setting growl retrigger "every note"
setting growl "tempo sync" on
set growl frequency 2
modulate growl audio WT1 frame 0 1
modulate growl audio "growl filter" cutoff 100 1200
rename mod3 "filter reach"
```

`movement --notes C2:3` of the finished patch reads the low mids moving 39 dB at 2 Hz as the high pass sweeps. It finds no pitch steady enough to follow: the frames were cut from a beating unison, so their phases slide as the frame moves, and the pitch wavers with the growl.

## 7. Playing it, the OTT, and the clipper

A growl is played one note at a time, each starting the LFO afresh. A multiband compressor after the voice sum begins set as OTT is; at a depth of 0.4 it brings up the quiet top of the growl and holds its loud bottom, as growls are usually finished.

The frames came from a unison at random phases, so their waves are spiky: a peak far above their average level. A soft clipper after the OTT rounds those spikes off, and a gain after it sets the level the patch leaves at. The voice sum's dB is then how hard the growl goes into the clipper.

```calmsynth
mono retrigger
insert multiband before master audio
rename multiband1 OTT
set OTT depth 0.4
insert "soft clipper" before master audio
rename distortion1 clipper
insert gain before master audio
rename gain1 output
set output dB -4.5
set "voice sum" dB -2
```

The clipper's drive rests at 6 dB. The bass phrase reads about -15 LUFS short-term with a true peak near -7 dBTP; without the clipper, at the same loudness, a faster growl had peaked at -2.4 dBTP, and the wide one below at -0.3.

## 8. Macros

Three macros: how fast the growl moves (speed, from a crotchet at 2 Hz to 8 Hz, past a semiquaver), how thin it is (the high pass's cutoff raised by up to 1200 Hz, so the stroke starts higher and the body thins), and how hard it is clipped (grit, the clipper's drive raised 12 dB with the output lowered 6 dB to keep the level about the same).

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value growl frequency 0 6
insert macro free
rename "free macro1" thin
setting thin macro 2
modulate thin value "growl filter" cutoff 0 1200
insert macro free
rename "free macro1" grit
setting grit macro 3
modulate grit value clipper drive 0 12
modulate grit value output dB 0 -6
save "patches/bass/Hypergrowl CL.calmsynth"
```

## 9. The family

Each of these starts from Hypergrowl and changes one thing or a few.

### 9.1. Hypergrowl Half Bar

The growl at half a bar, 1 Hz synced, the slow vowel of a drop's first hit, with the filter reaching higher so each stroke is a long "yaow".

```calmsynth
load "patches/bass/Hypergrowl CL.calmsynth"
set growl frequency 1
set "filter reach" maximum 2000
save "patches/bass/Hypergrowl Half Bar CL.calmsynth"
```

### 9.2. Hypergrowl Wide

Three unison copies left in the growl, half a semitone apart at the outside, widen it and blur its vowel, while the sub stays in the middle.

```calmsynth
load "patches/bass/Hypergrowl CL.calmsynth"
setting WT1 unison 3
set WT1 detune 0.5
save "patches/bass/Hypergrowl Wide CL.calmsynth"
```

### 9.3. Hypergrowl Dark

A low pass in place of the high pass, so the growl's stroke is the top opening and closing above a full body rather than the bottom being carved away: rounder and further back.

```calmsynth
load "patches/bass/Hypergrowl CL.calmsynth"
replace "growl filter" "ladder low pass 24 dB"
set "filter reach" minimum 300
set "filter reach" maximum 3000
save "patches/bass/Hypergrowl Dark CL.calmsynth"
```
