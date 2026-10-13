# M1 Organ Bass

The organ bass of early-nineties house is the Korg M1's organ: a few sine waves at whole multiples of the note, the drawbars of a tonewheel organ, with one of them struck louder at the start and dying away, the organ's percussion. Building a tone from sines at chosen harmonics is additive synthesis, the oldest way there is, and an organ is where it is plainest: each drawbar is one harmonic, and how far it is pulled out is its level. The classic FM kit is a set of sine oscillators, so with every operator sent to the output and none into another, it is an additive organ of as many drawbars as it has operators. Here it is built in CalmSynth from the starting patch.

## 1. Four drawbars

Replace the starting oscillator, WT1, with the classic FM kit, give it four operators, and send every one to the output. Each operator's index is now its level, and its ratio is which harmonic it plays: operator 1 the note (the organ's 8-foot drawbar), operator 2 the octave above (4-foot) at 0.6, operator 3 the twelfth (2 2/3-foot), which rests at 0 for the percussion to come, and operator 4 two octaves up (2-foot) at 0.25, a little air.

```calmsynth
new "M1 Organ Bass.calmsynth"
replace WT1 "classic fm"
rename FM1 drawbars
setting drawbars operators 4
setting drawbars "operator 2 destination" output
setting drawbars "operator 3 destination" output
setting drawbars "operator 4 destination" output
set drawbars "operator 1 index" 1
set drawbars "operator 2 index" 0.6
set drawbars "operator 2 ratio" 2
set drawbars "operator 3 index" 0
set drawbars "operator 3 ratio" 3
set drawbars "operator 4 index" 0.25
set drawbars "operator 4 ratio" 4
```

No operator feeds another, so there are no sidebands: the sound is exactly four harmonics, the first, second, third, and fourth, at the levels set.

## 2. The amplitude envelope

A tonewheel organ is on or off. The M1's organ is a sample, and its bass falls from a firm front to a lower sustain, which gives a bass line its punch. An envelope on the voice sum's amplitude does that: it falls in 0.35 seconds to 0.65, and releases quickly.

```calmsynth
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.002
set "amp env" decay 0.35
set "amp env" sustain 0.65
set "amp env" release 0.06
```

## 3. The percussion

A Hammond's percussion strikes one harmonic, the second or the third, at each note's start and lets it die, which gives an organ a pluck. Here an envelope adds to operator 3's index, the third harmonic, up to 0.8 and falling 60 dB in 0.3 seconds. The front of each note is bright with the twelfth, and the body is the plain drawbars.

```calmsynth
insert envelope free
rename "free env1" "percussion env"
modulate "percussion env" level drawbars "operator 3 index" 0 0.8
rename mod2 "percussion depth"
setting "percussion env" "decay shape" exponential
set "percussion env" attack 0
set "percussion env" decay 0.3
set "percussion env" sustain 0
```

## 4. Playing it as a bass

One note at a time, each starting the envelopes afresh, with the velocity adding to the voice sum's dB from -6 at the softest to 0: a sampled organ answers the touch a little, where a real one does not.

```calmsynth
mono retrigger
modulate note velocity "voice sum" dB -6 0
set "voice sum" dB 0
```

## 5. Macros

Three macros: how hard the percussion strikes (punch, adding up to 0.7 to its depth), the 2-foot drawbar pulled out (bright, adding up to 0.5 to operator 4's index), and how much of the front the note holds (hold, adding up to 0.35 to the amplitude's sustain, so at 1 the organ sustains at full, as a real one does).

```calmsynth
insert macro free
rename "free macro1" punch
modulate punch value "percussion depth" maximum 0 0.7
insert macro free
rename "free macro1" bright
setting bright macro 2
modulate bright value drawbars "operator 4 index" 0 0.5
insert macro free
rename "free macro1" hold
setting hold macro 3
modulate hold value "amp env" sustain 0 0.35
save "patches/bass/M1 Organ Bass CL.calmsynth"
```

## 6. The family

Each of these starts from M1 Organ Bass and changes one thing or a few.

### 6.1. M1 Organ Bass Sub

Pull the 16-foot drawbar out, a sine an octave under the note, in place of the 2-foot: operator 4 at half the note. The bass gains a floor and loses its air.

```calmsynth
load "patches/bass/M1 Organ Bass CL.calmsynth"
set drawbars "operator 4 ratio" 0.5
set drawbars "operator 4 index" 0.6
set "voice sum" dB 0
save "patches/bass/M1 Organ Bass Sub CL.calmsynth"
```

### 6.2. M1 Organ Bass Hollow

Only odd harmonics, the first, third, and fifth, as a stopped organ pipe or a clarinet has: operator 2 moves from the octave to the fifth harmonic, the third harmonic, which the percussion strikes, is held at 0.5 beneath it, and the 2-foot goes. The tone is hollow and woody.

```calmsynth
load "patches/bass/M1 Organ Bass CL.calmsynth"
set drawbars "operator 2 ratio" 5
set drawbars "operator 2 index" 0.3
set drawbars "operator 3 index" 0.5
set drawbars "operator 4 index" 0
set "voice sum" dB -0.3
save "patches/bass/M1 Organ Bass Hollow CL.calmsynth"
```

### 6.3. M1 Organ Stab

The same organ played in chords in the middle of the keyboard: the house organ stab. It plays polyphonically, and a chorus after the voice sum gives it a little of the rotary speaker the M1's organ was recorded through. (A chorus is left off the bass: its delayed copy cancels the lowest notes against themselves.) Three notes struck at once peak together, so the percussion is halved.

```calmsynth
load "patches/bass/M1 Organ Bass CL.calmsynth"
voices 16
insert chorus before master audio
rename chorus1 rotor
set rotor mix 0.3
set rotor rate 0.8
set "percussion depth" maximum 0.4
set "voice sum" dB -4.5
save "patches/key/M1 Organ Stab CL.calmsynth"
```
