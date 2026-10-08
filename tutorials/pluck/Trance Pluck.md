# Trance Pluck

The trance pluck is a supersaw played short: seven detuned saws through a low pass that an envelope throws open at each note and closes within a few tenths of a second, with the amplitude falling away behind it. A dotted-eighth echo, in time with the track, fills the gaps between notes with the arpeggio's own repeats. Two ideas carry it: the falling filter envelope, which makes the pluck, and the synced echo, which makes the rhythm.

## 1. The supersaw

A wavetable oscillator with a saw table and seven copies, as in Supersaw Lead, but at a little less detune, 0.3 semitones: a short note has less time for the copies to drift apart, and a narrower detune keeps its pitch clear.

```calmsynth
new "Trance Pluck.calmsynth"
insert wavetable beside VA1
remove VA1
table harmonics WT1 "1 / h"
table rename WT1 saw
setting WT1 unison 7
set WT1 detune 0.3
setting WT1 "random phase" 1
```

## 2. A note that dies away

The amplitude envelope has no sustain: the note starts at once and falls, whether the key is held or not. Its decay is exponential, so its one second is the time to fall 60 dB, and most of the fall is early, as a plucked string's is. The release is exponential too, and lets a note that is let go early fall away in 0.4 seconds rather than stop.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
setting "amp env" "decay shape" exponential
setting "amp env" "release shape" exponential
set "amp env" attack 0.002
set "amp env" decay 1
set "amp env" sustain 0
set "amp env" release 0.4
```

## 3. The pluck

The ladder low pass at 24 dB an octave rests at 800 Hz for the A at 440 and follows the keyboard, key tracking 1, so every note is plucked alike: the C below that A rests at about 475 Hz. A second envelope adds up to 8000 Hz to the cutoff at each note's start and falls exponentially, 60 dB in 0.6 seconds, so within a tenth of a second the note is already dark. A Q of 1.2 puts a slight peak at the cutoff that is heard as the pluck's "pew" as it falls. The note's velocity takes up to 4000 Hz off the envelope's reach, so a soft note plucks darker and a hard one opens the filter fully.

```calmsynth
insert "ladder low pass 24 dB" before "voice sum" audio
rename ladder1 filter
set filter cutoff 800
setting filter "key tracking" 1
set filter Q 1.2
insert envelope free
rename "free env1" "filter env"
modulate "filter env" level filter cutoff 0 8000
rename mod2 "pluck depth"
setting "filter env" "decay shape" exponential
set "filter env" attack 0.001
set "filter env" decay 0.6
set "filter env" sustain 0
modulate note velocity "pluck depth" maximum -4000 0
```

## 4. Holding down the attack

Seven saws at random phases, struck with the filter wide open, now and then line up into a peak at a note's very start some 15 dB above the phrase's loudness, far more than a held sound has. A compressor after the voice sum with an attack of half a millisecond catches those peaks as they come: above -9 dB it lets through a quarter of every dB, and lets go within a tenth of a second, so the body of each note passes untouched. The pluck keeps its snap, but its peaks are about 4 dB nearer its loudness, and the patch can be as loud as the rest of the library without clipping. Its makeup of 3 dB brings back what it took off.

```calmsynth
insert compressor before master audio
set comp1 threshold -9
set comp1 ratio 4
set comp1 attack 0.0005
set comp1 release 0.1
set comp1 makeup 3
```

## 5. The synced echo

An echo after the voice sum, with tempo sync on, at a time of 0.375 seconds: at 120 beats a minute, where a second is a minim, that is a dotted eighth, and with sync on it stays a dotted eighth at any tempo. Each repeat is 7 dB below the one before, and the echo's low cut at 300 Hz and high cut at 6 kHz keep the repeats thinner and darker than the notes, so they sit behind them. The mix is modest, 0.18, and a lush reverb at 0.12 puts the whole in a room.

```calmsynth
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -7
set echo1 mix 0.18
set echo1 "low cut" 300
set echo1 "high cut" 6000
insert "lush reverb" before master audio
rename "lush reverb1" reverb
set reverb mix 0.12
set "voice sum" dB 2.5
```

## 6. Macros

Cutoff, the main gesture, raises where the filter rests, by up to 4000 Hz for the A at 440, so the body of each note behind the pluck is brighter: the knob a trance producer rides through a build. Length adds up to 0.6 seconds to both decays, from a stab to a ringing note. Space brings up the echo and the reverb together; as their mixes rise the dry sound falls, so space also raises the voice sum by up to 3 dB, and the patch keeps its loudness as it grows wetter. Pluck opens the filter envelope further, up to 16 kHz above the rest at its top, for a harder attack.

```calmsynth
insert macro free
rename "free macro1" cutoff
modulate cutoff value filter cutoff 0 4000
insert macro free
rename "free macro1" length
setting length macro 2
modulate length value "filter env" decay 0 0.6
modulate length value "amp env" decay 0 0.6
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value echo1 mix 0 0.17
modulate space value reverb mix 0 0.18
modulate space value "voice sum" dB 0 3
insert macro free
rename "free macro1" pluck
setting pluck macro 4
modulate pluck value "pluck depth" maximum 0 8000
save "patches/pluck/Trance Pluck CL.calmsynth"
```

## 7. The family

Each starts from Trance Pluck and changes a few things.

### 7.1. Trance Pluck Short

Both decays shortened, the filter's to 0.3 seconds and the amplitude's to 0.5: a stab for fast sixteenth-note arpeggios, where a longer note would blur into the next.

```calmsynth
load "patches/pluck/Trance Pluck CL.calmsynth"
set "filter env" decay 0.3
set "amp env" decay 0.5
set "voice sum" dB 7.5
save "patches/pluck/Trance Pluck Short CL.calmsynth"
```

### 7.2. Trance Pluck Resonant

The ladder's Q at 4, near where it whistles, and the cutoff resting lower: the falling cutoff is heard as a resonant sweep, a "zap", inside every note.

```calmsynth
load "patches/pluck/Trance Pluck CL.calmsynth"
set filter Q 4
set filter cutoff 500
set "voice sum" dB 2
save "patches/pluck/Trance Pluck Resonant CL.calmsynth"
```

### 7.3. Trance Pluck Soft

Three copies instead of seven, a narrower detune, and a filter envelope that opens only 3000 Hz: a rounder, quieter pluck for a breakdown, where the full one would be too bright.

```calmsynth
load "patches/pluck/Trance Pluck CL.calmsynth"
setting WT1 unison 3
set WT1 detune 0.15
set "pluck depth" maximum 3000
set "voice sum" dB 3.5
save "patches/pluck/Trance Pluck Soft CL.calmsynth"
```
