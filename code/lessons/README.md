# Lessons

Sixteen code modules that teach filters and combs, in order. Each is a few lines of code under comments that say what it does, why, and what to listen for. Load one into a DSP code module with Load code, read it, play it, then change it.

Lessons 1 to 13, 15 and 16 work on sound coming in. Put the code module after a white noise oscillator to hear what a filter does to every frequency at once, or after a saw to hear it on a note. Lesson 14 makes its own sound.

1. Two sample average: the simplest low pass, and what FIR means.
2. Two sample difference: the simplest high pass.
3. Moving average: a stronger low pass, with notches.
4. One pole low pass: the first filter with feedback, and what IIR means.
5. One pole high pass: a high pass made from a low pass.
6. DC blocker: a zero and a pole together.
7. Feedforward comb: the sound plus a delayed copy.
8. Feedback comb: the sound plus a delayed copy of the output, which rings at a pitch.
9. Damped comb: a low pass in the loop, so the treble dies first.
10. Allpass: a comb that leaves the tone alone and smears time.
11. Two pole resonator: two poles that ring at a frequency.
12. Complex resonator: the same filter as one complex number, which is what a pole is.
13. Biquad low pass: two zeros and two poles, from the Audio EQ Cookbook.
14. Plucked string: Karplus and Strong's, a damped comb tuned to the note. Set the module's voicing to per voice.
15. Flanger: a comb whose delay moves.
16. Schroeder reverb: four damped combs and two allpasses.

Every number in the comments was measured: each lesson was played on thirty seconds of white noise at 48 kHz, and its gain compared with its formula at several frequencies. They agree to within 0.05 dB.

A delay line's history is counted in samples, so the longest delays here, 4800 samples, are 100 ms at 48 kHz and half that at 96 kHz.
