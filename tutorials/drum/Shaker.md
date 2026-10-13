# Shaker

A shaker is a closed shell full of beads. Each stroke throws the beads against one end, where they land not together but in a quick scatter, each bouncing back and landing again a little sooner and a little softer, until they settle; the shell rings briefly under every bead. Perry Cook's PhISEM models describe shakers this way, as many tiny collisions, each ringing a few resonances of the shell. Here the collisions are a mallet's bounces, the mallet's blow made all noise so that no two clicks are alike, and the shell is a resonator whose modes are set by a formula.

## 1. The beads

The starting patch's oscillator, WT1, becomes a mallet, the beads. Its whole blow is noise, a hardness of 6000 Hz makes each a click a sixth of a millisecond long, and its bounces are what make it a shaker: the first comes 12 milliseconds after the stroke, at full velocity, and each keeps 0.9 of the one before in strength and in the time to the next, so a stroke is a scatter of about twenty clicks, closer and softer as they go, over a tenth of a second. A softer note is thrown more gently, and its bounces come sooner.

```calmsynth
new "Shaker.calmsynth"
replace WT1 mallet
rename mallet1 beads
set beads hardness 6000
set beads noise 1
set beads "bounce time" 0.012
set beads bounciness 0.9
```

## 2. The shell

A resonator of the formula kind places its modes where its ratio formula says. A shell of wood or plastic has many modes, irregularly spaced, high above anything a drum has. The formula puts mode n at 1 plus 0.31 times n less 1, so they climb in steps of 0.31 of the lowest, and adds a tenth of `rand`, a draw from -1 to 1 that is different for each mode but the same every time, which breaks up the even spacing. From 2500 Hz, the 48 modes reach about 40 kHz, and those past the top of hearing fade out of themselves.

```calmsynth
insert resonator before "voice sum" audio
rename resonator1 shell
setting shell kind formula
setting shell modes 48
setting shell "key tracking" off
set shell frequency 2500
setting shell "ratio formula" "1 + (n - 1) * 0.31 + 0.1 * rand"
set shell decay 0.15
set shell "top decay" 0.08
```

The shell's decay of 0.15 seconds, and 0.08 at 4 kHz, is long enough that the clicks run together into a hiss with a colour, and short enough that each stroke is over before the next sixteenth.

## 3. Drive and a room

Every click is a sharp peak, and a shaker's peaks stand far above its loudness. A soft clipper driven by 12 dB takes them down without touching the hiss between, and the voice sum's dB sets the loudness. A room after the voice sum.

```calmsynth
insert "soft clipper" before "voice sum" audio
rename distortion1 drive
set drive drive 12
set "voice sum" dB 1
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.8
set room mix 0.08
```

## 4. Macros

Shake is how hard the shaker is swung: it adds up to 15 milliseconds to the time before the first bounce, so the scatter lasts more than twice as long and each stroke is a longer swish. Shell is a macro whose range runs from -1 to 1 and rests in its middle: it moves the shell from 1200 Hz lower, a big gourd, to 2500 Hz higher, a small tin. Room brings the room up.

```calmsynth
insert macro free
rename "free macro1" shake
modulate shake value beads "bounce time" 0 0.015
insert macro free
rename "free macro1" "shell size"
setting "shell size" macro 2
setting "shell size" range -- "-1 to 1"
modulate "shell size" value shell frequency -1200 2500
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 3
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value "voice sum" dB 0 -2
save "patches/drum/Shaker CL.calmsynth"
```

## 5. The family

Each starts from Shaker and changes the beads or the shell.

### 5.1. Maracas

A maraca is a gourd, bigger than a shaker's tube, with fewer, heavier seeds: the shell down to 1500 Hz and ringing a little longer, the bounces fewer and further apart.

```calmsynth
load "patches/drum/Shaker CL.calmsynth"
set shell frequency 1500
set shell decay 0.2
set beads "bounce time" 0.018
set beads bounciness 0.8
set "voice sum" dB 2.5
save "patches/drum/Maracas CL.calmsynth"
```

### 5.2. Egg Shaker

The small egg shaker is played softly and close: a short, tight stroke, its shell small and high, its beads soft.

```calmsynth
load "patches/drum/Shaker CL.calmsynth"
set shell frequency 3500
set shell decay 0.08
set beads "bounce time" 0.007
set beads hardness 4000
save "patches/drum/Egg Shaker CL.calmsynth"
```

### 5.3. Cabasa

A cabasa is a chain of steel beads wound round a ridged cylinder, scraped rather than shaken. Its beads are hard and many, so the bounces come quick and nearly as strong each time, a long metallic rasp.

```calmsynth
load "patches/drum/Shaker CL.calmsynth"
set beads hardness 12000
set beads "bounce time" 0.006
set beads bounciness 0.95
set shell frequency 4000
set shell decay 0.06
set shell "top decay" 0.04
set "voice sum" dB -1
save "patches/drum/Cabasa CL.calmsynth"
```

### 5.4. Tambourine

A tambourine adds jingles to the shaker: pairs of small metal discs that ring when the frame is shaken. A second resonator beside the shell, fed by the same beads, is the jingles: a formula of modes spread wider than the shell's and from higher up, ringing for most of half a second, so each stroke is a scatter of clicks with a metallic shimmer over it. The jingles add their own loudness, so the voice sum comes down 4 dB.

```calmsynth
load "patches/drum/Shaker CL.calmsynth"
insert resonator beside shell
rename resonator1 jingles
connect beads audio jingles audio
setting jingles kind formula
setting jingles modes 32
setting jingles "key tracking" off
set jingles frequency 4500
setting jingles "ratio formula" "1 + (n - 1) * 0.43 + 0.2 * rand"
set jingles decay 0.4
set jingles "top decay" 0.3
set "voice sum" dB -3
save "patches/drum/Tambourine CL.calmsynth"
```
