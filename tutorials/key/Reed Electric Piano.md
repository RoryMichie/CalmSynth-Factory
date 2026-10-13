# Reed Electric Piano

The Wurlitzer 200A is built like the Rhodes, a hammer striking a steel part held at one end, but the part is a short flat reed rather than a long tine, the hammer is felt, and the reed swings between the fingers of an electrostatic pickup into a small transistor amplifier. The reed dies sooner, the attack has more bite, and the amplifier is pushed hard by every loud note. What comes out is nasal and reedy where the Rhodes is round, with odd harmonics as well as even, and it barks sooner. In CalmSynth the reed and its pickup are the same modules as the tine's; the amplifier is a lopsided shaper after them, driven hard enough that velocity decides how far into it each note goes.

## 1. The hammer and the reed

Replace the starting oscillator, WT1, with a mallet, and put a resonator of the tine kind between it and the voice sum: a reed held at one end has the same modes as a tine. The reed's top decay is shorter than a tine's, 0.12 seconds, so its bright upper modes are a quick bite at the front of the note; the damper stops it in 0.06 seconds when the key comes up.

```calmsynth
new "Reed Electric Piano.calmsynth"
replace WT1 mallet
rename mallet1 hammer
insert resonator before "voice sum" audio
rename resonator1 reed
setting reed kind tine
setting reed modes 4
set reed "strike point" 0.78
set reed "pickup point" 1
set reed "top decay" 0.12
setting reed damper on
set reed "damped decay" 0.06
```

## 2. Harder up the keyboard, shorter up the keyboard

The hammer rests at 600 Hz and the key adds up to 3000, harder than the tine piano's, for the Wurlitzer's bite. The reed's decay comes from a function of the key, `20 * 0.02 ^ x`: 20 seconds at the very bottom, about 7 at C2, 3 at C4, and 1.5 at C6, a third of the tine's at each key, as a short reed rings shorter than a long tine.

```calmsynth
set hammer hardness 600
modulate note key hammer hardness 0 3000
rename mod1 "hardness by key"
set reed decay 0
insert function free
rename "free fn1" "decay curve"
setting "decay curve" formula "20 * 0.02 ^ x"
modulate note key "decay curve" x 0 1
rename mod1 "key to curve"
modulate "decay curve" out reed decay 0.4 20
rename mod1 "decay by key"
```

## 3. The pickup

A pickup after the reed, a little nearer than the tine piano's and nearer its middle: distance 0.1 and offset 0.04. On its own this is already a bright electric piano, its second harmonic 19 dB under the note at a velocity of 0.4 and 4 dB under at 0.9.

```calmsynth
insert pickup before "voice sum" audio
set pickup1 distance 0.1
set pickup1 offset 0.04
set hammer amplitude 3
set hammer dynamics 24
```

## 4. The amplifier

The 200A's amplifier is what makes it a Wurlitzer. A lopsided shaper after the pickup is a tanh with its middle moved off to one side, so it rounds the top of a wave before the bottom: even harmonics from the lopsidedness, odd ones from the rounding. The pickup's output is small, a tenth of full scale or less, so the shaper's drive is high, 26 dB, which puts a soft note just at the shaper's knee and a hard one far into it. A DC blocker after it takes out the offset that both the pickup and the lopsided shape leave.

```calmsynth
insert "lopsided shaper" before "voice sum" audio
rename distortion1 amplifier
set amplifier drive 26
insert "dc blocker" before "voice sum" audio
set "voice sum" dB -2.5
```

At a velocity of 0.9 a C4's third harmonic is now as strong as its second, both about 8 dB under the note, and its fifth 16 dB under: the nasal, reedy note. At 0.4 the third is 23 dB under, so a soft note is still nearly round.

## 5. The tremolo

The Wurlitzer's tremolo is a level going up and down, not a pan. A gain after the voice sum, its amplitude multiplied by a sine at 5.5 Hz, is that. The multiplying modulation from the sine goes from 1 to 1, so it does nothing until a macro lowers its minimum. A little room reverb after it.

```calmsynth
insert gain before master audio
rename gain1 tremolo
insert sine free
rename "free VA1" "tremolo lfo"
set "tremolo lfo" frequency 5.5
modulate "tremolo lfo" audio tremolo amplitude 1 1
rename mod1 "tremolo depth"
insert reverb before master audio
rename reverb1 room
set room decay 1.5
set room mix 0.12
```

## 6. Macros

Bark adds up to 12 dB more drive into the amplifier, taking the voice sum down 5 dB as it does so that it gets dirtier and not much louder. Tremolo lowers the tremolo's minimum to 0.4, a deep throb at the top, and raises the voice sum 2 dB, as a level that dips reads quieter. Space adds to the room.

```calmsynth
insert macro free
rename "free macro1" bark
modulate bark value amplifier drive 0 12
modulate bark value "voice sum" dB 0 -5
insert macro free
rename "free macro1" "tremolo amount"
setting "tremolo amount" macro 2
modulate "tremolo amount" value "tremolo depth" minimum 0 -0.6
modulate "tremolo amount" value "voice sum" dB 0 2
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value room mix 0 0.25
modulate space value room decay 0 1.5
save "patches/key/Reed Electric Piano CL.calmsynth"
```

## 7. The family

### 7.1. Reed Piano Tremolo

The tremolo on from the start at half depth, as most Wurlitzer parts on records are played.

```calmsynth
load "patches/key/Reed Electric Piano CL.calmsynth"
set "tremolo depth" minimum 0.6
set "voice sum" dB -1
save "patches/key/Reed Piano Tremolo CL.calmsynth"
```

### 7.2. Soft Reed Piano

A softer hammer and less drive, so the amplifier only colours the loudest notes: the Wurlitzer played gently, under a vocal.

```calmsynth
load "patches/key/Reed Electric Piano CL.calmsynth"
set hammer hardness 300
set amplifier drive 18
set "voice sum" dB 2.5
save "patches/key/Soft Reed Piano CL.calmsynth"
```

### 7.3. Phased Reed Piano

A phaser after the voice sum, four stages sweeping slowly from 200 Hz to 3 kHz with a little feedback, mixed in at 0.35 so the notches move through the sound without hollowing it out: the swirling electric piano of seventies rock.

```calmsynth
load "patches/key/Reed Electric Piano CL.calmsynth"
insert phaser before tremolo audio
set phaser1 rate 0.25
set phaser1 feedback 0.3
set phaser1 mix 0.35
set "voice sum" dB -1.5
save "patches/key/Phased Reed Piano CL.calmsynth"
```

### 7.4. Overdriven Reed Piano

The amplifier driven 10 dB further and less lopsided, so the odd harmonics take over: a Wurlitzer through a cranked guitar amplifier.

```calmsynth
load "patches/key/Reed Electric Piano CL.calmsynth"
set amplifier drive 36
set amplifier bias 0.1
set "voice sum" dB -8
save "patches/key/Overdriven Reed Piano CL.calmsynth"
```
