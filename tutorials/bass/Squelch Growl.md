# Squelch Growl

A 303's squelch is a resonant filter falling after each note: a vowel that closes from "ee" to "oo" in a fraction of a second. Resampled into a wavetable, that fall becomes a row of frames, one period each, from wide open to shut, and the whole table is brought to full level by one gain, which keeps each frame's level: the 303's level holds as its filter closes, so the closed end is within about 5 dB of the open. An LFO then plays the row back and forth at any speed, and the 303's one vowel becomes a growl that keeps talking for as long as the key is held. The idea is resampling another patch: the source here is Acid Bass from this library, and the table is the reader's to make again.

## 1. Resampling Acid Bass

Load Acid Bass and insert a wavetable oscillator free. It is connected to nothing, so it is not heard; its table is only somewhere for the resample to go. Resampling plays the whole patch, so it plays Acid Bass: one key held, its periods kept one to a frame. Asked for one second rather than Serum's bar, it plays the key whose 256 periods last nearest a second, C4, at 0.8 velocity, so the filter's envelope, falling 60 dB in 0.6 seconds, is caught across the frames: `table show` reads the brightness falling from the open filter at the second frame to a bare sine by about the sixtieth.

```calmsynth
new "Squelch Growl.calmsynth"
load "patches/bass/Acid Bass CL.calmsynth"
insert wavetable free
table resample "free WT1" --seconds 1
```

## 2. Keeping the fall

Only the first 64 frames hold the fall; the rest are the closed filter, nearly a sine. Remove frames 65 to 256, and the first, which holds the click of the note's start. Sorting the frames by brightness puts them in order from the dullest to the brightest even where the resonance wavered on the way down, so moving the frame up always opens the vowel. Save the table as a file in the library's wavetables.

```calmsynth
table remove "free WT1" 65 256
table remove "free WT1" 1
table sort "free WT1" brightness
table save "free WT1" "wavetables/Acid Squelch CL.wav"
```

## 3. The growl

Start a new patch and load the table into WT1, the wavetable oscillator it starts with. Three unison copies, a tenth of a semitone apart at the outside, at random phases, thicken it. The table was cut at C4, so its resonance sits on fixed harmonics: played at C2 the vowel is two octaves lower in hertz, as a bass's should be.

```calmsynth
new
wavetable WT1 "wavetables/Acid Squelch CL.wav"
setting WT1 unison 3
set WT1 detune 0.1
setting WT1 "random phase" 1
```

## 4. Envelope, drive, and sub

An envelope on the voice sum's amplitude, multiplying it from 0 to 1. A gain gives the growl a level of its own, and a sine beside it is the sub. A soft clipper before the gain, driven 12 dB, rounds the resonance's peaks into a snarl.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" release 0.06
insert gain before "voice sum" audio
rename gain1 "growl level"
insert sine beside "growl level"
rename VA1 sub
insert "soft clipper" before "growl level" audio
rename distortion1 drive
set drive drive 12
```

## 5. The squelch LFO

A triangle LFO, per voice and starting with each note, synced at 4 Hz, a quaver, sweeps the frame from 0 to 1 and back: the 303's fall played forwards and backwards, eight vowels a second.

```calmsynth
insert triangle free
rename "free VA1" squelch
voicing squelch per-voice
setting squelch retrigger "every note"
setting squelch "edge smoothing" none
setting squelch "tempo sync" on
set squelch frequency 4
modulate squelch audio WT1 frame 0 1
rename mod2 "squelch depth"
mono retrigger
set "voice sum" dB -3.5
```

`movement --notes C2:3` reads the mids moving 21 dB and the upper mids 25 at 4.00 Hz.

## 6. Macros

Three macros: speed (the LFO from a quaver up to a semiquaver), snarl (the clipper's drive up 12 dB more, with the growl's level down 4 dB to hold the loudness), and open (the frame raised by up to 0.5, so each stroke starts further into the vowel and the darkest frames drop out).

```calmsynth
insert macro free
rename "free macro1" speed
modulate speed value squelch frequency 0 4
insert macro free
rename "free macro1" snarl
setting snarl macro 2
modulate snarl value drive drive 0 12
modulate snarl value "growl level" dB 0 -4
insert macro free
rename "free macro1" open
setting open macro 3
modulate open value WT1 frame 0 0.5
save "patches/bass/Squelch Growl CL.calmsynth"
```

## 7. The family

Each of these starts from Squelch Growl and changes one thing or a few.

### 7.1. Squelch Growl Replay

The LFO a saw, falling, by modulating it from 1 to 0: each stroke opens at once and closes as the 303's own filter did, so the bass repeats the acid line's squelch four times a beat, with the sub held under it.

```calmsynth
load "patches/bass/Squelch Growl CL.calmsynth"
setting squelch shape saw
set "squelch depth" minimum 1
set "squelch depth" maximum 0
save "patches/bass/Squelch Growl Replay CL.calmsynth"
```

### 7.2. Squelch Growl Half Time

The LFO at 1 Hz, a minim: the vowel opens and closes once across two beats, the slow "yaow" of a half-time drop.

```calmsynth
load "patches/bass/Squelch Growl CL.calmsynth"
set squelch frequency 1
save "patches/bass/Squelch Growl Half Time CL.calmsynth"
```

### 7.3. Squelch Growl Clean

The clipper's drive at 0 dB, where it passes the growl almost untouched: the resampled vowel as it is, glassier, its peaks unrounded, the growl level up 2 dB and the voice sum 2 dB to match, as the clipper had been making it louder. The snarl macro still drives it, from clean to the main patch's 12 dB.

```calmsynth
load "patches/bass/Squelch Growl CL.calmsynth"
set drive drive 0
set "growl level" dB 2
set "voice sum" dB -1.5
save "patches/bass/Squelch Growl Clean CL.calmsynth"
```
