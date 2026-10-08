# NES Pulse Lead

The Nintendo Entertainment System's melodies are played on two pulse channels. Each is a square wave whose duty, the share of the cycle it spends high, is one of four: 12.5, 25, 50, or 75 percent, the last sounding the same as 25 turned upside down. The channel is a counter and a switch, with no filter after it, so every harmonic the pulse has is heard, up to the top of the hearing and past it, folding back. That is the whole of the sound: a pulse of a few fixed widths, played raw. Composers gave it life with a volume envelope and with vibrato that comes in only after a note has been held a moment. Here it is built from the starting patch.

## 1. A table of three pulses

The VA oscillator's square is a 50 percent pulse only, so the pulses are drawn as a wavetable. Replace the saw with a wavetable oscillator, and write three frames by a wave formula: frame 1 a 50 percent pulse, frame 2 a 25 percent pulse, frame 3 12.5 percent. The width of frame n is 0.5 divided by 2 to the power n - 1; the wave is 1 below that share of the cycle and -1 above it. A narrow pulse spends most of its cycle low, so its average is not 0; the last term of the formula takes that average away, as the high-pass filter at the NES's output does, so the wave is centred.

```calmsynth
new "NES Pulse Lead.calmsynth"
replace VA1 wavetable
rename WT1 pulse
table wave pulse "if(x < 0.5 / 2 ^ (frame - 1), 1, -1) - (1 / 2 ^ (frame - 1) - 1)" --frames 1-3
table rename pulse "NES pulses"
```

A 25 percent pulse has no 4th, 8th, or 12th harmonic, as every fourth harmonic of a pulse a quarter of a cycle wide falls on a zero of its spectrum; the 12.5 percent has none at every 8th. Those gaps are what make the three widths sound so different: 50 percent hollow, 25 percent nasal, 12.5 percent thin and reedy.

## 2. Played raw

Two settings make the oscillator a NES channel. Its quality, aliased, keeps every harmonic of the table at every pitch, so the high harmonics fold back below the top of the hearing as the console's do; the other qualities drop harmonics as the pitch rises to keep the sound clean, which is the wrong kind of clean here. Its interpolation, instant step, jumps from one frame to the next with nothing between, as the console changes duty, so the frame input picks one of three widths and never a blend. A frame of 0.5 is the middle frame, the 25 percent pulse.

```calmsynth
setting pulse quality aliased
setting pulse interpolation "instant step"
set pulse frame 0.5
```

## 3. The volume envelope

The NES's volume was set by the game's sound driver once a frame, sixty times a second, usually as a short fall from full to a level held. An envelope on the voice sum's amplitude does the same: a near-instant attack, a fall over 0.4 seconds to 0.7, and a short release, so a note ends almost as the key comes up.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.002
set "amp env" decay 0.4
set "amp env" sustain 0.7
set "amp env" release 0.05
```

## 4. Vibrato that comes in late

A short note played with vibrato wobbles before it has a pitch; a long one held without it sounds dead. The NES composers' answer was vibrato that waits: nothing for the first part of a note, then a wobble growing in. Three modules make it. A sine LFO at 5.5 Hz, per voice and restarting with each note so every note's vibrato begins the same way, is the wobble. A gain, the "vibrato fade", passes it on, its amplitude multiplied by an envelope of its own. That envelope's attack takes 0.6 seconds, and its attack halfway of 0.15 means it is only 0.15 of the way up halfway through, so it stays low for the first quarter second and rises after. Its sustain of 1 holds the vibrato fully in for as long as the key is down.

```calmsynth
insert sine free
rename "free VA1" vibrato
voicing vibrato per-voice
setting vibrato retrigger "every note"
set vibrato frequency 5.5
insert gain free
rename "free gain1" "vibrato fade"
connect vibrato audio "vibrato fade" audio
insert envelope free
rename "free env1" "vibrato env"
set "vibrato env" attack 0.6
set "vibrato env" "attack halfway" 0.15
set "vibrato env" sustain 1
set "vibrato env" release 0.05
modulate "vibrato env" level "vibrato fade" amplitude 0 1
modulate "vibrato fade" audio pulse pitch -0.3 0.3
rename mod3 "vibrato depth"
```

The vibrato depth is 0.3 semitones either way, 30 cents, about what a sound driver's vibrato table gave. The vibrato envelope's release is as short as the amplitude's, so it does not keep a finished voice alive.

## 5. Echo and loudness

Many NES tracks fake an echo by playing the melody again on the second pulse channel, quieter and a dotted eighth late. An echo after the voice sum does that: its time of 0.375 seconds, with tempo sync on, is a dotted eighth at any tempo, its feedback of -9 dB a repeat lets two or three repeats be heard, and its mix of 0.15 keeps it in the background. The voice sum's dB sets the patch's loudness for browsing, and the note's velocity adds up to 9 dB to it, so a softly played note is quieter, as a sound driver's volume column would make it.

```calmsynth
insert echo before master audio
setting echo1 "tempo sync" on
set echo1 time 0.375
set echo1 feedback -9
set echo1 mix 0.15
mono retrigger
set "voice sum" dB -10
modulate note velocity "voice sum" dB 0 9
```

A NES channel plays one note at a time, so the patch is mono, each note starting its envelopes afresh.

## 6. Macros

Three macros. The first, "duty", runs from -1 to 1 with the patch as designed at its middle, 0: at -1 the frame is 0, the 50 percent square; at 1 it is 1, the 12.5 percent pulse. Because the interpolation steps, it moves through the three widths in three clear steps, never a blend. The second, "wobble", turns the vibrato fade up by up to 9.5 dB, three times the depth, to almost a semitone either way. The third, "echo", brings the echo's mix up to 0.5.

```calmsynth
insert macro free
rename "free macro1" duty
setting duty range -- "-1 to 1"
modulate duty value pulse frame -0.5 0.5
insert macro free
rename "free macro1" wobble
setting wobble macro 2
modulate wobble value "vibrato fade" dB 0 9.5
insert macro free
rename "free macro1" echo
setting echo macro 3
modulate echo value echo1 mix 0 0.35
save "patches/lead/NES Pulse Lead CL.calmsynth"
```

## 7. The family

Each of these starts from NES Pulse Lead and changes one thing.

### 7.1. NES Square Lead

The 50 percent pulse, the square, has only odd harmonics and is the hollowest and fullest of the three. It is the lead of the earliest NES games.

```calmsynth
load "patches/lead/NES Pulse Lead CL.calmsynth"
set pulse frame 0
set "voice sum" dB -11
save "patches/lead/NES Square Lead CL.calmsynth"
```

### 7.2. NES Thin Pulse

The 12.5 percent pulse is thin and buzzing, the sound of a harmony line or a lead meant to cut through. Its narrow pulse carries less of its power in the fundamental, so the voice sum comes up to keep it as loud as the rest.

```calmsynth
load "patches/lead/NES Pulse Lead CL.calmsynth"
set pulse frame 1
set "voice sum" dB -9
save "patches/lead/NES Thin Pulse CL.calmsynth"
```

### 7.3. NES Pulse Pluck

With the volume falling all the way to 0 in a quarter of a second, each note is a short blip, the plucked arpeggio and harp sound of many NES soundtracks. The decay is exponential, so most of its fall is in the first few frames, as a driver's falling volume table gives.

```calmsynth
load "patches/lead/NES Pulse Lead CL.calmsynth"
setting "amp env" "decay shape" exponential
set "amp env" decay 0.6
set "amp env" sustain 0
set "voice sum" dB -4
save "patches/pluck/NES Pulse Pluck CL.calmsynth"
```

### 7.4. NES Duty Sweep Lead

Trackers for the NES let a note's duty change as it plays, frame by frame, and a favourite was to start a note thin and open it out: 12.5 percent for a frame or two, then 25, then the square. An MSEG drawn as one straight fall from 1 to 0 over 0.1 seconds, modulating the frame, does it, because the instant step rounds the frame to the nearest of the three: the 12.5 percent pulse for the first 25 milliseconds, the 25 percent for the next 50, and the square from then on. The frame's rest goes to 0, so the fall ends on the square; the duty macro still shifts the whole sweep.

```calmsynth
load "patches/lead/NES Pulse Lead CL.calmsynth"
insert mseg free
rename "free MSEG1" "duty sweep"
voicing "duty sweep" per-voice
setting "duty sweep" mode oneshot
setting "duty sweep" retrigger "every note"
setting "duty sweep" range "0 to 1"
set "duty sweep" "point 1 start" 1
set "duty sweep" "point 1 length" 0.1
set "duty sweep" "point 2 start" 0
modulate "duty sweep" audio pulse frame 0 1
set pulse frame 0
set "voice sum" dB -11
save "patches/lead/NES Duty Sweep Lead CL.calmsynth"
```
