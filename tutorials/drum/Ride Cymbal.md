# Ride Cymbal

A cymbal is a thin metal plate, and a plate's modes are nothing like a drum's or a string's: they are packed evenly through the whole range, hundreds of them, so that above a few hundred hertz no single one is heard and they merge into a shimmer. A ride is a heavy cymbal played with the stick's tip on its bow, for a clear ping each stroke over a wash that builds as it is played. Here it is a resonator of the plate kind with 512 modes, its lowest ones turned down so the shimmer is all that is left, struck by a hard mallet.

## 1. A stick on a plate

The starting patch's oscillator, WT1, becomes a mallet, the stick, and a resonator goes after it, the cymbal. The plate kind gives a rectangular plate's modes, at m squared plus n over the aspect squared for every pair of whole numbers: there are as many between 2 and 3 kHz as between 7 and 8, which is what makes a plate shimmer rather than ring. With the lowest at 40 Hz, 512 modes reach past 12 kHz.

```calmsynth
new "Ride Cymbal.calmsynth"
replace WT1 mallet
rename mallet1 stick
set stick hardness 6000
set stick noise 0.2
insert resonator before "voice sum" audio
rename resonator1 cymbal
setting cymbal kind plate
setting cymbal modes 512
setting cymbal "key tracking" off
set cymbal frequency 40
set cymbal decay 5
set cymbal "top decay" 4
set cymbal "strike point" 0.37
set cymbal "pickup point" 0.21
setting cymbal "level formula" "min(1, (n / 100) ^ 1.5)"
```

A hardness of 6000 Hz is the stick's tip on metal, a sixth of a millisecond, which reaches the top of the plate; a fifth of the blow is noise, the tick of the tip. The decay is 5 seconds at the lowest mode and the top decay 4 at 4 kHz, so the shimmer does not die much faster than the body, as on a heavy cymbal. The level formula leaves the modes from the hundredth up as they are and turns those below down by the power of 1.5, so the plate's low modes, which a real cymbal barely radiates, are 30 to 50 dB under the shimmer; what is left peaks between 2 and 5 kHz.

## 2. Width

A cymbal heard from a pair of microphones above it sounds wide, because each hears the plate's hundreds of modes in its own mix of phases. A resonator works its two sides as one while what comes in and its pitch are the same on both; tuning the right side a hair apart makes them ring apart. A constant modulated onto the right side of the cymbal's frequency alone does it: 0.01 Hz on 40, a quarter of a hundredth of a semitone, which over a cymbal's seconds of ringing drifts every mode's phase apart on the two sides.

```calmsynth
insert constant free
rename "free const1" spread
modulate spread out cymbal frequency 0 0.01 --side right
```

## 3. One cymbal, and a room

A cymbal is one plate, so the patch is mono with retriggering: each stroke lands on the plate still ringing from the last, and the wash builds as the ride is played, as it does on the real one. A room after the voice sum, and the voice sum's dB for loudness.

```calmsynth
mono retrigger
set "voice sum" dB 4.5
insert "classic reverb" before master audio
rename "classic reverb1" room
set room decay 1.2
set room mix 0.08
```

## 4. Macros

Wash lengthens the shimmer: up to 6 seconds more on the top decay and 4 more on the decay, from a dry ride to one that roars. Shoulder moves from the tip toward the shoulder of the stick, softer and broader on the cymbal: it takes the hardness down by up to 2500 Hz, darkening the ping and leaving the wash under it, and as a softer blow rings the shimmer less, it brings the voice sum up 4 dB to keep the loudness. The modulations that set how far the macros reach, and how they keep the loudness, are renamed so the family can change them. Width spreads the sides further apart. Room brings the room up.

```calmsynth
insert macro free
rename "free macro1" wash
modulate wash value cymbal "top decay" 0 6
modulate wash value cymbal decay 0 4
modulate wash value "voice sum" dB 0 -3
rename mod4 "wash level"
insert macro free
rename "free macro1" shoulder
setting shoulder macro 2
modulate shoulder value stick hardness 0 -2500
rename mod4 "shoulder depth"
modulate shoulder value "voice sum" dB 0 4
rename mod4 "shoulder level"
insert macro free
rename "free macro1" width
setting width macro 3
modulate width value cymbal frequency 0 0.05 --side right
insert macro free
rename "free macro1" "room amount"
setting "room amount" macro 4
modulate "room amount" value room mix 0 0.3
rename mod5 "room depth"
modulate "room amount" value room decay 0 1.5
modulate "room amount" value "voice sum" dB 0 -2
save "patches/drum/Ride Cymbal CL.calmsynth"
```

## 5. The family

Each starts from Ride Cymbal and changes the plate or where it is struck.

### 5.1. Crash Cymbal

A crash is thinner and struck on its edge with the stick's shoulder, for a burst of noise that blooms and falls away in a few seconds. Struck near the plate's corner, at 0.9, the blow reaches every mode; the stick is broader, half of it noise; the plate is lower and its decays shorter. The shoulder macro reaches only 1500 Hz down from the crash's softer stick, and takes the voice sum down 3.5 dB at its top, to keep the broader blow's peaks clear of clipping.

```calmsynth
load "patches/drum/Ride Cymbal CL.calmsynth"
set stick hardness 3500
set stick noise 0.5
set cymbal "strike point" 0.9
set cymbal frequency 30
set cymbal decay 3
set cymbal "top decay" 2.5
setting cymbal "level formula" "min(1, (n / 60) ^ 1.5)"
set "shoulder depth" maximum -1500
set "shoulder level" maximum -3.5
set "voice sum" dB 10.7
save "patches/drum/Crash Cymbal CL.calmsynth"
```

### 5.2. Ride Bell

The bell is the raised cup in a ride's middle. It is thick and small, so its modes are fewer and further apart and ring clearly: the plate is 64 modes from 300 Hz, struck near its middle with the full tip, its decays long and even. The bell's few clear tones fill a room far more than the shimmer does, so the room macro reaches a third as far.

```calmsynth
load "patches/drum/Ride Cymbal CL.calmsynth"
setting cymbal modes 64
set cymbal frequency 300
setting cymbal "level formula" "1 / sqrt(n)"
set cymbal "strike point" 0.45
set cymbal decay 4
set cymbal "top decay" 3
set stick noise 0.05
set "room depth" maximum 0.1
set "voice sum" dB 17
save "patches/drum/Ride Bell CL.calmsynth"
```

### 5.3. Splash Cymbal

A splash is small and thin: a quick bright burst gone in a second. The plate is higher, its decays short, and struck on its edge. A splash is all front and its crest is high, so it is held a few dB under the others by its peak; its wash macro, tripling its length, takes the voice sum further down to match.

```calmsynth
load "patches/drum/Ride Cymbal CL.calmsynth"
set cymbal frequency 90
set cymbal decay 1.2
set cymbal "top decay" 1
set cymbal "strike point" 0.85
set stick noise 0.3
set "wash level" maximum -8
set "shoulder level" maximum 0
set "voice sum" dB 16.3
save "patches/drum/Splash Cymbal CL.calmsynth"
```

### 5.4. China Cymbal

A china cymbal has an upturned edge that makes its modes trade energy among themselves as it swings, a trashy roar. A soft clipper driven hard after the plate mixes every mode with every other, as that edge does, and a crash's edge stroke feeds it.

```calmsynth
load "patches/drum/Ride Cymbal CL.calmsynth"
set cymbal "strike point" 0.9
set cymbal decay 3
set cymbal "top decay" 2.5
set stick noise 0.4
insert "soft clipper" before "voice sum" audio
rename distortion1 trash
set trash drive 18
set "voice sum" dB -5
save "patches/drum/China Cymbal CL.calmsynth"
```
