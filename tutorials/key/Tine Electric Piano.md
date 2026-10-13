# Tine Electric Piano

The Rhodes is a hammer, a tine, and a pickup. A neoprene-tipped hammer strikes a thin steel rod held at one end, the tine; the tine swings in front of a magnetic pickup, and the pickup turns the swing into voltage. The tine on its own is nearly a sine, with a bright clang of its upper modes for the first instant. Almost everything that makes it sound like an electric piano happens at the pickup: the flux through the coil is not a straight line of where the tine is, so a tine swinging further is bent into harmonics. A soft note is round and a hard one barks. In CalmSynth those three parts are three modules, and the bark comes from the physics, not from an envelope or a velocity mapping.

## 1. The hammer and the tine

The starting patch is a wavetable sine, WT1, into the voice sum. Replace it with a mallet, which gives one blow a note, and put a resonator between it and the voice sum. The resonator's kind is tine, a bar held at one end, whose modes are at 1, 6.27, 17.55, and 34.39 times the note: four modes are all a tine has worth hearing. The strike point near the held end and the pickup point at the free tip are where a Rhodes is struck and heard.

```calmsynth
new "Tine Electric Piano.calmsynth"
replace WT1 mallet
rename mallet1 hammer
insert resonator before "voice sum" audio
rename resonator1 tine
setting tine kind tine
setting tine modes 4
set tine "strike point" 0.78
set tine "pickup point" 1
set tine "top decay" 0.2
setting tine damper on
set tine "damped decay" 0.1
```

The top decay of 0.2 seconds is how long the modes up near 4 kHz ring: the clang of the second mode, at six and a quarter times the note, is there for the first fraction of a second and gone, which is the Rhodes's bell at the front of each note. The damper comes down when the key is let go and stops the tine in a tenth of a second, as the felt dampers do. No envelope is needed: the tine rings for as long as it rings, and holds its voice until it has died away.

## 2. A hammer and a decay that follow the keyboard

On a real instrument a low tine is long and heavy and rings for many seconds, and a high one is short and dies quickly; the hammers are harder up the keyboard too. Two modulations from the note's key make both. The hammer's hardness rests at 300 Hz and the key adds up to 2700, so a C4 is struck at about 1600 Hz and the top of the keyboard at 3000: a harder hammer reaches higher modes and is brighter.

The decay is a curve, not a line, so it goes through a function. The key comes into the function's x from 0 to 1, and the formula `60 * 0.02 ^ x` gives 60 seconds at the bottom of the keyboard falling by the same ratio each octave: about 20 seconds at C2, 9 at C4, 4.5 at C6. The function's output is modulated onto the tine's decay, which rests at 0, by the function's own lowest and highest, so its numbers pass through unchanged.

```calmsynth
set hammer hardness 300
modulate note key hammer hardness 0 2700
rename mod1 "hardness by key"
set tine decay 0
insert function free
rename "free fn1" "decay curve"
setting "decay curve" formula "60 * 0.02 ^ x"
modulate note key "decay curve" x 0 1
rename mod1 "key to curve"
modulate "decay curve" out tine decay 1.2 60
rename mod1 "decay by key"
```

## 3. The pickup

Insert a pickup between the tine and the voice sum. Its distance is how far off the pickup sits, where a swing of full scale is 1: a tine swinging less than the distance comes through nearly as it is, and one swinging as far as the distance or further is bent hard. Its offset is how far to one side of the pickup the tine rests. Exactly in front, the two halves of each swing look alike to the pickup and the note comes out an octave up; to one side, the note itself comes through with its second and third harmonics beside it, which is how a Rhodes is voiced.

```calmsynth
insert pickup before "voice sum" audio
rename pickup1 pickup
set pickup distance 0.12
set pickup offset 0.06
set hammer amplitude 3
set hammer dynamics 24
```

The hammer's amplitude of 3 makes a hard note swing the tine past the distance, and its dynamics of 24 dB make a soft note swing a sixteenth as far. So velocity is the bark: at a velocity of 0.3 the second harmonic of a C4 measures 26 dB under the note, at 0.6 it is 12 dB under, and at 0.9 it is as loud as the note itself.

## 4. Taking out the offset

The pickup gives out the flux through its coil, and a tine swinging to one side of it changes the flux more on one side than the other, so beside the sound there is a slow offset that rises with each note and falls as it dies. A real coil gives out only the flux's changes and so never passes it. A DC blocker after the pickup takes it out. It is no sound, but it was taking about 5 dB of headroom in a chord, which now goes to loudness instead. The pickup's output is small, its distance's worth at most, so the voice sum's dB of 15 brings the patch up to the library's loudness.

```calmsynth
insert "dc blocker" before "voice sum" audio
set "voice sum" dB 15
```

## 5. The suitcase

A Rhodes Suitcase's amplifier pans the sound from side to side, its stereo tremolo; a pan after the voice sum, moved by a sine at 4.5 Hz, is the same. The modulation from the sine starts at nothing either way, so the patch is dry and still until a macro opens it. A chorus of one copy, whose right side swings a quarter cycle behind its left as the classic stereo choruses do, at a mix of 0 for the same reason, and a little of a short room reverb finish the chain.

```calmsynth
insert sine free
rename "free VA1" "tremolo lfo"
set "tremolo lfo" frequency 4.5
insert pan before master audio
rename pan1 suitcase
modulate "tremolo lfo" audio suitcase pan 0 0
rename mod1 "tremolo depth"
insert chorus before master audio
rename chorus1 chorus
set chorus mix 0
setting chorus copies 1
insert reverb before master audio
rename reverb1 room
set room decay 1.8
set room mix 0.12
```

## 6. Macros

Four gestures. Bark brings the pickup nearer, from 0.12 to 0.05, so every velocity barks more; a nearer pickup squeezes the loud swings, so the same macro raises the voice sum to keep the level. Tremolo opens the suitcase's pan to 0.8 either way. Chorus mixes the chorus in up to half. A pan turns one side down and a chorus mixes the sound with a copy unlike it, both of which read quieter, so each of these raises the voice sum a little too, by 1 and 1.5 dB at their tops; space adds up to 0.25 to the room's mix and 1.5 seconds to its decay.

```calmsynth
insert macro free
rename "free macro1" bark
modulate bark value pickup distance 0 -0.07
rename mod1 "bark distance"
modulate bark value "voice sum" dB 0 5
rename mod1 "bark level"
insert macro free
rename "free macro1" tremolo
setting tremolo macro 2
modulate tremolo value "tremolo depth" minimum 0 -0.8
modulate tremolo value "tremolo depth" maximum 0 0.8
modulate tremolo value "voice sum" dB 0 1
insert macro free
rename "free macro1" "chorus amount"
setting "chorus amount" macro 3
modulate "chorus amount" value chorus mix 0 0.5
modulate "chorus amount" value "voice sum" dB 0 1.5
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value room mix 0 0.25
modulate space value room decay 0 1.5
save "patches/key/Tine Electric Piano CL.calmsynth"
```

## 7. The family

Each of these starts from Tine Electric Piano and changes one thing or a few.

### 7.1. Tine Piano Bell

With the tine resting nearly in front of the pickup, the two halves of each swing come out alike and the octave above the note takes over: a hollow, glassy tone, as a Rhodes voiced for its bell is. A harder hammer adds the clang of the tine's upper modes.

```calmsynth
load "patches/key/Tine Electric Piano CL.calmsynth"
set pickup offset 0.015
set hammer hardness 800
set "voice sum" dB 14
save "patches/key/Tine Piano Bell CL.calmsynth"
```

### 7.2. Barking Tine Piano

The pickup close in and the hammer swinging the tine further: even a moderate velocity barks, and a hard one growls, the sound of a Mark I pushed through an amplifier.

```calmsynth
load "patches/key/Tine Electric Piano CL.calmsynth"
set pickup distance 0.08
set "bark distance" maximum -0.04
set hammer amplitude 4
set "voice sum" dB 17.5
save "patches/key/Barking Tine Piano CL.calmsynth"
```

### 7.3. Suitcase Tremolo Piano

The suitcase's pan moving from the start, 0.6 either way, and the room a little larger: the slow-jam electric piano as it comes out of its own amplifier.

```calmsynth
load "patches/key/Tine Electric Piano CL.calmsynth"
set "tremolo depth" minimum -0.6
set "tremolo depth" maximum 0.6
set room mix 0.16
set "voice sum" dB 16
save "patches/key/Suitcase Tremolo Piano CL.calmsynth"
```

### 7.4. Mellow Tine Piano

A soft hammer that hardens less up the keyboard, and the pickup further off, so only the hardest notes bark: the round, warm electric piano of chillout and late-night R&B.

```calmsynth
load "patches/key/Tine Electric Piano CL.calmsynth"
set hammer hardness 200
set "hardness by key" maximum 1000
set pickup distance 0.2
set "bark level" maximum 2
set "voice sum" dB 13
save "patches/key/Mellow Tine Piano CL.calmsynth"
```
