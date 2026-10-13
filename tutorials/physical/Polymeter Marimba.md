# Polymeter Marimba

Two marimbas, one held key. The low one plays a figure of five notes, the high one a figure of seven, both on the same sixteenths. Five and seven share no factor, so the two figures meet at their beginnings only once every thirty-five sixteenths, a little over two bars, and in between every pairing of a low note with a high one comes round exactly once. This is the polymeter of Steve Reich's and Philip Glass's mallet music, and of West African bell and drum ensembles before them: simple parts that never stop changing against each other.

Each marimba is built from parts: a mallet, which gives a blow, into a resonator, which rings at the modes of a bar. Each has its own counter and its own map of notes, and one clock strikes both.

## 1. The low bar

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. A resonator, inserted before the voice sum's audio, takes the starting saw; replacing the saw with a mallet makes the mallet strike it. A marimba's bars are cut away underneath so that their second mode is two octaves above the first and the third about three octaves and a third above, where a plain bar's are at 2.76 and 5.40 times. The resonator's formula kind takes the ratios as a formula of the mode's number n: 1, 4, and 9.9, three modes, each quieter by its number. The bar rings 1.2 seconds at its lowest mode and 0.3 at 4 kHz. The mallet's hardness of 1500 Hz is a hard rubber mallet; it brings the note's velocity into the blow of itself, softer and duller for a softer note. A pan puts the low bar a little to the left.

```calmsynth
new "Polymeter Marimba.calmsynth"
replace WT1 saw
insert resonator before "voice sum" audio
rename resonator1 "low bar"
replace VA1 mallet
rename mallet1 "low mallet"
setting "low bar" kind formula
setting "low bar" modes 3
setting "low bar" "ratio formula" "if(n < 2, 1, if(n < 3, 4, 9.9))"
setting "low bar" "level formula" "1 / n"
set "low bar" decay 1.2
set "low bar" "top decay" 0.3
set "low mallet" hardness 1500
insert pan before "voice sum" audio
rename pan1 "low pan"
set "low pan" pan -0.4
```

## 2. The clock and the figure of five

A square LFO at 8 Hz, tempo synced and restarting with the note, ticks sixteenths, and every opening of it strikes the mallet again: a mallet's trigger is a gate, and each opening is a blow. A counter of five counts the ticks, reset by the key, and its step, 0 to 1 in quarters, goes into a map of five entries: the key, its fifth, its minor third, the fifth again, and its minor seventh. The map's output modulates the bar's pitch from 0 to 10, its lowest and highest outs, so the notes pass through as they are; the modulation is renamed low tuning. The bar is retuned at the same tick as it is struck, so each blow rings its own note.

```calmsynth
insert square free
rename "free VA1" clock
set clock frequency 8
setting clock "tempo sync" on
setting clock retrigger "every note"
connect clock audio "low mallet" trigger
insert counter free
rename "free counter1" "five steps"
setting "five steps" count 5
connect clock audio "five steps" trigger
connect note gate "five steps" reset
insert map free
rename "free map1" "five notes"
connect "five steps" step "five notes" in
setting "five notes" entries 5
set "five notes" "entry 1 in" 0.0
set "five notes" "entry 1 out" 0
set "five notes" "entry 2 in" 0.25
set "five notes" "entry 2 out" 7
set "five notes" "entry 3 in" 0.5
set "five notes" "entry 3 out" 3
set "five notes" "entry 4 in" 0.75
set "five notes" "entry 4 out" 7
set "five notes" "entry 5 in" 1.0
set "five notes" "entry 5 out" 10
modulate "five notes" out "low bar" pitch 0 10
rename mod1 "low tuning"
```

## 3. The high bar and the figure of seven

The second marimba is made the other way round: a pan made free and connected to the voice sum, a resonator inserted before the pan, and a mallet before the resonator, so the chain goes only into its own pan. Its bar is tuned as the first and rings a little shorter, its mallet is harder, at 2500 Hz, for a brighter top line, and it sits a little to the right. Its counter counts seven, and its map of seven entries climbs above the octave: the octave, the minor tenth, the eleventh, the twelfth, the tenth again, the fourteenth, and the twelfth again. Its modulation is renamed high tuning.

```calmsynth
insert pan free
rename "free pan1" "high pan"
set "high pan" pan 0.4
connect "high pan" audio "voice sum" audio
insert resonator before "high pan" audio
rename resonator1 "high bar"
setting "high bar" kind formula
setting "high bar" modes 3
setting "high bar" "ratio formula" "if(n < 2, 1, if(n < 3, 4, 9.9))"
setting "high bar" "level formula" "1 / n"
set "high bar" decay 0.8
set "high bar" "top decay" 0.25
insert mallet before "high bar" audio
rename mallet1 "high mallet"
set "high mallet" hardness 2500
connect clock audio "high mallet" trigger
insert counter free
rename "free counter1" "seven steps"
setting "seven steps" count 7
connect clock audio "seven steps" trigger
connect note gate "seven steps" reset
insert map free
rename "free map1" "seven notes"
connect "seven steps" step "seven notes" in
setting "seven notes" entries 7
set "seven notes" "entry 1 in" 0.0
set "seven notes" "entry 1 out" 12
set "seven notes" "entry 2 in" 0.166667
set "seven notes" "entry 2 out" 15
set "seven notes" "entry 3 in" 0.333333
set "seven notes" "entry 3 out" 17
set "seven notes" "entry 4 in" 0.5
set "seven notes" "entry 4 out" 19
set "seven notes" "entry 5 in" 0.666667
set "seven notes" "entry 5 out" 15
set "seven notes" "entry 6 in" 0.833333
set "seven notes" "entry 6 out" 22
set "seven notes" "entry 7 in" 1.0
set "seven notes" "entry 7 out" 19
modulate "seven notes" out "high bar" pitch 12 22
rename mod1 "high tuning"
```

## 4. Level and room

A struck part rings on of itself and lets its voice go when it has died away, so the patch needs no envelope: the voice sum's amplitude goes to 1, where the starting patch had 0.25 for its saw. A lush reverb, at a mix of 0.15, is the hall.

```calmsynth
set "voice sum" amplitude 1
set "voice sum" dB 2
insert "lush reverb" before master audio
rename "lush reverb1" hall
set hall mix 0.15
```

## 5. Macros

Hardness makes both mallets harder, up to 3000 Hz more, from rubber towards wood. Ring lengthens both bars' decays, by up to double, and as the notes then pile up on each other it takes the voice sum down by up to 2.5 dB to keep the patch about as loud. Space raises the hall's mix, and the voice sum by up to 3 dB with it, as the reverb's mix takes the dry sound down while it brings the wet up.

```calmsynth
insert macro free
rename "free macro1" hardness
modulate hardness value "low mallet" hardness 0 3000
modulate hardness value "high mallet" hardness 0 3000
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "low bar" decay 0 1.2
modulate ring value "high bar" decay 0 0.9
modulate ring value "voice sum" dB 0 -2.5
insert macro free
rename "free macro1" space
setting space macro 3
modulate space value hall mix 0 0.35
modulate space value "voice sum" dB 0 3
save "patches/physical/Polymeter Marimba CL.calmsynth"
```

## 6. The family

### 6.1. Polymeter Marimba Major

The thirds and sevenths of both figures moved to the major: the low figure plays the key, fifth, major third, fifth, and sixth; the high one the octave, major tenth, eleventh, twelfth, tenth, thirteenth, and twelfth.

```calmsynth
load "patches/physical/Polymeter Marimba CL.calmsynth"
set "five notes" "entry 3 out" 4
set "five notes" "entry 5 out" 9
set "seven notes" "entry 2 out" 16
set "seven notes" "entry 5 out" 16
set "seven notes" "entry 6 out" 21
set "low tuning" maximum 9
set "high tuning" maximum 21
save "patches/physical/Polymeter Marimba Major CL.calmsynth"
```

A map's output declares its lowest and highest outs as they rest, and each figure's highest has come down a semitone, so each tuning modulation's maximum comes down with it; left as it was, every note would be stretched.

### 6.2. Polymeter Marimba Eighths

The clock at 4 Hz: eighths, half as fast, the figures meeting every thirty-five eighths, more than four bars. The bars ring on between the blows.

```calmsynth
load "patches/physical/Polymeter Marimba CL.calmsynth"
set clock frequency 4
save "patches/physical/Polymeter Marimba Eighths CL.calmsynth"
```

### 6.3. Polymeter Marimba Glass

Both resonators become plain bars, with the inharmonic modes of a glockenspiel's or a vibraphone's untuned bar, 1, 2.76, and 5.40, and eight of them; the mallets harder, at 5000 Hz, wood or metal on metal. The figures sound in a bell tone with no fixed pitch above its lowest mode. A plain bar's lowest mode stands still about a fifth of the way from each end, close to the resonator's resting strike point of 0.3 and pickup point of 0.75, where it is barely struck or heard; struck in the middle and heard at the end, it rings fully, and the middle strike leaves out the modes that are still there, the second and fourth, for a purer tone. The voice sum comes up 4 dB to match the rest.

```calmsynth
load "patches/physical/Polymeter Marimba CL.calmsynth"
setting "low bar" kind bar
setting "high bar" kind bar
setting "low bar" modes 8
setting "high bar" modes 8
set "low mallet" hardness 5000
set "high mallet" hardness 5000
set "low bar" "strike point" 0.5
set "high bar" "strike point" 0.5
set "low bar" "pickup point" 0
set "high bar" "pickup point" 0
set "voice sum" dB 6
save "patches/physical/Polymeter Marimba Glass CL.calmsynth"
```
