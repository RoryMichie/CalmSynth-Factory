# Glass Bell Pad

A bell pad is two sounds in one note: a bell struck at the front, whose inharmonic ring dies away, and a soft pad swelling in under it as it fades, so a chord is heard first as a chime and then as a held glassy wash. The DX7's bell and glass patches are the source of both, and both are frequency modulation: a modulator at a ratio that is not a whole number makes partials that are not harmonics, which is a bell; a modulator many times the carrier's frequency at a small index adds a few high partials, which is glass. Here it is built in CalmSynth from a saw straight into the voice sum.

## 1. The amplitude envelope

A new patch plays a wavetable sine; this one starts from the VA oscillator's saw. The bell must strike at once, so the amplitude's attack is 3 milliseconds; the operators' own envelopes, below, shape the note from there. The release of 3.5 seconds lets a chord ring after the keys come up.

```calmsynth
new "Glass Bell Pad.calmsynth"
replace WT1 saw
insert envelope free
rename "free env1" "amp env"
modulate "amp env" level "voice sum" amplitude 0 1
set "amp env" attack 0.003
set "amp env" sustain 1
set "amp env" release 3.5
```

## 2. Four operators in two pairs

Replace VA1 with the classic FM kit and give it four operators. As made they are a stack, each feeding the one below; sending operator 3 to the output instead makes two pairs side by side: 2 into 1, and 4 into 3. Operator 2 at a ratio of 3.5 makes the bell: a carrier at 1 modulated at 3.5 has partials at 1, 2.5, 4.5, 6, 8, and so on, which are no harmonic series. Operator 4 at a ratio of 14 makes the glass: around a carrier at 1 it adds partials at 13 and 15 times the note, high and faint, which shimmer. Operator 3 sits at a ratio of 1.002, a hair off operator 1, so the two carriers beat slowly against each other.

Every index rests at 0 but the glass's, as the envelopes will add to them.

```calmsynth
replace VA1 "classic fm"
setting FM1 operators 4
setting FM1 "operator 3 destination" output
set FM1 "operator 2 ratio" 3.5
set FM1 "operator 3 ratio" 1.002
set FM1 "operator 4 ratio" 14
set FM1 "operator 1 index" 0
set FM1 "operator 2 index" 0
set FM1 "operator 3 index" 0
set FM1 "operator 4 index" 0.5
```

## 3. The bell's envelope

One envelope drives both of the bell's operators: the carrier's index, which is its loudness, and the modulator's, which is its brightness. Its decay is exponential, 4 seconds to fall 60 dB, with no sustain, so the bell rings away completely; and because the brightness falls with the loudness, its upper partials die first, as a struck bell's do.

```calmsynth
insert envelope free
rename "free env1" "bell env"
setting "bell env" "decay shape" exponential
set "bell env" attack 0.002
set "bell env" decay 4
set "bell env" sustain 0
set "bell env" release 4
modulate "bell env" level FM1 "operator 1 index" 0 0.5
modulate "bell env" level FM1 "operator 2 index" 0 1.5
rename mod2 "bell level"
rename mod3 "strike depth"
```

A bell struck harder is brighter. The velocity adds up to 2 to how far the envelope throws the modulator, by moving the strike depth's maximum, so a soft chord chimes and a hard one clangs.

```calmsynth
modulate note velocity "strike depth" maximum 0 2
```

Measured on a held C4, the bell's partials are at 2.5, 4.5, 6 and 8 times the note, each falling away within 1 to 3 seconds, the highest first.

## 4. The pad's swell

A second envelope fades the glass pair in: an attack of 1.2 seconds, full sustain, and the amplitude's long release. As the bell fades, the pad has arrived, so the chord goes on as a soft tone with the glass partials at 13 and 15 times the note shimmering above it, about 12 dB under it.

```calmsynth
insert envelope free
rename "free env1" "pad env"
set "pad env" attack 1.2
set "pad env" sustain 1
set "pad env" release 3.5
modulate "pad env" level FM1 "operator 3 index" 0 0.35
```

## 5. Chorus and room

A chorus widens the pad, and a reverb gives the bell somewhere to ring. The voice sum's dB brings the patch to the library's loudness.

```calmsynth
insert chorus before master audio
set chorus1 mix 0.35
insert reverb before master audio
set reverb1 mix 0.2
set reverb1 decay 5
set "voice sum" dB 2.5
```

## 6. Macros

Glass, the main gesture, raises the glass operator's index, from a faint shimmer to a bright, crystalline edge. Ring lengthens the bell's decay, so the chime carries on into the pad. Swell slows the pad's fade-in. Space brings in the reverb, lowering the voice sum as it does.

```calmsynth
insert macro free
rename "free macro1" glass
modulate glass value FM1 "operator 4 index" 0 1.2
insert macro free
rename "free macro1" ring
setting ring macro 2
modulate ring value "bell env" decay 0 8
insert macro free
rename "free macro1" swell
setting swell macro 3
modulate swell value "pad env" attack 0 4
insert macro free
rename "free macro1" space
setting space macro 4
modulate space value reverb1 mix 0 0.25
modulate space value reverb1 decay 0 5
modulate space value "voice sum" dB 0 -4
save "patches/pad/Glass Bell Pad CL.calmsynth"
```

## 7. The family

Each of these starts from Glass Bell Pad and changes one thing or a few.

### 7.1. Glass Bell Pad Tubular

With the bell's modulator at a ratio of 1.4 instead of 3.5, the partials crowd closer together, and one falls below the note: measured on a C4, they are at 0.4, 1, 1.8, 2.4, 3.2 and 3.8 times it. The strike is darker and gong-like, nearer a tubular bell than a glass one.

```calmsynth
load "patches/pad/Glass Bell Pad CL.calmsynth"
set FM1 "operator 2 ratio" 1.4
save "patches/pad/Glass Bell Pad Tubular CL.calmsynth"
```

### 7.2. Glass Bell Pad Octave

With the pad's carrier an octave up, at a ratio of 2.002, the swell rises above the bell instead of filling under it, and the glass partials, still 14 times the note away from their carrier, fall at 12 and 16 times the note: an airier, music-box chord.

```calmsynth
load "patches/pad/Glass Bell Pad CL.calmsynth"
set FM1 "operator 3 ratio" 2.002
save "patches/pad/Glass Bell Pad Octave CL.calmsynth"
```
