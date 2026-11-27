# Animation 1 — Screenplay

**Working title:** From Rule Images to a Running Controller  
**Form:** Animated explainer screenplay; not animation code  
**Target runtime:** 3:40 (220 seconds)
**Frame:** 1920×1080, 30 fps, 16:9  
**Voice:** No voice-over. Music, restrained sound effects, and on-screen copy tell the story.  
**Story spine:** The three source images become `system.rules` and `system.fis`; a linked Simulink model provides a simulation interlude, then the FIS becomes private fixed-point tables compiled into firmware. One checked input example then travels through the evaluator to the PIC outputs.

## Production rules for this screenplay

- The opening begins with the title “From rule images to a running controller” alone for 1.1 seconds. The subtitle “Scanned rules → PIC control.” appears at 1.1 seconds and remains with it until 3.4 seconds; source-table images follow at 3.6 seconds. Keep those source images unchanged and at their correct aspect ratios.
- The stated OCR step is based on the user's account: the three images were supplied to an LLM chat for OCR, and the extracted content was formatted as `report12/system.rules`. There is no supplied screenshot of that chat. Show this as a typographic image-to-text-to-file transformation; **do not invent an LLM chat window or imply a specific model/interface**.
- One genuine MATLAB/Simulink screenshot has been supplied at `assets/screenshots/simulink-model.jpg`; use it as the actual application image, preserve its content/aspect ratio, and do not redraw its interface. No VS Code or MATLAB/Octave screenshots beyond this one are supplied. Other file views must remain source-derived typography, not counterfeit application screenshots.
- Any decorative code excerpt is taken verbatim from the cited project file. Graphics may explain code, but cannot suggest that a mock interface is a real screenshot.
- One worked example is labeled **illustrative / evaluator-verified**, not as a hardware capture. Its readings and outputs were checked by compiling `report12/fuzzy.c` with a small external test harness; no project source was modified for that check.
- The sequence follows the source's logical pipeline. It does not assert this was the author's chronological development order.

## Screenplay

### 1. INTRODUCTION + THE SOURCE — THREE RULE IMAGES  
**00:00–00:06.9**

**PICTURE / ACTION**  
Open on **“From rule images to a running controller”** alone for exactly 1.1 seconds; do not show the rule image or any other copy during this hold. At 1.1 seconds, reveal **“Scanned rules → PIC control.”** Keep the title present as the subtitle lands, and hold both until 3.4 seconds. Clear the card, then begin the source-table sequence at 3.6 seconds with `rules1.png` → `rules2.png` → `rules3.png`. Give each authentic image a clear glimpse with a slight framing move. Fade out the final image and its folio together over the last 0.18 seconds; cut directly into the OCR/source-file scene once it has fully faded. Do not add a separate count-only end card or alter the table contents.

**ON-SCREEN COPY**  
**00:00–00:01.1 — “From rule images to a running controller” only.**  
**00:01.1–00:03.4 — title + “Scanned rules → PIC control.”**  
**“SOURCE IMAGE · 01”** → **“SOURCE IMAGE · 02”** → **“SOURCE IMAGE · 03”**; the final image fades out before the OCR/source-file scene.

**SOUND**  
A measured, curious music bed begins. Three restrained image-arrival ticks; no fake mouse clicks.

**IMAGE SOURCES**  
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules1.png` — heading and rule 1.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules2.png` — rules 2–24 and the beginning of rule 25.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules3.png` — rule 25 onward through rule 48.

### 2. OCR BECOMES A SOURCE FILE  
**00:06.9–00:11.9**

**PICTURE / ACTION**  
The three image fragments converge on a simple, labeled **LLM-assisted OCR** step. A few extracted words/columns resolve into a compact text-table motif, then snap into the filename `system.rules`. This is a quick editorial transformation—not a recreation of a chat window or a claim about a particular LLM interface.

**ON-SCREEN COPY**  
**“LLM-assisted OCR”** → **“`system.rules`”**

**SOUND**  
One soft text-set sound; the music pulse carries directly into the next development step.

### 3. GIVE THE RULES A VOCABULARY  
**00:11.9–00:32.9**

**PICTURE / ACTION**  
From the actual declarations at the top of `system.rules`, bring four input names in from the left and four output names from the right. Keep the layout relational, not as a row of cards. Add each variable's membership labels and range as it is named; the full 48-row table stays out of view.

**ON-SCREEN COPY**  
Inputs: `UT` · `Tdiff` · `TD` · `EV`  
Outputs: `CS` · `Fs` · `Mo` · `Fn`  
Ranges appear with their labels: `UT [16, 30]`, `Tdiff [-5, 5]`, `TD [5, 20]`, `EV [0, 10]`.

**SOUND**  
Four low, distinct ticks for the inputs; four answering ticks for the outputs. No synthesized chimes.

### 4. RULE TABLE TO FUZZY INFERENCE SYSTEM  
**00:32.9–01:06.9**

**PICTURE / ACTION**  
Show the generation path and its simulation interlude as a compact source-derived flow:

1. **00:32.9–00:45.9 (13 s):** `system.rules` plus the existing `system.fis` template pass through `generate_fis.py` and produce the updated `system.fis`. The rules file supplies names, labels, ranges, and rules; the template supplies system settings and membership-function shapes matched by label. The default template and output are the same `system.fis` path.
2. **00:45.9–00:53.9 (8 s):** Insert the supplied screenshot `assets/screenshots/simulink-model.jpg` as genuine MATLAB/Simulink evidence, preserving its 1920×1020 aspect ratio. Its refreshed Current Folder shows `report12/report.slx`, `report12/system.fis`, and `report12/system.rules`. Pan from its four Constant/Slider Gain inputs through the Mux and Fuzzy Logic Controller to the Display. The staged `.slx` controller block references `report12/system.fis`, matching the visible file tree. The screenshot's four slider values `{19.2719, 0.11521, 12.2581, 8.3871}` were evaluated with the current FIS in Octave and yield `{26.0980, 80, 0.8344, 0.8344}`, matching the rounded Display values. Label these as screenshot/Simulink-example values, distinct from the C evaluator vector later. The `.slx` UT slider lower bound is 18 while the FIS UT domain begins at 16; preserve that difference in the source note. This is a fuzzy-controller model simulation, not an electrical circuit/plant simulation.
3. **00:53.9–01:01.9 (8 s):** From the simulation image, transition to the actual `system.fis` entering `generate_fuzzy_tables.py`, which produces the private C header `fuzzytables.h`. This is a pipeline interlude: the generator reads `system.fis` directly; Simulink verifies/runs the controller model but is not an input to the header generator.
4. **01:01.9–01:06.9 (5 s):** Make a fast, source-faithful pan through the generated header: glimpse its fixed-point input ranges, membership tables, output tables, and rule array, including `FUZZY_RULE_COUNT 48u`. Keep the pan quick but legible; it is an overview, not a reading of all 48 rows. End by showing `fuzzy.c` including `fuzzytables.h`, then the C build resolving into the PIC firmware. The header is compiled into firmware; it is not separately copied or loaded onto the microcontroller.

**ON-SCREEN COPY**  
**“1 · Rules + FIS template → `system.fis`”**
**“2 · Simulink controller-model simulation”**
**“3 · `system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`”**
**“4 · Private tables included by `fuzzy.c` → compiled firmware”**

**FAST FILE PANS / READABLE DETAILS**
1. `report12/system.rules`: declaration lines and the aligned rule-table header, then a short sweep over numbered rows.  
2. `report12/system.fis`: `[System]`, `Type='mamdani'`, `NumInputs=4`, `NumOutputs=4`, `NumRules=48`, `DefuzzMethod='centroid'`; pass the input/output sections and finish with `[Rules]`.
3. Supplied `assets/screenshots/simulink-model.jpg`: genuine MATLAB/Simulink screenshot. Focus on the four source paths, Mux, Fuzzy Logic Controller, Running status, Display, and visible `report12` file tree. The staged `.slx` references `report12/system.fis`; do not redraw the UI. The Display values are the screenshot's Simulink example, not the later C-vector outputs.
4. Generated `report12/fuzzytables.h`: briefly pan across its count macros, fixed-point ranges/MFs, output MFs, and rule array. Use the real generated header contents. All non-screenshot file views are source-derived typography, not purported VS Code screenshots. Keep highlighted details readable at 1080p; move quickly over dense sections rather than shrinking the type.

**SOUND**  
A restrained mechanical rhythm joins the music as the stages proceed. Let the actual Simulink screenshot carry a short hold, with no fabricated UI sounds; soft, distinct ticks mark the FIS and C header stages. A final low impact marks the tables joining the firmware build.

**SOURCE / ACCURACY**  
`generate_fis.py` defaults `--rules` to `system.rules`, `--template` to the existing `system.fis`, and `--output` to that same path. It carries matching membership-function shapes forward from the template. The refreshed screenshot's MATLAB Current Folder visibly lists `report12/report.slx`, `report12/system.fis`, and `report12/system.rules`. The staged `.slx` controller block references `report12/system.fis`; from the repo root, that resolves to the current `system.fis`. The model's Slider Gain values `{19.2719, 0.11521, 12.2581, 8.3871}` evaluated through the current FIS in Octave to `{26.0980, 80, 0.8344, 0.8344}`, matching the screenshot's rounded Display values `{26.1, 80, 0.8344, 0.8344}`. Keep these Simulink values distinct from the later C-vector example. The model's UT slider lower bound is 18 while the FIS UT range is `[16,30]`; preserve that difference. The actual `generate_fuzzy_tables.py` reads `system.fis` directly and writes the generated, git-ignored `fuzzytables.h`; Simulink does not generate that header. `fuzzy.c` includes the header, so its tables become part of compiled firmware. The header is not a separate file transferred to the PIC.

### 5. SEE THE MEMBERSHIP CURVES  
**01:06.9–01:22.9**

**PICTURE / ACTION**  
Use genuine plot files already generated for report12. Begin with `assets/mfs/UT.png`, then transition to `assets/mfs/Tdiff.png`. Trace the existing curves and labels without redrawing them into a different result. A small source label identifies `plot_membership_functions.m` as the plotter.

**ON-SCREEN COPY**  
**“A value can belong to a set by degree”**  
**“The curve shape comes from the FIS”**

**SOUND**  
The music opens slightly; a soft line-draw sound follows each plotted curve.

### 6. PORT THE LOGIC TO FIXED-POINT C  
**01:22.9–01:46.9**

**PICTURE / ACTION**  
Move from one real membership curve into a verbatim excerpt from `fuzzy.c`. Show the integer membership scale and fixed-point parameters, then the rule loop. Animate one membership strength clipping the rule strength; combine the active consequents with max aggregation. Keep only the relevant source lines and the diagram needed to explain them.

**ON-SCREEN COPY**  
**“No floating-point membership math”**  
**“Inputs and curve parameters use fixed-point scaling”**  
**“Rule strength: minimum of its input memberships”**  
**“Consequents combine by maximum”**

**SOURCE / ACCURACY**  
`fuzzy.c` scales membership strengths to `0–1000`; the rule count is 48. Depict min/max operations as the code implements them.

### 7. ONE INPUT VECTOR ENTERS  
**01:46.9–02:11.9**

**PICTURE / ACTION**  
Introduce a labeled illustrative 10-bit ADC vector. It travels through the evaluator's linear input mapping; each converted value lands on its corresponding existing membership plot. Make clear that these are selected demonstration values, not live readings from connected hardware.

**ON-SCREEN COPY**  
**“Illustrative ADC input · evaluator-verified”**  
`UT 585 → 24`  ·  `Tdiff 512 → 0`  
`TD 887 → 18`  ·  `EV 819 → 8`

**SOUND**  
Four quiet ticks as the converted values land. The rhythm pauses once all four are in place.

### 8. RULE 41 FIRES  
**02:11.9–02:34.9**

**PICTURE / ACTION**  
Return to the actual `assets/screenshots/rules3.png`. Magnify the real row 41 without redrawing or altering it. Connect the worked example's labels to that row. Then transform the four antecedents into four consequents, preserving the table's actual spelling and case in the evidence insert.

**ON-SCREEN COPY**  
**“Rule 41”**  
`optimal · zero · humid · high`  
becomes  
`medium · fast · de · toward`

**SOUND**  
One low impact as the real row is framed; a short, distinct tick for each consequent.

**SOURCE / ACCURACY**  
In this selected vector, the input values land at the peaks/plateaus for `optimal`, `zero`, `humid`, and `high`, so rule 41 is the matching rule. The row shown is from `/home/marcos/Documents/projects/master/ia/report12/system.rules` and the supplied screenshot `assets/screenshots/rules3.png`.

### 9. CENTROID OUTPUTS → CONNECTED PIC CIRCUIT  
**02:34.9–03:34.9**

**PICTURE / ACTION**  
Unify the evaluator result and PIC hardware in one continuous schematic scene. Keep the verified ADC vector and all four returned values in a readable data strip above the circuit, so the viewer can match each number to its physical path. Show four standard potentiometer/resistor symbols across shared `VDD` and `GND` rails, each with a wiper arrow and wire into generic PIC analog inputs `RA0/AN0` through `RA3/AN3`. The controller routes `RB1` and `RB2` through separate 1 kΩ gate resistors to two `IRLZ44N` low-side MOSFET switches; each type-130 motor has its own motor-supply branch and flyback diode. `RB0` reaches LED1 through a current-limiting resistor; for this vector the LED is off. `RB3` supplies only the servo control signal; S1 uses a separate supply. Show PIC ground, both motor returns, potentiometer ground, and servo-supply ground joined at common ground. Reveal the four wiper signals in order, then trace the four output signals to their matching loads. Do not invent a PIC package pinout or imply a PIC output pin directly powers any actuator.

**ON-SCREEN COPY**  
`AN0 585 → UT 24.0` · `AN1 512 → Tdiff 0.0` · `AN2 887 → TD 18.0` · `AN3 819 → EV 8.0`  
`CS 50 → M1 50% (10/20 PWM steps)` · `Fs 80 → M2 80% (16/20 steps)`  
`Mo 16 < 50 → LED off` · `Fn 84 ≥ 50 → servo 90° (2 ms pulse)`  
`RB1 / RB2 → 1 kΩ → IRLZ44N gates` · `RB0 → current-limit resistor → LED1` · `RB3 → servo signal`  
`PIC · potentiometers · motor supplies · servo supply → common ground`

**SOUND**  
Subtle ticks follow the four input and four output signal traces; no fake electrical arcs, GUI clicks, or celebratory alert.

**SOURCE / ACCURACY**  
The evaluator-verified vector `{585, 512, 887, 819}` maps to domains `{UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0}` and outputs `{CS=50, Fs=80, Mo=16, Fn=84}`. `report12/README.md` documents the pot-to-AN mappings, `RB0` LED with current limiting, `RB1/RB2` motor PWM, `RB3` servo signal, IRLZ44N low-side switches, 1 kΩ gate resistors, motor flyback diodes, separate motor/servo supplies, and common grounds. The C firmware implements `Mo >= 50` as LED on and `Fn >= 50` as a 90° command; therefore this vector leaves the LED off and commands a 2 ms / 90° servo pulse. This is an illustrative evaluator result, not measured hardware motion. The exact PIC package pinout and LED resistor value are not specified here and are not invented.

## Asset and screenshot handoff

The three user-provided rule-table screenshots appear after the title and are also used for row-41 proof. The separate supplied Simulink screenshot is used in scene 4. Preserve all originals under `/home/marcos/Documents/projects/master/ia/animation1/assets/screenshots/`:

| Screenplay use | Supplied source path | Notes |
| --- | --- | --- |
| First source image after the title | `assets/screenshots/rules1.png` | Byte-identical staged copy; starts at 3.6 s, following the title-only hold and subtitle. |
| Rules 2–24 and partial row 25 | `assets/screenshots/rules2.png` | Byte-identical staged copy; keep table text legible. |
| Rule 25 through rule 48 | `assets/screenshots/rules3.png` | Byte-identical staged copy; revisit this image for row 41. |
| Simulink controller model | `assets/screenshots/simulink-model.jpg` | Byte-identical 1920×1020 screenshot; preserve the application image and labels. |
| Simulink source model | `/home/marcos/Documents/projects/master/ia/animation1/assets/models/report.slx` | Byte-identical staged copy of `report12/report.slx`; its Fuzzy Logic Controller references `report12/system.fis`. |

Source copies are staged at `assets/screenshots/rules1.png`, `assets/screenshots/rules2.png`, `assets/screenshots/rules3.png`, and `assets/screenshots/simulink-model.jpg`; originals remain under `media/`. Authentic plots are staged under `assets/mfs/`. The Simulink screenshot is the only MATLAB/Simulink UI image supplied; no LLM-chat, VS Code, or Octave UI screenshots are supplied. Do not invent any such interface.

## Source and verification notes (not on screen)

- Rule table and declarations: `/home/marcos/Documents/projects/master/ia/report12/system.rules`.
- OCR-to-source step: supplied by the user; the three images are present at the paths listed above. Their visible row numbering and the formatted source cover rules 1–48.
- FIS generation: `/home/marcos/Documents/projects/master/ia/report12/generate_fis.py`; generated/template FIS: `/home/marcos/Documents/projects/master/ia/report12/system.fis`.
- C-table generation: `/home/marcos/Documents/projects/master/ia/report12/generate_fuzzy_tables.py` reads `system.fis` and emits private `/home/marcos/Documents/projects/master/ia/report12/fuzzytables.h`; `fuzzy.c` includes it, and the C build compiles the tables into firmware. The header is generated/ignored, not a separate microcontroller upload.
- Membership plotter and authentic plots: `/home/marcos/Documents/projects/master/ia/report12/plot_membership_functions.m` and `/home/marcos/Documents/projects/master/ia/report12/mfs/`; project copies are in `assets/mfs/`.
- Fixed-point evaluator: `/home/marcos/Documents/projects/master/ia/report12/fuzzy.c` and `/home/marcos/Documents/projects/master/ia/report12/fuzzy.h`.
- PIC loop, peripherals, and LCD: `/home/marcos/Documents/projects/master/ia/report12/main.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.c`, `/home/marcos/Documents/projects/master/ia/report12/lcd.h`, and `/home/marcos/Documents/projects/master/ia/report12/README.md`.
- Worked vector was compiled and run against the current `fuzzy.c`: ADC `{585, 512, 887, 819}` maps to `{UT=24.0, Tdiff=0.0, TD=18.0, EV=8.0}` and returns `{CS=50, Fs=80, Mo=16, Fn=84}`. The test harness was temporary and is not part of the project.
- The screenplay is implemented in `/home/marcos/Documents/projects/master/ia/animation1/index.html` and `compositions/01-source.html` through `11-close.html`. The supplied rule-table and Simulink images remain byte-preserved under `assets/screenshots/`. The 220-second runtime is unchanged; no delivery render has been made; soundtrack integration remains pending in `AUDIO_PLAN.md`.