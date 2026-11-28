# Animation 1 — Production Plan

## Purpose

Create an animated explainer about the program in `/home/marcos/Documents/projects/master/ia/report12`: a PIC-based Mamdani fuzzy controller that reads four potentiometers and drives two motor outputs, an LED, a servo, and an LCD.

The film should explain both **what the program does** and **how its pieces were put together**, without claiming to know the author's actual coding chronology. The available Git history adds the report files in one commit, so the film will follow the source's logical flow unless a more detailed development history is supplied.

## Audience and takeaway

- **Audience:** technically curious viewers who may not already know fuzzy logic or embedded firmware.
- **One thing to remember:** a table of human-readable fuzzy rules is translated into a fixed-point controller that turns sensor readings into concrete hardware actions.
- **Viewer question:** how do four analog controls become coordinated outputs on a PIC?

## Runtime and delivery assumptions

- Target length: **3–4 minutes**; expanded picture cut is **3:01.6** (181.565166667 seconds), including two added generator explanations; hard maximum: **5 minutes**. All active narration is mounted.
- Default output: **1920×1080, 30 fps** in HyperFrames.
- Fourteen voiceover clips are active, including the two synthesized generator explanations. Music and action-tied sound remain a separate pending handoff; see `AUDIO_PLAN.md`.
- Use original diagrams and graphic representations for the algorithm and hardware. For MATLAB/Octave and VS Code workflow shots, use only pre-made screenshots whose paths you provide in the script. Do not capture, fabricate, or redraw those applications' interfaces. If no screenshot is provided for a planned beat, leave it pending or replace it with an accurate diagram or source-code excerpt.

## Source-of-truth material

Use these files as the factual basis for claims and visuals:

- `/home/marcos/Documents/projects/master/ia/report12/README.md` — pin mapping, wiring notes, inputs/outputs, and controller overview.
- `/home/marcos/Documents/projects/master/ia/report12/system.rules` — four input variables, four output variables, membership labels, ranges, and the 48-rule table.
- `/home/marcos/Documents/projects/master/ia/report12/generate_fis.py` and `/home/marcos/Documents/projects/master/ia/report12/system.fis` — generation from rules and existing FIS template; authentic membership-function plots are staged in `/home/marcos/Documents/projects/master/ia/animation1/assets/mfs/`.
- `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/simulink-model.jpg` — user-supplied MATLAB/Simulink screenshot for the new simulation interlude; preserve as genuine application imagery.
- `/home/marcos/Documents/projects/master/ia/animation1/assets/models/report.slx` — staged Simulink model; its controller block references `report12/system.fis`. Its UT slider lower bound is 18; FIS UT range starts at 16.
- `/home/marcos/Documents/projects/master/ia/report12/generate_fuzzy_tables.py`, `/home/marcos/Documents/projects/master/ia/report12/fuzzytables.h`, and `/home/marcos/Documents/projects/master/ia/report12/fuzzystructs.h` — generated fixed-point tables and their private C types, sourced from the FIS and included by the evaluator for firmware compilation.
- `/home/marcos/Documents/projects/master/ia/report12/fuzzy.c` and `/home/marcos/Documents/projects/master/ia/report12/fuzzy.h` — fixed-point membership evaluation, rule firing, aggregation, centroid defuzzification, and safe zero outputs if no rule fires.
- `/home/marcos/Documents/projects/master/ia/report12/main.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.c`, and `/home/marcos/Documents/projects/master/ia/report12/lcd.h` — ADC sampling, scaling, timer/PWM control, servo/LED/motor outputs, and LCD pages.
- `/home/marcos/Documents/projects/master/ia/report12/plot_membership_functions.m` — plot generation from the FIS.
- `/home/marcos/Documents/projects/master/ia/animation1/SPEC.md` and `/home/marcos/Documents/projects/master/ia/animation1/STORYBOARD.md` — numerical visual spec and frame-ranged shot plan.
- `/home/marcos/Documents/projects/master/ia/animation1/AUDIO_PLAN.md` — soundtrack status and pending handoff.

## User-provided screenshots and staged assets

- The user supplied an authentic MATLAB/Simulink screenshot at `/home/marcos/Documents/projects/master/ia/animation1/media/screenshot1.jpg`; the refreshed Current Folder shows `report12/report.slx`, `report12/system.fis`, and `report12/system.rules`. The latest source image is staged as `assets/screenshots/simulink-model.jpg` for the simulation interlude. No VS Code or Octave screenshot is supplied.
- Application screenshots are authentic workflow evidence—not required assets and not a reason to delay the rest of the story.
- When you want a screenshot in the screenplay, provide its exact source path in that script beat. The script should record the source path, which application/workflow step it shows, the detail the viewer should notice, and the intended timing and treatment (for example, crop, pointer highlight, or slow zoom).
- Do not take new screenshots, search for substitutes, or invent application UI. If a source path has not been supplied, mark the visual as `SCREENSHOT NEEDED` or use source-derived graphics/code instead.
- During video production, preserve each original and copy the supplied image into `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/` under a stable filename. Reference the staged asset using a project-relative path in the HyperFrames composition; never rely on an absolute machine path at render time.
- Keep the screenshot's contents faithful. Cropping, framing, and motion may guide attention, but must not alter code or results in a way that changes their meaning. Avoid exposing credentials or personal data; flag any sensitive details for your review rather than silently editing them.
- Existing plots under `/home/marcos/Documents/projects/master/ia/report12/mfs/` are real project-generated plot assets, not MATLAB/Octave or VS Code screenshots. Byte-identical project copies are staged in `/home/marcos/Documents/projects/master/ia/animation1/assets/mfs/`; use those relative asset paths and do not describe them as application screenshots.

## Story approach

Use a **single worked example** as the narrative spine: one clearly identified, source-checked set of input readings follows the program from potentiometers through fuzzy inference to outputs. The visuals should make each step grow from the previous one rather than presenting the whole system as a static block diagram.

Proposed logical flow (for planning only; not yet the movie script):

1. **Hook — the control problem:** show four changing measurements and pose the question of how a small controller decides what to do.
2. **Inputs — physical to numeric:** identify `UT`, `Tdiff`, `TD`, and `EV`; show their ADC readings being mapped into the ranges defined by the rules.
3. **Fuzzy sets — values become degrees:** introduce membership curves progressively, using the existing membership plots and the labels in the FIS.
4. **Rule design — readable decisions:** show selected rules from the 48-row table activating from the worked example; avoid putting the entire rule table on screen at once.
5. **Simulation — inspect the controller model:** after `system.fis` is produced, show the supplied running Simulink model screenshot as an authentic simulation interlude. The staged `.slx` references `report12/system.fis` relative to repo root; an independent Octave check matches its slider values to the screenshot Display. The screenshot folder pane still shows `report.*` names, so avoid claiming the screenshot is the same saved revision. Keep these Simulink values distinct from the later verified C-vector example and note the model UT slider range (18–30) versus FIS range (16–30).
6. **Generation — FIS to private C tables:** after the Simulink interlude, show the actual `system.fis` going directly through `generate_fuzzy_tables.py` into private `fuzzytables.h`; show the header included by `fuzzy.c` and compiled into firmware, not copied to the PIC.
7. **Inference — combine and resolve:** visualize Mamdani min/max processing and centroid defuzzification as implemented in `fuzzy.c`; distinguish the conceptual diagram from exact measured output values.
8. **Firmware — from result to action:** follow `fuzzy_evaluate` in the PIC loop as outputs become motor speeds, an LED state, and one of two servo positions; show the LCD alternating between input and output pages.
9. **Payoff — follow one complete data loop:** animate potentiometer wiper voltages through AN0–AN3, ADC counts, scaled FIS-domain values, `fuzzy_evaluate`, and the returned motor/LED/servo commands. If time allows, visualize the actual RB1/RB2 motor PWM, RB0 LED logic, RB3 servo pulse, and finish with the LCD input/output pages. End on the takeaway that human-readable rules have become embedded control behavior.

## Accuracy rules

- Every numeric example and output shown must be reproducible from the project source. Verify any selected input vector against the evaluator before scripting it as a factual example.
- Keep project facts separate from creative illustration. Label illustrative ranges, simulated hardware, or simplified visuals explicitly.
- Describe four potentiometer inputs and outputs `CS`, `Fs`, `Mo`, and `Fn` as documented. Use the README's mappings: `CS` and `Fs` control motor speed; `Mo` controls the LED; `Fn` selects servo position.
- Explain that ADC values are linearly scaled to the configured FIS ranges, and that inference uses fixed-point arithmetic and centroid defuzzification.
- If no rule fires, the evaluator returns zero outputs; do not imply an error recovery or physical safety property beyond what the source documents.
- Do not claim measured control performance, response quality, hardware test results, or development chronology without evidence.
- Keep electrical safety details concise and faithful to the README; never depict PIC pins directly powering motors or the servo.

## Animation readiness

- The screenplay and current expanded cut are in `/home/marcos/Documents/projects/master/ia/animation1/SCRIPT.md`; implementation is in `index.html` and `compositions/01-source.html` through `11-close.html`.
- Numerical art direction and frame ranges remain in `/home/marcos/Documents/projects/master/ia/animation1/SPEC.md` and `/home/marcos/Documents/projects/master/ia/animation1/STORYBOARD.md`.
- Generator explanation follows the source scripts: `generate_fis.py` parses/checks the declarations and labeled table, preserves matched membership shapes from the FIS template, and emits indexed FIS rules; `generate_fuzzy_tables.py` validates the supported FIS subset and emits scaled/normalized C membership and rule tables. Rule membership IDs stay 1-based; Rule 41 is at zero-based C array slot `fuzzy_rules[40]`.
- Authentic source images and plots are staged under project-relative `assets/` paths. Source screenshots remain byte-preserved; the table is framed by CSS only.
- The HyperFrames root timeline contains ten mounted compositions at 1920×1080, 30 fps, 181.565166667 seconds (3:01.6). All fourteen active narration clips are mounted with measured durations. The complete take 15 is 160 ms longer than its reserved 5.92 s estimate; 80 ms falls in its existing picture handoff and narration takes 07–12 are shifted 80 ms later. Picture timing is unchanged. Three disclaimer sentences and take 10's residual closing phrase remain excluded from trimmed copies; original takes remain untouched. Take 13 is not mounted. The retained closing scene remains entirely silent.
- The verified input vector remains distinct from the Simulink screenshot values. Rule 41 is shown in an original-source crop with a separate source-matched explanation.
- The integrated centroid/PIC scene uses the evaluator-checked ADC vector `{585,512,887,819}` and outputs `{CS=50,Fs=80,Mo=16,Fn=84}`. P1–P4 potentiometers reproduce the supplied `media/Potentiometer_symbol.svg` appearance with direct final-size zigzag, dark wiper stem, and open chevron coordinates (no scaling transforms); each chevron tip sits 16 SVG units left of its wiper center and the stem angles to meet it. Only the analog signal traces animate orange from their dark wire underlays. Their outer terminals connect to separate VDD and GND buses. RB1/RB2 connect through 1 kΩ series resistors to the gate leads of the exact MOSFET SVG artwork supplied in `media/Mosfet_n-ch_circuit.svg2.svg`; RB0/RB3 orange overlays follow the moved LED and servo signal wires. The shared `.pot-resistor` outline style keeps the gate and LED resistors correct. The motor +5V rail has an adjacent but isolated vertical riser beside PIC VDD; PIC pins do not power motor loads. Latest check `.hyperframes/artifacts/checks/777ce477-6006-49d3-b4f7-043bf61454b3.json`; snapshots and results are recorded in `REVIEW.md`.
- Soundtrack acquisition is still pending; no authenticated catalog or local MusicGen engine is available. See `AUDIO_PLAN.md`. Do not fabricate a music file or imply the preview has sound.
- Next handoff: review the two new local TTS takes and updated guide in the HyperFrames desktop-app preview at `http://127.0.0.1:3002/#project/animation1`; provide/confirm a soundtrack; then run the final audio check and delivery render after approval.