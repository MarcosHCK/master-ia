# From Rule Images to a Running Controller — Animation Spec

## Goal

Show one verified set of potentiometer ADC readings travel through the report12 PIC's fixed-point fuzzy controller and become firmware commands, while tracing how the human-readable rules reach the compiled C tables.

## Output and time

- HyperFrames, **1920 × 1080**, **30 fps**, **16:9**.
- Runtime: **169.565166667 seconds × 30 fps ≈ 5,087 frames**, frame interval `[0, 5087)`; hard limit **300 seconds / 5 minutes**.
- Twelve approved narration clips are active. Take 10 ends after “E-V eight,” and take 13 is omitted; the separate closing scene remains silent.
- Music and action-tied sound are intended, but no music source is available yet. See `AUDIO_PLAN.md`; do not silently substitute generated or unrelated audio.

## Look

- **Ground:** flat warm-neutral `#F2F3EF`; no texture, grain, vignette, or gradient.
- **Main ink:** `#182B33` for text, rules, and outlines.
- **Signal accent:** `#D9693C`, full opacity only on the currently followed reading, active rule, or output. Supporting inactive paths use `#8B999B`.
- **FIS curve identities:** use the supplied plot images unchanged when presenting the actual curves. Any explanatory redraw must match `system.fis` and must not be presented as a screenshot.
- **Display face:** Inter 700, 72–96 px. **Body face:** Inter 400, 34–42 px. **Technical labels and values:** JetBrains Mono 400/700, 30–36 px. All readable text is at least 28 px at 1080p. Use the locally staged font files in `assets/fonts/` through explicit `@font-face` rules.
- Keep titles and essential text within the 80% title-safe area; keep primary visuals in the 90% action-safe area.
- Flat technical-diagram material: crisp dark linework, square corners, no cards, no fake editor chrome, no dark void, glow, particles, or decorative HUD.

## Objects that must read without explanation

- The three supplied, genuine rule-table image fragments; preserve their content and aspect ratios.
- The supplied, genuine 1920×1020 MATLAB/Simulink screenshot at `assets/screenshots/simulink-model.jpg`; preserve the UI image and its original aspect ratio.
- The matching source model at `assets/models/report.slx`; its Fuzzy Logic Controller block references `report12/system.fis` relative to repo root. The refreshed screenshot shows `report12/system.fis` and `system.rules` in its file pane. The model's UT slider limits are 18–30 while the FIS UT range is 16–30; keep this model setting distinct and visible in source notes.
- A typographic source-file treatment for `system.rules`, `system.fis`, and generated `fuzzytables.h`; these are designed inserts, not fabricated application screenshots.
- One integrated evaluator-to-PIC schematic: four potentiometers with **VDD/GND on the outer terminals**, conventional resistor zigzags, and wipers connected to `RA0/AN0`–`RA3/AN3`; generic PIC block routes `RB1/RB2` through documented 1 kΩ resistors to low-side `IRLZ44N` motor drivers with flyback diodes, `RB0` through an LED current-limiting resistor, and `RB3` as servo signal to an externally supplied servo. Common grounds are explicit. Use only the checked example/vector.
- Opening title hold: “From rule images to a running controller” alone for **1.1 seconds**; subtitle “Scanned rules → PIC control.” begins at 1.1 s. The first source image arrives during the remaining part of the first voice clip; see `index.html` for current boundaries.
- Integrated centroid/circuit scene: retain the worked ADC/domain/output vector above the matching connected circuit. The output branches explicitly distinguish motor supplies, LED current limiting, and servo supply/signal/ground. Do not invent a chip part number, PIC package pinout, LED resistor value, or electrical motion measurement.
- Separate final 5.1-second closing scene with takeaway copy, no logo or CTA; it follows the re-timed centroid scene at 164.465166667 seconds and remains under five minutes.
- Loop input schematic: four separate potentiometers span shared VDD/GND rails; each wiper connects to RA0/AN0 through RA3/AN3. This depicts input wiring only, not a simulated electrical plant.
- Dedicated final takeaway scene: “Read the rules. Let the controller act.” with READ → INFER → DRIVE; no logo or CTA.
- The source images transition directly into the 5.832917-second conceptual OCR/source-file scene at 5.698667 seconds. Its declarations and Rule 41 example match `system.rules`, while the labeled extraction illustration is not presented as a captured interface or literal OCR intermediate. Do not insert a separate “48 rules” title card after the source image.
- Four 10-bit ADC counts, corresponding named FIS domain values, membership curves, one active rule, and the four returned outputs.
- PIC signal pins, RB0 LED, RB1/RB2 MOSFET-controlled motor paths, RB3 servo signal, and LCD input/output pages. Never draw motors or a servo powered directly by PIC I/O.

## Motion

- Every animation is seek-deterministic and driven by paused GSAP timelines registered with HyperFrames. No timers, network reads, or unseeded randomness.
- Source-image pans use 0.4–0.7 s `power2.inOut` wrapper moves; images remain unaltered and within their source aspect ratio.
- Text lands in 0.18–0.30 s with `power4.out` or a direct mask/reveal. Landed text holds still. Departures use a single 0.18–0.28 s `power3.in` move.
- Data moves from source to destination along one visible path; reveal one signal at a time. Keep non-hero elements still. No repeated fade/slide-up entrance pattern.
- Hold the opening title alone for 1.1 seconds, then reveal its subtitle. Later, the integrated 60-second centroid/circuit scene first establishes the verified vector and then traces its inputs and actuator signals on a single schematic.
- The main title is the sole visible copy from 0–1.1 s. The subtitle reveals at 1.1 s; the first source-table image begins at 2.973218 s. The three source images advance during the rest of the first narration clip and hand directly to the conceptual OCR diagram at 5.698667 s; no count-only card intervenes. Generation diagrams separately show rules + FIS template → `generate_fis.py` → updated `system.fis`, and `system.fis` → `generate_fuzzy_tables.py` → included fixed-point tables.
- Table and code pans highlight/crop for focus only; never alter source values. The generated-header sweep is brief but readable, ending on `FUZZY_RULE_COUNT 48u` and `fuzzy_rules`.
- The Simulink beat uses the supplied screenshot as an unaltered image with a 0.5–0.8 s pan across the visible Constant/Slider Gain inputs, Mux, Fuzzy Logic Controller, Display, and Running status. Do not animate UI controls, change displayed numbers, or invent connection labels.
- Final hardware sequence shows raw ADC counts first, then domain values, then evaluator outputs, then GPIO/PWM/servo commands. Do not conflate voltage, ADC count, domain value, percentage, or angle.

## Verified data module

Use one shared data module for all numeric labels and diagrams:

```text
ADC:      AN0=585, AN1=512, AN2=887, AN3=819
Domains:  UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0
Outputs:  CS=50, Fs=80, Mo=16, Fn=84
Actions:  M1=50% (10/20 PWM steps), M2=80% (16/20 steps),
          LED off (Mo < 50), servo 90° (Fn >= 50; 2 ms pulse)
```

This vector was compiled and evaluated against `report12/fuzzy.c`. It is an illustrative/evaluator-verified example, not a hardware capture. The FIS domains are scaled from 10-bit ADC counts over 0–1023. Firmware uses 20-step motor PWM at approximately 1 kHz; servo PWM is approximately 50 Hz and maps 1–2 ms to 0–90°.

## Sound

- The approved voiceover is integrated in 12 takes. Three disclaimer sentences and take 10's leftover closing phrase are excluded from trimmed copies; take 13 is not mounted. The separate close remains silent after take 12.
- Intended bed: instrumental, measured technical pulse; a restrained lift at the verified output and a clean finish. Exact track, BPM, and beat grid remain unset until a real source is selected; do not guess a BPM.
- Sparse, quiet ticks only for visible count/value arrivals and a single low impact at the rule/output payoff. No fake mouse clicks, synthesized chimes, or sound on uncaused movement.
- Current environment has no supplied track, no HeyGen CLI/auth, and no ready local music engine. Keep soundtrack acquisition as a handoff, not an implicit silent decision; details in `AUDIO_PLAN.md`.

## Shot map

- See `index.html` and `VOICEOVER.md` for current scene/voice boundaries and 80 ms narration gaps. `STORYBOARD.md` is updated to the current cut.

## Banned

- No fabricated GUI or application screenshots, invented chronology, hardware-test claim, or imaginary live readings.
- No rewritten source table, redrawn evidence presented as source, or changed membership/output values.
- No direct PIC-to-motor/servo power depiction; no unsupported output interpretation.
- No default dark gradient, glow, floating particles, glass cards, three-card layout, decorative telemetry, corner labels, or generic tech HUD.
- No logo or promotional CTA.

## QA frames

- Frames **1917–2156**: refreshed Simulink screenshot is shown at its true aspect ratio; its rounded Display values `{26.1, 80, 0.8344, 0.8344}` are distinct from the later C worked example. The screenshot file pane, model XML, and independent Octave evaluation agree on the FIS setup. Keep the UT model slider range 18–30 distinct from the FIS range 16–30.
- Frames **3027–3506**: curves visibly match authentic `UT.png` and `Tdiff.png` assets.
- Frames **3454–3888**: row 41 shows antecedents `optimal / zero / humid / high` and consequents `medium / fast / de / toward`.
- Frames **4277–4333**: the four analog input traces reveal in order on the integrated circuit.
- Frames **4403–4563**: `CS=50`, `Fs=80`, `Mo=16`, `Fn=84` traces resolve to their matching drivers/actuators; only the two threshold outputs become LED/servo states.
- Frames **4151–5086**: one integrated centroid/circuit scene links the verified ADC/domain vector and outputs to P1–P4, PIC inputs, two motor/MOSFET branches, current-limited LED, and separately supplied servo. Motor percentages remain distinct from threshold outputs; PIC pins do not directly power loads.
- Frames **4934–5086**: separate close lands “Read the rules. Let the controller act.” with READ → INFER → DRIVE.
- Frames **1257–3026**: generation scene consists of source/FIS intake local 0–22 s, supplied Simulink screenshot local 22–30 s, direct FIS-to-C-table generation local 30–48 s, and readable header/include overview local 48–59 s; the sequence is consecutive and distinguishes model simulation from code generation.
- Before render: HyperFrames check, snapshots through the beginning/middle/end of each scene, all cuts and the final data path, plus audio coverage/peak check once sound exists. No render until the preview is ready for user review.