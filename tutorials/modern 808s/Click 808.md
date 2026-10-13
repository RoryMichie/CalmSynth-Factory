# Click 808

Saturation carries an 808 to a small speaker by adding harmonics to the note's body. A train of clicks does it another way: a click on every cycle of the note, high-passed so that only its top is left, is a burst of energy at 3 kHz and up repeating at the note's own frequency. The ear hears its repetition rate as a pitch, the note's, and its edges as a gritty, shaky rattle, like a speaker cone slapping at its limit. This tutorial adds clicks to Tube 808 and measures what they add.

## 1. A click on every cycle

A second wavetable oscillator beside the sine, named clicks, plays a table of a single click: every one of its 1024 harmonics at the same amplitude and all in cosine phase (a quarter cycle), which add up to one sharp spike a cycle and nothing between, then brought to a peak of 1. It follows the key as the sine does, and the pitch envelope drops it with the sine by a modulation of its own, which the drop depth macro deepens as it deepens the sine's. The two then stay locked in phase: both start each note at the start of their cycle, so each click falls where the sine crosses zero, and the click's spike never lands on the sine's peak. Were the two drops different, the click would drift to wherever the difference left it, and at the sine's peak it adds 2 dB to the patch's peak.

The clicks do not go through the voice sum, where the tube shaper would round them off; their connection there is taken away. They go through a high pass at 3 kHz, then a gain, into the output after the shaper. The amplitude envelope multiplies that gain, so the clicks start and stop with the note.

```calmsynth
load "patches/modern 808s/Tube 808 CL.calmsynth"
insert wavetable beside WT1
rename WT2 clicks
disconnect 18
table harmonics clicks "1" --phase "0.25"
table normalize clicks
table rename clicks click
modulate "pitch env" level clicks pitch 0 24 --name "click drop"
modulate "drop depth" value "click drop" maximum 0 12
insert "high pass" free
rename "free filter1" "click filter"
set "click filter" cutoff 3000
insert gain free
rename "free gain1" "click level"
set "click level" dB 12
connect clicks audio "click filter" audio
connect "click filter" audio "click level" audio
connect "click level" audio output audio
modulate "amp env" level "click level" amplitude 0 1
```

## 2. What the clicks add

On a held F1 the clicks change nothing below 1 kHz: the harmonics the tube made are where they were, the 3rd 16 dB under the fundamental and the 5th 25. Above 3 kHz they add a flat comb of harmonics, every multiple of 43.65 Hz at the same level. The loudness hardly moves, 0.2 LU, but through the 100 Hz high pass the patch now loses 8.9 LU where Tube 808 lost 11: the clicks carry it as well as the harmonics do.

The cost is the peak. A click is a spike, so the crest factor rises from 1.7 dB to 7.1, and the peak is now the clicks', not the sine's: -4.5 dBTP at 12 dB of clicks, and -1.4 at 15, over the library's limit, which is why they stop at 12.

## 3. The rattle macro

The grit macro of Tube 808 becomes rattle. It still drives the tube 12 dB harder, and now also raises the clicks 6 dB, and takes 6 dB in all off the output, which carries both: the clicks' peak stays where it was while the body under them falls, so the balance tips toward the clicks and the body grows rougher.

```calmsynth
modulate grit value "click level" dB 0 6
modulate grit value output dB 0 -2
rename grit rattle
save "patches/modern 808s/Click 808 CL.calmsynth"
```

## 4. The family

### 4.1. Click 808 Knock

The click filter at 1 kHz and the clicks 8 dB quieter: each click keeps more of its body, so it is a knock rather than a tick, a duller, woodier rattle that sits nearer the harmonics. Lower clicks are wider and less sharp, so the crest stays at the tube's 1.7 dB; through the 100 Hz high pass it loses 10.7 LU.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
set "click filter" cutoff 1000
set "click level" dB 4
save "patches/modern 808s/Click 808 Knock CL.calmsynth"
```

### 4.2. Click 808 Double

A table with the even harmonics only is a click every half cycle: the rattle is at twice the note's rate, an octave up, and as the clicks are half as far apart each is a little less sharp, the crest 5.1 dB. At the start of a deep drop the clicks come eight times as fast and more of them pass the high pass, so they sit 3 dB lower.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
table harmonics clicks "if(h % 2 == 0, 1, 0)" --phase "0.25"
table normalize clicks
set "click level" dB 9
save "patches/modern 808s/Click 808 Double CL.calmsynth"
```

### 4.3. Click 808 Clean

The tube shaper's mix to 0, so the body is the pure sine again and the clicks are its only upper part, 10 dB quieter than in Click 808 as the output comes up. On a full-range system it is a clean sub with a tick on it; through the 100 Hz high pass it loses 11.4 LU, where the bare sine loses 20.5: the clicks alone carry the note as far as the tube's harmonics did, with nothing at all between 100 Hz and 3 kHz.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
set saturation mix 0
set output dB -1
set "click level" dB 2
save "patches/modern 808s/Click 808 Clean CL.calmsynth"
```
