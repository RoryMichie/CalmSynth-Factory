# Watery FM Keys

A soft FM electric piano, chorused and washed in reverb, then put through a spectral gate: a gate on each of the thousands of frequency bins of a short-time Fourier transform, cutting every bin that is quieter than its threshold. With the threshold just under the piano's quiet partials, the partials pass, but the reverb's diffuse tail, spread thinly over every bin between them, keeps dropping in and out of the gate bin by bin. What is left of the tail is fragments of the notes that flicker and burble as they fall: the watery sparkle of modern chillout and R&B keys. Set the threshold higher and it is a lossy encoder's smear, which is the sound to stay clear of.

## 1. The FM piano

Replace the starting oscillator, WT1, with the classic FM kit. Its two operators are a stack: operator 2, at the same frequency as the note, modulates operator 1's phase, and operator 1 goes to the output. Both indexes rest at 0, for envelopes to add to. The level envelope is the note's loudness on operator 1, falling exponentially, 60 dB in 4 seconds, as a struck note does.

```calmsynth
new "Watery FM Keys.calmsynth"
replace WT1 "classic fm"
rename FM1 keys
set keys "operator 1 index" 0
set keys "operator 2 index" 0
insert envelope free
rename "free env1" "level env"
modulate "level env" level keys "operator 1 index" 0 1
rename mod1 "level depth"
setting "level env" "decay shape" exponential
setting "level env" "release shape" exponential
set "level env" attack 0.002
set "level env" decay 4
set "level env" sustain 0
set "level env" release 0.6
```

## 2. The tone

The tone envelope adds to operator 2's index, how far it pushes operator 1's phase: at 1.2 radians a 1 to 1 stack is a soft, round tone with its second harmonic about 12 dB down and its third 26, and as the envelope falls to a sustain of a fifth of that the note mellows to nearly a sine. Velocity adds to the tone's depth, from 0.8 less at the softest to 0.8 more at the hardest, so a hard note is brighter as well as louder, and to the voice sum's dB, 12 dB quieter at the softest; the voice sum's own dB, 3, sets the patch's loudness.

```calmsynth
insert envelope free
rename "free env1" "tone env"
modulate "tone env" level keys "operator 2 index" 0 1.2
rename mod1 "tone depth"
setting "tone env" "decay shape" exponential
set "tone env" attack 0
set "tone env" decay 1.5
set "tone env" sustain 0.2
set "tone env" release 0.6
modulate note velocity "tone depth" maximum -0.8 0.8
modulate note velocity "voice sum" dB -12 0
set "voice sum" dB 3
```

## 3. A detuned third operator

A third operator, sent to the output on its own at 1.004 times the note and half operator 1's level, beats against it about once a second at C4, faster up the keyboard, as the strings of an old piano that has slipped out of tune do. It is what makes the note waver rather than sit.

```calmsynth
setting keys operators 3
setting keys "operator 3 destination" output
set keys "operator 3 ratio" 1.004
set keys "operator 3 index" 0
modulate "level env" level keys "operator 3 index" 0 0.5
```

## 4. Chorus and reverb

A chorus after the voice sum at a mix of 0.4, and a reverb of 3 seconds at a mix of 0.3: more reverb than a factory patch usually has, because the reverb's tail is what the gate is going to work on.

```calmsynth
insert chorus before master audio
set chorus1 mix 0.4
insert reverb before master audio
set reverb1 decay 3
set reverb1 mix 0.3
```

## 5. The spectral gate

The spectral compressor becomes a gate by these settings. The upward ratio of 1 raises nothing. The downward ratio of 500, with its knee at 0, holds every bin down to the threshold, a limiter on each bin. Attack and release at 0 let each bin follow its own level window by window; the slope at 0 makes the threshold the same at every frequency. That alone would flatten the loud bins and leave the quiet ones; the mix of -1 turns it round. Below 0 the mix takes the compressed sound away from the sound, leaving only what compressing changed: a bin under the threshold was not changed and so is cut to nothing, and a bin over it keeps what it had above the threshold. That is a gate on every bin.

```calmsynth
insert "spectral compressor" before master audio
rename spectral1 gate
set gate "upward ratio" 1
set gate "downward ratio" 500
set gate "downward knee" 0
set gate "upward knee" 0
set gate attack 0
set gate release 0
set gate slope 0
set gate mix -1
set gate threshold -40
```

The threshold is in the module's measure of a bin, where white noise of full scale reads 0 dB in every bin; a partial reads far higher than noise of the same level, as all its power is in one or two bins. At -40 dB the piano's partials down to about 50 dB under its fundamental pass, and the reverb's tail between them is cut wherever it thins. A C major chord held half a second sounds for 3.2 seconds until it is 60 dB down with the gate's threshold at -80, where it cuts nothing; at -30, 2.2 seconds; at -15, 1.6.

The window, 2048 samples, is the module's default. At 2048 and above the gate is clean; under 512 it is gritty, as the family shows. The gate makes the patch 45 milliseconds late, the window and a hop, which the plugin tells the host so that it plays the patch early to make up for it.

## 6. Macros

Gate raises the threshold by up to 18 dB, so that more of the tail, and at the top the quieter partials too, is cut: the sparkle grows sparser. Tone adds up to 1.5 radians to the tone's depth, for a brighter, more bell-like FM piano. Space adds to the reverb's mix, which gives the gate more to work on as well as more room.

```calmsynth
insert macro free
rename "free macro1" "gate amount"
modulate "gate amount" value gate threshold 0 18
insert macro free
rename "free macro1" tone
setting tone macro 2
modulate tone value "tone depth" maximum 0 1.5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value reverb1 mix 0 0.15
save "patches/key/Watery FM Keys CL.calmsynth"
```

## 7. The family

### 7.1. Gritty Gated Keys

The gate's window at 256 samples: each window is now about 5 milliseconds long and each bin about 190 Hz wide, so the gate opens and shuts many times a note across coarse bands. The window alone changes little, as at -40 dB the gate only works on what is already quiet; so the threshold goes up to -20 and the reverb to a mix of 0.45, which puts the gate in the middle of what is heard. The notes and their reverb break into a crackle, the gritty end of the effect, and a C4 held a second is gone 1.4 seconds after it begins, where the patch's rings for 2.4. The voice sum's dB comes down to 2, so the space macro, adding to a wetter reverb, stays under the true-peak limit.

```calmsynth
load "patches/key/Watery FM Keys CL.calmsynth"
setting gate window 256
set gate threshold -20
set reverb1 mix 0.45
set "voice sum" dB 2
save "patches/key/Gritty Gated Keys CL.calmsynth"
```

### 7.2. Blurred Gated Keys

The window at 8192 samples, 170 milliseconds: each bin is under 6 Hz wide and the gate decides slowly. With bins this narrow the gate tells a partial from the reverb beside it finely, and its decisions move slowly, so what passes comes in long, smooth strands rather than flickers. As with the gritty keys, the window is heard only when the gate cuts into the sound, so the threshold goes up to -15, and the reverb to a mix of 0.5 and a decay of 5 seconds gives the strands more to be made of. The wetter reverb makes the patch louder and peakier, so the voice sum's dB comes down to 0, leaving the space macro room under the true-peak limit.

```calmsynth
load "patches/key/Watery FM Keys CL.calmsynth"
setting gate window 8192
set gate threshold -15
set reverb1 mix 0.5
set reverb1 decay 5
set "voice sum" dB 0
save "patches/key/Blurred Gated Keys CL.calmsynth"
```

### 7.3. Underwater Keys

A low pass at 1200 Hz before the chorus, the chorus deeper and slower, and the reverb longer: the gate's fragments now fall in a dark, slow wash.

```calmsynth
load "patches/key/Watery FM Keys CL.calmsynth"
insert "low pass" before chorus1 audio
set filter1 cutoff 1200
set chorus1 rate 0.25
set chorus1 depth 5
set reverb1 decay 5
save "patches/key/Underwater Keys CL.calmsynth"
```
