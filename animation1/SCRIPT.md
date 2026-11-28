# Animation 1 — Screenplay

**Working title:** From Rule Images to a Running Controller  
**Form:** Animated explainer screenplay; not animation code  
**Target runtime:** 3:01.6 (181.565166667 seconds; within the five-minute maximum)
**Frame:** 1920×1080, 30 fps, 16:9  
**Voice:** Twelve existing user-approved narration clips remain unchanged; two additional generator-explanation lines have been synthesized in the same narrator/pace and are mounted. Requested disclaimer phrases and redundant closing take remain excluded from the mix. The closing scene remains silent. Music remains on hold; restrained sound effects and on-screen copy remain part of the sound design.
**Story spine:** The three source images become `system.rules` and `system.fis`; a linked Simulink model provides a simulation interlude, then the FIS becomes private fixed-point tables compiled into firmware. One checked input example then travels through the evaluator to the PIC outputs.

## Production rules for this screenplay

- The opening begins with the title “From rule images to a running controller” alone for 1.1 seconds. The subtitle “Scanned rules → PIC control.” appears at 1.1 seconds; the three source images follow during the remainder of the first narration line. Keep those source images unchanged and at their correct aspect ratios.
- The stated OCR step is based on the user's account: the three images were supplied to an LLM chat for OCR, and the extracted content was formatted as `report12/system.rules`. There is no supplied screenshot of that chat. Illustrate the process with an explicit conceptual, source-derived diagram—not a recreated OCR application or chat. Preserve actual declaration names/ranges and label Rule 41 as a representative source row. Do not imply that the exact depicted intermediate steps or layout are a literal capture of the OCR interaction.
- One genuine MATLAB/Simulink screenshot has been supplied at `assets/screenshots/simulink-model.jpg`; use it as the actual application image, preserve its content/aspect ratio, and do not redraw its interface. No VS Code or MATLAB/Octave screenshots beyond this one are supplied. Other file views must remain source-derived typography, not counterfeit application screenshots.
- Any decorative code excerpt is taken verbatim from the cited project file. Graphics may explain code, but cannot suggest that a mock interface is a real screenshot.
- One worked example is labeled **illustrative / evaluator-verified**, not as a hardware capture. Its readings and outputs were checked by compiling `report12/fuzzy.c` with a small external test harness; no project source was modified for that check.
- The sequence follows the source's logical pipeline. It does not assert this was the author's chronological development order.

## Screenplay

### 1. INTRODUCTION + THE SOURCE — THREE RULE IMAGES  
**00:00–00:05.698667**

**PICTURE / ACTION**  
Open on **“From rule images to a running controller”** alone for exactly 1.1 seconds; do not show the rule image or any other copy during this hold. At 1.1 seconds, reveal **“Scanned rules → PIC control.”** As the narration finishes, move through the three original source tables: `rules1.png` → `rules2.png` → `rules3.png`. Give each authentic image a short clear glimpse with a slight framing move. Fade the last image and its folio together just before the cut to the OCR/source-file scene. Do not add a count-only end card or alter the table contents.

**ON-SCREEN COPY**  
**00:00–00:01.1 — “From rule images to a running controller” only.**  
**00:01.1 onward — title + “Scanned rules → PIC control.” until the source-image transition.**
**“SOURCE IMAGE · 01”** → **“SOURCE IMAGE · 02”** → **“SOURCE IMAGE · 03”**; the final image fades out before the OCR/source-file scene.

**SOUND**  
A measured, curious music bed begins. Three restrained image-arrival ticks; no fake mouse clicks.

**IMAGE SOURCES**  
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules1.png` — heading and rule 1.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules2.png` — rules 2–24 and the beginning of rule 25.
- `/home/marcos/Documents/projects/master/ia/animation1/media/rules3.png` — rule 25 onward through rule 48.

### 2. OCR BECOMES A SOURCE FILE  
**00:05.698667–00:11.531583**

**PICTURE / ACTION**  
Show the three unchanged source images as inputs to a clearly labeled **CONCEPTUAL OCR · SOURCE-DERIVED EXAMPLE** diagram. A “READ → EXTRACT” cue leads to representative declarations from the actual `system.rules`: `UT [16, 30]` with `low / optimal / high`, `Tdiff [-5, 5]` with `negative / zero / positive / large`, `TD [5, 20]`, and `EV [0, 10]`. Briefly highlight actual Rule 41 (`optimal · zero · humid · high` → `medium · fast · de · toward`) as a source-row example, then resolve the declarations and numbered rows into the `system.rules` source-file name. Hold the qualification that the visualized extraction steps are conceptual; preserve all screenshot pixels and do not present any invented intermediate as a literal OCR result, GUI, or chat capture.

**ON-SCREEN COPY**  
Three unchanged source images → **CONCEPTUAL OCR** → source-derived declarations + Rule 41 example → **`system.rules`** (4 inputs · 4 outputs · 48 numbered rules)

**SOUND**  
One soft text-set sound; the music pulse carries directly into the next development step.

### 3. GIVE THE RULES A VOCABULARY  
**00:11.691583–00:27.947583**

**PICTURE / ACTION**  
From the actual declarations at the top of `system.rules`, bring four input names in from the left and four output names from the right. Keep the layout relational, not as a row of cards. Add each variable's membership labels and range as it is named; the full 48-row table stays out of view.

**ON-SCREEN COPY**  
Inputs: `UT` · `Tdiff` · `TD` · `EV`  
Outputs: `CS` · `Fs` · `Mo` · `Fn`  
Ranges appear with their labels: `UT [16, 30]`, `Tdiff [-5, 5]`, `TD [5, 20]`, `EV [0, 10]`.

**SOUND**  
Four low, distinct ticks for the inputs; four answering ticks for the outputs. No synthesized chimes.

### 4. RULE TABLE TO FUZZY INFERENCE SYSTEM  
**00:27.947583–01:20.88625**

**PICTURE / ACTION**  
Show both generation pipelines with their inputs and outputs distinct; do not imply Simulink produces the C header:

1. **00:27.947583–00:49.73425 (21.786667 s):** Visually separate the contributions. `system.rules` supplies the names, ranges, labels and 48 rules; the existing `system.fis` template supplies settings and membership-function shapes. The conceptual `generate_fis.py` node parses and checks the declarations/table, matches membership labels to the template, updates ranges/counts, and converts row labels to indexed FIS rules. Use Rule 41 as the example: `optimal · zero · humid · high → medium · fast · de · toward` becomes `2 2 2 2, 2 3 1 2 (1) : 1`. Membership IDs in this record are 1-based. The generator carries matching curve types/parameters forward; it does not infer curve shapes from the rules. The template and output use the same `system.fis` path. Any membership-shape examples are explanatory marks based on the source template, not screenshots.
2. **00:49.73425–00:57.09425 (7.36 s):** Insert the supplied screenshot `assets/screenshots/simulink-model.jpg` as genuine MATLAB/Simulink evidence, preserving its 1920×1020 aspect ratio. Its refreshed Current Folder shows `report12/report.slx`, `report12/system.fis`, and `report12/system.rules`. Pan from its four Constant/Slider Gain inputs through the Mux and Fuzzy Logic Controller to the Display. The staged `.slx` controller block references `report12/system.fis`, matching the visible file tree. The screenshot's four slider values `{19.2719, 0.11521, 12.2581, 8.3871}` were evaluated with the current FIS in Octave and yield `{26.0980, 80, 0.8344, 0.8344}`, matching the rounded Display values. Label these as screenshot/Simulink-example values, distinct from the C evaluator vector later. The `.slx` UT slider lower bound is 18 while the FIS UT domain begins at 16; preserve that difference in the source note. This is a fuzzy-controller model simulation, not an electrical circuit/plant simulation.
3. **00:57.09425–01:12.395583 (15.301333 s):** Show the separate path `system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`; Simulink is not an input. Briefly show the supported FIS contract: Mamdani with the configured min/max/centroid methods, triangle/trapezoid MFs, unit-weight AND rules, four inputs/outputs, and bounded table capacities. Then show checked source-to-C conversions: UT `[16,30]` becomes `input_min=1600`, `input_span=1400`; UT low trapezoid `[15,16,21,24]` becomes `[1500,1600,2100,2400]`; Fn toward `[0.5,1,1.5]` is normalized over Fn `[0,1]` and stored as the four-field triangle `{50,100,150,150}`. Show Rule 41's 1-based membership IDs `{2,2,2,2} → {2,3,1,2}` in zero-based C array slot `fuzzy_rules[40]`. These are table encodings, not evaluator outputs; `fuzzy.c` performs the evaluation.
4. **01:12.395583–01:20.88625 (8.490667 s):** Give the actual generated-header structure time to read: `input_min[]`, `input_span[]`, `input_mfs[][]`, `output_mfs[][]`, `FUZZY_RULE_COUNT 48u`, and `fuzzy_rules[48]`. Show the actual `fuzzy.c` include relationship and resolve to the firmware build. The header is compiled into firmware; it is not separately copied or loaded onto the microcontroller.

**ON-SCREEN COPY**  
**“system.rules + existing FIS template → `generate_fis.py` → updated `system.fis`”**
**“Rule 41 labels → FIS membership IDs (1-based): `2 2 2 2, 2 3 1 2`”**
**“Simulink controller-model simulation · separate evidence”**
**“`system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`”**
**“UT + input MF coordinates × 100 · output shapes normalized to each output's range”**
**“FIS Rule 41 → `fuzzy_rules[40]` · zero-based row; membership IDs remain 1-based”**
**“`fuzzy.c` includes generated tables → firmware build”**

**FAST FILE PANS / READABLE DETAILS**
1. `report12/system.rules`: declaration lines and the aligned rule-table header, then a short sweep over numbered rows.  
2. `report12/system.fis`: `[System]`, `Type='mamdani'`, `NumInputs=4`, `NumOutputs=4`, `NumRules=48`, `DefuzzMethod='centroid'`; pass the input/output sections and finish with `[Rules]`.
3. Use one source-matched Rule 41 row and its exact indexed FIS line. The membership IDs in the FIS rule and generated C record remain 1-based; only the C array position is zero-based, so Rule 41 is stored in `fuzzy_rules[40]`.
4. Supplied `assets/screenshots/simulink-model.jpg`: genuine MATLAB/Simulink screenshot. Focus on the four source paths, Mux, Fuzzy Logic Controller, Running status, Display, and visible `report12` file tree. The staged `.slx` references `report12/system.fis`; do not redraw the UI. The Display values are the screenshot's Simulink example, not the later C-vector outputs.
5. Generated `report12/fuzzytables.h`: show authentic emitted values for range/shape scaling, normalized outputs and the indexed Rule 41 record. A triangle is stored as four coordinates (`a,b,c,d`), with `d=c`; the output curve can extend past 100 when its source FIS range does. Then pan across the count macros, arrays and rule table. All non-screenshot file views are source-derived typography, not purported VS Code screenshots. Keep highlighted details readable at 1080p; move quickly over dense sections rather than shrinking the type.

**SOUND**  
A restrained mechanical rhythm joins the music as the stages proceed. Let the actual Simulink screenshot carry a short hold, with no fabricated UI sounds; soft, distinct ticks mark the FIS and C header stages. A final low impact marks the tables joining the firmware build.

**SOURCE / ACCURACY**  
`generate_fis.py` defaults `--rules` to `system.rules`, `--template` to the existing `system.fis`, and `--output` to that same path. It parses declarations and locates input/output columns from the named table header; checks ranges, unique labels, rule labels, and consecutive rule numbers; matches MF labels case-insensitively; preserves each matched kind/parameter tuple; updates ranges/counts; and rewrites rules using 1-based membership IDs. Rule 41 maps to antecedent `{2,2,2,2}` and consequent `{2,3,1,2}`. It does not design memberships.

`generate_fuzzy_tables.py` reads that FIS directly. It accepts only the configured Mamdani system/methods, `trimf`/`trapmf`, unit-weight AND rules, exactly four inputs/outputs, up to 255 rules, up to four input and three output memberships, finite coordinates, and values that fit the signed 16-bit parameter fields. Input ranges and MF coordinates are multiplied by 100 and rounded half-up. Output coordinates are normalized against each output's own FIS range to a nominal 0–100 scale (coordinates outside the range may therefore encode below 0 or above 100); they are rounded half-up and stored in the same four-coordinate C struct. For triangles, `d=c`. Thus Fn `[0,1]`'s `toward` `[0.5,1,1.5]` becomes `{50,100,150,150}`. FIS membership IDs stay 1-based in the records; Rule 41 occupies C array slot `fuzzy_rules[40]`. `fuzzy.c` includes the generated header and evaluates the table data; the header is compiled into firmware, not uploaded separately.

The refreshed screenshot's MATLAB Current Folder visibly lists `report12/report.slx`, `report12/system.fis`, and `report12/system.rules`. The staged `.slx` controller block references `report12/system.fis`; the Simulink path remains a separate simulation, not an input to table generation. The model's Slider Gain values `{19.2719, 0.11521, 12.2581, 8.3871}` evaluated through the current FIS in Octave to `{26.0980, 80, 0.8344, 0.8344}`, matching the screenshot's rounded Display values `{26.1, 80, 0.8344, 0.8344}`. Keep these Simulink values distinct from the later C-vector example. The model's UT slider lower bound is 18 while the FIS UT range is `[16,30]`; preserve that difference.

### 5. SEE THE MEMBERSHIP CURVES  
**01:20.88625–01:28.651583**

**PICTURE / ACTION**  
Use genuine plot files already generated for report12. Begin with `assets/mfs/UT.png`, then transition to `assets/mfs/Tdiff.png`. Trace the existing curves and labels without redrawing them into a different result. A small source label identifies `plot_membership_functions.m` as the plotter.

**ON-SCREEN COPY**  
**“A value can belong to a set by degree”**  
**“The curve shape comes from the FIS”**

**SOUND**  
The music opens slightly; a soft line-draw sound follows each plotted curve.

### 6. PORT THE LOGIC TO FIXED-POINT C  
**01:28.651583–01:49.659583**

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
**01:49.659583–02:07.120833**

**PICTURE / ACTION**  
Introduce a labeled illustrative 10-bit ADC vector. It travels through the evaluator's linear input mapping; each converted value lands on its corresponding existing membership plot. Make clear that these are selected demonstration values, not live readings from connected hardware.

**ON-SCREEN COPY**  
**“Illustrative ADC input · evaluator-verified”**  
`UT 585 → 24`  ·  `Tdiff 512 → 0`  
`TD 887 → 18`  ·  `EV 819 → 8`

**SOUND**  
Four quiet ticks as the converted values land. The rhythm pauses once all four are in place.

### 8. RULE 41 FIRES  
**02:07.120833–02:21.574333**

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
**02:21.574333–02:56.465167**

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
| First source image after the title | `assets/screenshots/rules1.png` | Byte-identical staged copy; starts at 2.973218 s after the title and opening narration. |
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
- The screenplay is implemented in `/home/marcos/Documents/projects/master/ia/animation1/index.html` and `compositions/01-source.html` through `11-close.html`. The supplied rule-table and Simulink images remain byte-preserved under `assets/screenshots/`. The expanded 181.565166667-second (3:01.6) timeline remains below the five-minute maximum. The two new explanatory narration clips and measured timing must be finalized before audio-guide/check sign-off. No delivery render has been made; soundtrack integration remains on hold in `AUDIO_PLAN.md`.