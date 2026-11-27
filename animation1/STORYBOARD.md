# From Rule Images to a Running Controller — Storyboard

Frame ranges are zero-based, half-open at 30 fps. They tile `[0, 6600)` (6,600 frames / 220 seconds) with no gaps or overlaps. The standalone “48 rules” card is suppressed: the final source image and folio fade together at 6.72–6.9 s, then OCR begins directly. The opening holds the title alone for 1.1 seconds, then reveals the subtitle before the source images. The screenplay supplies story/copy; this board assigns frame-level visual focus. All typography is source-derived, not a simulated IDE; the supplied Simulink image is the one authentic application screenshot.

| Frames | Time | Beat / visible action | Readable proof / copy | Source / handoff |
| 0000–0033 | 00:00–00:01.1 | Main title is the only on-screen copy; held for 1.1 s. | “From rule images to a running controller.” | Typographic title on neutral ground; no opening image. |
| 0033–0102 | 00:01.1–00:03.4 | Subtitle fades in beneath the still title; both remain through 3.4 s. | “Scanned rules → PIC control.” | Main title remains present; title card clears at 3.4 s. |
| 0102–0108 | 00:03.4–00:03.6 | Brief clear beat between the title card and source evidence. | — | Neutral ground; first source image begins at 3.6 s. |
| 0108–0138 | 00:03.6–00:04.6 | First source fragment arrives at original ratio. | “SOURCE IMAGE · 01” | `assets/screenshots/rules1.png`; source unchanged. |
| 0138–0171 | 00:04.6–00:05.7 | Second fragment continues the sequence. | “SOURCE IMAGE · 02” | `assets/screenshots/rules2.png`; cut on table edge. |
| 0171–0207 | 00:05.7–00:06.9 | Third fragment completes the source sequence, then image and folio fade together. | “SOURCE IMAGE · 03” | `assets/screenshots/rules3.png`; preserve actual rows; 0.18 s fade at end. |
| 0207–0357 | 00:06.9–00:11.9 | Source fragments feed OCR, extracted labels align, and filename resolves. | “LLM-assisted OCR” → `system.rules` | Direct handoff after final source image fade; typographic transformation, no recreated chat UI. |
| 0357–0987 | 00:11.9–00:32.9 | Four inputs and outputs arrive; their labels, ranges, and membership vocabulary resolve. | `UT`, `Tdiff`, `TD`, `EV`; `CS`, `Fs`, `Mo`, `Fn`; source ranges and labels. | Declarations from `system.rules` / FIS. |
| 0987–1377 | 00:32.9–00:45.9 | `system.rules` and the FIS template resolve into the named Mamdani FIS. | 4 inputs; 4 outputs; 48 rules; `system.fis`. | Rule file supplies labels/ranges/rules; FIS template supplies matched MF shapes and settings. |
| 1377–1617 | 00:45.9–00:53.9 | Supplied Simulink screenshot shows the distinct controller-model simulation. | Display values `26.1`, `80`, `0.8344`, `0.8344`. | Genuine screenshot; not the later C evaluator example. |
| 1617–1857 | 00:53.9–01:01.9 | The FIS goes directly through the C-table generator. | `system.fis` → `generate_fuzzy_tables.py` → `fuzzytables.h`. | Simulink verifies the model but does not feed the header generator. |
| 1857–2007 | 01:01.9–01:06.9 | Generated-header overview resolves on the rule count. | `FUZZY_RULE_COUNT 48u`; `fuzzy_rules[48]`. | Header is compiled into firmware, not separately loaded onto the PIC. |
| 2007–2487 | 01:06.9–01:22.9 | Authentic UT and Tdiff plots lead into the degree-membership idea. | `low / optimal / high`; `negative / zero / positive / large` | Authentic plots, unaltered. |
| 2487–3207 | 01:22.9–01:46.9 | Membership curve becomes fixed-point math; min rule strength and max aggregation resolve into sampled centroid. | `0–1000`; minimum; maximum; “No floating-point membership math.” | Relevant source logic from `fuzzy.c`. |
| 3207–3957 | 01:46.9–02:11.9 | Evaluator-verified ADC counts convert to named FIS values, one axis at a time. | `585/512/887/819` → `UT 24.0`, `Tdiff 0.0`, `TD 18.0`, `EV 8.0` | Illustrative, not live hardware; `fuzzy_adc_to_input`. |
| 3957–4647 | 02:11.9–02:34.9 | Original screenshot shows Rule 41; antecedents lead to the rule's consequents. | `optimal · zero · humid · high` → `medium · fast · de · toward` | CSS-framed crop of unchanged `rules3.png`; exact source row. |
| 4647–6447 | 02:34.9–03:34.9 | Integrated centroid-to-circuit scene: ADC/domain values remain above the complete input/PIC/actuator schematic; output commands resolve and trace to their components. | `585/512/887/819` → domains; `CS 50`, `Fs 80`, `Mo 16`, `Fn 84` → M1/M2/LED/S1. | README-confirmed topology; evaluator-verified, illustrative—not live hardware; PIC pins control MOSFETs/LED/servo signal, not actuator supply current. |
| 6447–6600 | 03:34.9–03:40 | Separate closing scene lands the takeaway. | “Read the rules. Let the controller act.”; READ → INFER → DRIVE | `compositions/11-close.html`; 5.1-second hold, no logo/CTA. |

## Asset handoff

- `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`: exact supplied source images, byte-preserved.
- `assets/screenshots/simulink-model.jpg`: byte-identical copy of the refreshed user-supplied MATLAB/Simulink screen; its visible file pane shows `report12/system.fis` and `system.rules`. Preserve the screenshot rather than recreating the app UI.
- `assets/models/report.slx`: byte-identical copy of `report12/report.slx`; the controller block's FIS reference is `report12/system.fis`. Model UT slider range is 18–30; current FIS UT range is 16–30.
- `assets/mfs/*.png`: authentic generated report12 plots, copied unchanged.
- One authentic MATLAB/Simulink screenshot is supplied at `assets/screenshots/simulink-model.jpg`; no other application screenshots or hardware photographs have been supplied. Use diagrams and truthful source-derived typography for everything else.
