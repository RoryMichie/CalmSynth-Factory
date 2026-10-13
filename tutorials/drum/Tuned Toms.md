# Tuned Toms

The Conga and Acoustic Kick tutorials build a drum from parts: a mallet into a resonator. The instrument kit is the same idea in one module, an exciter acting on a part for every note, with everything that changes over the keyboard set as a pair, one value at the bass end and one at the treble, and the kit evening its own loudness from key to key by measuring itself. Here it becomes a set of toms across the keyboard: the part a membrane, the exciter a round hammer, the stick; every key a tom tuned to its note, the low ones ringing long and the high ones short, as a kit's floor tom and its smallest rack tom do. A fill is played as a run down the keys.

## 1. A kit of membranes

The starting patch's oscillator, WT1, is removed and the kit inserted free, with its marimba preset, the round hammer on a bar. Its voice output, each note's own drum, goes to the voice sum: the kit's audio output is the whole instrument summed once, which the voice sum's amplitude and dB do not touch, while the voice output is per voice like any oscillator's. The part becomes a membrane of 48 modes, and the marimba's tubes are switched off.

```calmsynth
new "Tuned Toms.calmsynth"
remove WT1
insert marimba free
rename "free instrument kit1" toms
connect toms voice "voice sum" audio
setting toms tubes off
setting toms part membrane
setting toms "part modes" 48
```

The pairs set the drums. A stick is harder than a marimba's mallet: 1500 Hz on the floor tom up to 4000 on the smallest, with a little noise, the wood's click, and a knock of -12 dB, the low thud of the shell under the stroke. The skins ring 1.2 seconds at the bottom of the keyboard and 0.4 at the top, their upper modes 0.15 and 0.08, and are struck at 0.4 of the way to the rim. The dynamics of 18 dB is the step from a ghost stroke to a full one.

```calmsynth
set toms "bass hardness" 1500
set toms "treble hardness" 4000
set toms dynamics 18
set toms noise 0.08
set toms "bass decay" 1.2
set toms "treble decay" 0.4
set toms "bass top decay" 0.15
set toms "treble top decay" 0.08
set toms "bass strike point" 0.4
set toms "treble strike point" 0.4
set toms knock -12
```

## 2. The pitch drop

A tom's note starts sharp and falls back within a tenth of a second, as the stroke stretches the skin, further for a harder stroke. As in the Acoustic Kick tutorial, an envelope in one-shot mode falls from 1 to nothing, here onto the kit's pitch, which is in semitones; the modulation's maximum rests at 0 and the note's velocity sets it, up to 4 semitones.

```calmsynth
insert envelope free
rename "free env1" tension
setting tension mode one-shot
set tension attack 0
set tension sustain 0
setting tension "decay shape" exponential
set tension decay 0.15
modulate tension level toms pitch 0 0
rename mod1 "tension depth"
modulate note velocity "tension depth" maximum 0 4
```

## 3. The bus

Toms ring into one another, so the strokes of a fill add up. A soft clipper after the voice sum, where every drum is summed, rounds the peaks of the whole set together, as a drum bus pushed into a compressor does; the voice sum's dB is how hard it is pushed, and a gain after it sets the patch's loudness. A room after that.

```calmsynth
insert "soft clipper" before master audio
rename distortion1 bus
set bus drive 0
set "voice sum" dB 32
insert gain before master audio
rename gain1 output
set output dB -6
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 0.9
set room mix 0.1
```

## 4. Macros

Punch adds up to 4 semitones more to the pitch drop. Ring lengthens the skins, by up to 1.5 seconds at the bottom and 0.6 at the top. Stick hardens the stick by up to 3000 Hz, toward a rimmed, cracking stroke. Room brings the room up.

```calmsynth
insert macro free
rename "free macro1" punch
modulate punch value "tension depth" maximum 0 4
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value toms "bass decay" 0 1.5
modulate ring value toms "treble decay" 0 0.6
modulate ring value output dB 0 -2
insert macro free
rename "free macro1" stick
setting stick macro 3
modulate stick value toms "bass hardness" 0 3000
modulate stick value toms "treble hardness" 0 3000
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 4
modulate "room amount" value room mix 0 0.3
modulate "room amount" value room decay 0 1
modulate "room amount" value output dB 0 -2
save "patches/drum/Tuned Toms CL.calmsynth"
```

## 5. The family

Each starts from Tuned Toms and changes the pairs.

### 5.1. Concert Toms

Concert toms have one head and no bottom skin, so they ring longer and brighter, and are struck nearer the rim.

```calmsynth
load "patches/drum/Tuned Toms CL.calmsynth"
set toms "bass decay" 2
set toms "treble decay" 0.7
set toms "bass top decay" 0.3
set toms "treble top decay" 0.15
set toms "bass strike point" 0.6
set toms "treble strike point" 0.6
set "voice sum" dB 30
save "patches/drum/Concert Toms CL.calmsynth"
```

### 5.2. Roto Toms

Roto toms are bare shells with a skin tuned by turning the drum, thin and tight, with a big pitch drop: the seventies fill. The skins an octave higher on the keys, short, and the pitch drop up to 8 semitones. The output comes up 2 dB, as the short, high drums carry less loudness.

```calmsynth
load "patches/drum/Tuned Toms CL.calmsynth"
set toms pitch 12
set toms "bass decay" 0.6
set toms "treble decay" 0.25
set "tension depth" maximum 4
set tension decay 0.25
set output dB -4
save "patches/drum/Roto Toms CL.calmsynth"
```

### 5.3. Muffled Toms

Toms with towels over them, as many seventies records have them: a fat, short thud with no ring. Short notes carry less loudness, so the bus is pushed 5 dB harder and the output brought up.

```calmsynth
load "patches/drum/Tuned Toms CL.calmsynth"
set toms "bass decay" 0.35
set toms "treble decay" 0.15
set toms "bass top decay" 0.05
set toms "treble top decay" 0.03
set "voice sum" dB 37
set output dB -4.5
save "patches/drum/Muffled Toms CL.calmsynth"
```
