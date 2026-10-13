# Click 808

A train of clicks beside a clean sine, slower than the note: a click on every second cycle, at F1 about 22 a second. High-passed, the clicks add nothing to the bass; they add a regular tick in the upper range, and that tick repeats at half the note's rate. The sine stays as it was, a pure sub, but the whole sound now repeats only every two cycles, and the ear takes that slower repetition as the note's: it feels an octave lower and heavier than it is. This tutorial adds the clicks to Sine 808 and measures why a rate tied to the note reads better than a rate of its own.

## 1. A click every second cycle

A second wavetable oscillator beside the sine, named clicks, plays a table of a single click: all 1024 harmonics at one level and in cosine phase (a quarter cycle), which add up to one sharp spike a cycle and nothing between, brought to a peak of 1. Its pitch rests 12 semitones down, so it runs at half the note's frequency, one click for every two cycles of the sine. The pitch envelope drops it with the sine by a modulation of its own, which the drop depth macro deepens with the sine's, so the two keep their ratio of exactly a half through the drop.

Both oscillators start each note at the start of their cycle, and as their ratio never changes, every click falls on the same point of the sine: where the sine crosses zero, the start of its cycle, never on its peak.

The clicks go through a gain and a high pass at 3 kHz into the voice sum, so the amplitude envelope starts and stops them with the note.

```calmsynth
load "patches/modern 808s/Sine 808 CL.calmsynth"
insert wavetable beside WT1
rename WT2 clicks
table harmonics clicks "1" --phase "0.25"
table normalize clicks
table rename clicks click
insert "high pass" between 12
insert gain between 13
rename filter1 "click filter"
set "click filter" cutoff 3000
rename gain1 "click level"
set "click level" dB 8
set clicks pitch -12
modulate "pitch env" level clicks pitch 0 24 --name "click drop"
modulate "drop depth" value "click drop" maximum 0 12
```

## 2. What the clicks do

Below 1 kHz nothing changes: the held note is the pure sine, every harmonic more than 100 dB under its fundamental, and the loudness moves by 0.1 LU. Above 3 kHz the clicks are a flat comb of every multiple of 21.8 Hz.

The repetition is the point. Measured by the autocorrelation of a held F1: the whole sound repeats every 22.9 ms, the sine's cycle, as the sine is almost all of it. Through a 100 Hz high pass, which leaves what a small speaker plays, it repeats every 45.8 ms, two cycles, with a correlation of 0.80: a pulse at 21.8 Hz, an octave below the note and below the range where the ear hears a pitch, so it is felt as a slow, heavy throb under the tone. Through the same high pass the patch loses 14.1 LU, where Sine 808 loses 20.6.

The rate follows the key: 16.3 Hz at C1, 32.7 Hz at C2, so across an 808's usual keys it stays in the 15 to 30 Hz band where a pulse is felt rather than heard as a note.

A rate of its own does less. The same clicks at a fixed 20 Hz land on a different point of the sine every time, as 20 Hz and the note share no ratio: through the high pass the sound repeats only loosely, the strongest repetition at 100 ms with a correlation of 0.35, a wobble rather than a pulse. And whenever a click lands on the sine's peak the two add, so the patch peaks 8 dB higher for the same clicks, and they must be 8 to 10 dB quieter to stay under the library's limit. Click 808 Free (section 4.2) is that version.

## 3. The tick macro

A fourth macro, tick, raises the clicks by 2 dB, which brings their peak to -3.8 dBTP, against the library's limit of -3. The peak is the clicks' own: the crest is 8.5 dB against a sine's 3.

```calmsynth
insert macro free
rename "free macro1" tick
setting tick macro 4
modulate tick value "click level" dB 0 2
save "patches/modern 808s/Click 808 CL.calmsynth"
```

## 4. The family

### 4.1. Click 808 Third

A click every third cycle, 14.5 Hz at F1: the pulse is slower and more of a stutter, and the sound repeats every 68.7 ms through the high pass, correlation 0.76. The clicks are farther apart for the same level, so it loses a little more, 14.5 LU.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
set clicks pitch -19.02
save "patches/modern 808s/Click 808 Third CL.calmsynth"
```

### 4.2. Click 808 Free

The clicks at a fixed 20 Hz whatever the key, with no drop: the same pulse on every note, but wandering against the sine, a loose shake rather than a throb. To keep the peak, and the tick macro's top, under the library's limit, the clicks are 10 dB quieter: through the high pass it repeats most strongly at 100 ms with a correlation of only 0.25, and loses 19.2 LU.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
remove "click drop"
setting clicks "key tracking" 0
set clicks frequency 20
set "click level" dB -2
save "patches/modern 808s/Click 808 Free CL.calmsynth"
```

### 4.3. Click 808 Knock

The click filter at 1 kHz and the clicks 2 dB down: each click keeps more of its body, a knock rather than a tick. The pulse is the same, correlation 0.76 through the high pass, and it loses 15.2 LU.

```calmsynth
load "patches/modern 808s/Click 808 CL.calmsynth"
set "click filter" cutoff 1000
set "click level" dB 6
save "patches/modern 808s/Click 808 Knock CL.calmsynth"
```
