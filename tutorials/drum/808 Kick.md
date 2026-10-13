# 808 Kick

The Roland TR-808's bass drum has no oscillator. Its heart is a bridged-T network, two capacitors and a resistor around an op-amp, which is a resonant filter so near to ringing that a single short pulse of 1 millisecond, the drum's trigger, sets it ringing like a struck bell at about 50 Hz, dying away over a second or so. That is the whole idea: a resonance struck by a pulse. Two smaller things make it the 808 rather than any sine: the note starts a few hertz sharp and sinks onto its pitch as it dies, and some of the trigger pulse leaks through to the output as a click. Here each is built in CalmSynth from the starting patch, and compared at each step with recordings of a real 808.

## 1. A pulse into a resonance

The starting patch's oscillator, WT1, becomes a mallet, which gives one short blow at each note: here it is the trigger pulse. A resonator after it is the bridged-T. Its formula kind with a single mode is one resonance and nothing else, the purest ringing CalmSynth has; with key tracking off it rings at its own frequency whatever key is played, 50.3 Hz, which is where the 808s in the collection measured ring at the end of their notes.

```calmsynth
new "808 Kick.calmsynth"
replace WT1 mallet
rename mallet1 pulse
set pulse hardness 550
insert resonator before "voice sum" audio
rename resonator1 "bridged T"
setting "bridged T" kind formula
setting "bridged T" modes 1
setting "bridged T" "key tracking" off
set "bridged T" frequency 50.3
set "bridged T" decay 1.2
mono retrigger
```

The pulse's hardness of 550 Hz makes the blow last 1.8 milliseconds, the length of the first swing of the 808's waveform. A resonance is rung by the area of what strikes it, not its shape, so the hardness changes only the click, which section 3 makes use of; the ring is the same. The decay of 1.2 seconds is the time for the ring to fall 60 dB, which is where a middling 808 decay setting measured. A resonator rings on by itself after the key, so the patch needs no amplitude envelope. Mono with retriggering strikes the same resonance again at every hit while it still rings, as the one circuit in the machine is struck again.

## 2. The pitch that sinks

Measured period by period, a real 808 kick begins at 57 Hz and sinks to 50.3 over the first few hundred milliseconds. The circuit's resonance shifts a little with how hard it is swinging, so the pitch follows the ring's own fall. An envelope adds 7 Hz to the resonance's frequency at the start and falls away exponentially.

```calmsynth
insert envelope free
rename "free env1" "pitch env"
modulate "pitch env" level "bridged T" frequency 0 7
rename mod1 "pitch drop"
set "pitch env" attack 0
set "pitch env" sustain 0
setting "pitch env" "decay shape" exponential
set "pitch env" decay 0.65
setting "pitch env" mode one-shot
```

The pitch envelope's decay is about half the ring's. That ratio held in every 808 recording measured, the long and the short alike: the pitch falls 60 dB of the way in 0.55 of the time the ring takes, which is what a pitch shift going as the square of the swing's size gives. The envelope plays one-shot so that how long the key is held does not change the drop.

## 3. The click

The trigger pulse leaks through to the 808's output. On a recording it is the first swing, a sharp dip lasting under 2 milliseconds before the ring takes over, and it is as tall as the ring itself. A band pass at 300 Hz takes it from the mallet, which turns the pulse into one swing up and back, and a gain at an amplitude of 2 sets its size beside the ring.

```calmsynth
insert "band pass" free
rename "free filter1" "click band"
set "click band" cutoff 300
set "click band" Q 1
insert gain free
rename "free gain1" click
set click amplitude 2
connect pulse audio "click band" audio
connect "click band" audio click audio
connect click audio "voice sum" audio
```

The 808's click dips before it rises, and this one rises first. The ear does not tell the two apart, and section 4's shaper squashes the side this one swings to, which leaves the patch about 1 dB more room under its peak. The click is what lets an 808 kick be heard on small speakers that cannot play 50 Hz at all.

## 4. The circuit's colour

A recording of an 808 kick is not a pure sine: its second harmonic is 30 dB under the first and its third 40 dB under, from the circuit's transistors and the mixer after them. A lopsided shaper, a tanh pushed off centre, makes both: the push makes the even harmonics and the curve the odd. It goes before the voice sum, after both the ring and the click.

```calmsynth
insert "lopsided shaper" before "voice sum" audio
rename distortion1 saturation
set saturation drive 11
set saturation bias 0.3
set "voice sum" dB 11
```

A drive of 11 dB with a bias of 0.3 brings the second harmonic to 28 dB under the first and the third to 45 dB under, as the recordings have them. The drive also gives the velocity something to do: the mallet already strikes a softer note more softly and more dully, and a harder note drives the shaper harder, so an accented hit is louder and a little rougher, as the 808's accent is. The voice sum's dB sets the patch's loudness for browsing.

## 5. Macros

Four macros reach what an 808's owner turns: the decay knob (macro 1), how much click, a tuning, and how hard the drum is driven into whatever follows it.

Decay lengthens the ring and the pitch drop together, keeping the ratio of section 2, so a long 808 sinks slowly as the real one does; a longer ring is louder and is still ringing when the next hit strikes it, so the voice sum comes down 3 dB as it goes. Round takes the click away, multiplying the click's gain from 1 to 0, for a kick that blooms rather than knocks. Tune raises the resonance by up to 25 Hz, about seven semitones, and takes 2 dB off, as a higher note reads louder. Drive pushes the shaper 18 dB harder and takes the voice sum down 12 dB as it does, so turning it changes the sound more than its loudness.

```calmsynth
insert macro free
rename "free macro1" decay
modulate decay value "bridged T" decay 0 2.3
modulate decay value "pitch env" decay 0 1.2
modulate decay value "voice sum" dB 0 -3
insert macro free
rename "free macro1" round
setting round macro 2
modulate round value click amplitude 1 0
insert macro free
rename "free macro1" tune
setting tune macro 3
modulate tune value "bridged T" frequency 0 25
modulate tune value "voice sum" dB 0 -2
insert macro free
rename "free macro1" drive
setting drive macro 4
modulate drive value saturation drive 0 18
modulate drive value "voice sum" dB 0 -12
rename mod8 "drive trim"
save "patches/drum/808 Kick CL.calmsynth"
```

## 6. The family

Each of these starts from 808 Kick and changes a few things.

### 6.1. 808 Kick Long

The decay turned up, as on the hip-hop 808: a ring of 3.3 seconds and a pitch drop of 1.8, which still sinks audibly a third of a second in. This was set against a long recording of the machine.

```calmsynth
load "patches/drum/808 Kick CL.calmsynth"
set "bridged T" decay 3.3
set "pitch env" decay 1.8
set saturation drive 14
set saturation bias 0.2
set "voice sum" dB 7
save "patches/drum/808 Kick Long CL.calmsynth"
```

### 6.2. 808 Kick Short

The decay turned down, the dry thump of early electro: the ring falls in 0.7 seconds and the pitch in 0.38.

```calmsynth
load "patches/drum/808 Kick CL.calmsynth"
set "bridged T" decay 0.7
set "pitch env" decay 0.38
set "voice sum" dB 12
save "patches/drum/808 Kick Short CL.calmsynth"
```

### 6.3. 808 Kick Driven

The drum driven hard into the shaper, as it is run through a distortion pedal in trap: the ring is near a square at its loudest and rounds back to a sine as it dies, so the note thins out over its length. Already driven, the drive macro has less to add, so it takes only 4 dB off as it goes.

```calmsynth
load "patches/drum/808 Kick CL.calmsynth"
set saturation drive 26
set saturation bias 0.15
set "voice sum" dB 1
set "drive trim" maximum -4
save "patches/drum/808 Kick Driven CL.calmsynth"
```

### 6.4. 606 Kick

The TR-606, the 808's small sibling, has the same bridged-T kick tuned higher and damped harder: in its recording it rings at 62 Hz, falls 60 dB in about a quarter of a second, and barely sinks at all, its first cycle at 58 Hz and every one after at 62. The resonance is raised and shortened, the pitch drop cut to 1 Hz over a tenth of a second, the shaper eased, and the click halved, as a kick this short has nothing to hide its click behind. Against the 606's recording the heard difference is 4.8 dB on average, most of it a little more click above 1 kHz in the machine.

```calmsynth
load "patches/drum/808 Kick CL.calmsynth"
set "bridged T" frequency 62
set "bridged T" decay 0.26
set "pitch drop" maximum 1
set "pitch env" decay 0.1
set saturation drive 8
set click amplitude 1
set "voice sum" dB 14.4
save "patches/drum/606 Kick CL.calmsynth"
```

