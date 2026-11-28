# From Rule Images to a Running Controller — Storyboard

Frame ranges are zero-based, half-open at 30 fps. The expanded root timeline is 5,447 frames / 181.565166667 seconds, within the five-minute maximum. Twelve original narration clips are retained unchanged, with two measured generator explanations now mounted. The three specified disclaimer sentences and take 10's leftover ending phrase remain excluded; original takes remain untouched. Take 13 is not mounted; the 5.1-second closing scene remains silent. Later audio clips are shifted 80 ms after the measured 6.080-second take 15; picture timing is unchanged.

| Beat | Current picture / narration notes | Source / handoff |
| --- | --- | --- |
| Opening and OCR | Original source images flow through during the opening narration; the OCR/source-file scene follows. | `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`; conceptual OCR, no captured interface. |
| Vocabulary | Four inputs and four outputs resolve with ranges and labels. | `system.rules` / FIS declarations. |
| Generation | `system.rules` + existing FIS template → validate/match labels and preserve curve shapes → Rule 41 FIS indices; a distinct Simulink screenshot; then direct FIS contract checks/scaling → four-field C membership records and indexed rule array → `fuzzy.c` include. | `assets/screenshots/simulink-model.jpg`; actual generator/header values. Membership IDs stay 1-based; Rule 41 is stored at zero-based `fuzzy_rules[40]`. Simulink is separate from C-table generation. |
| Membership and fixed point | Authentic UT and Tdiff plots lead into the integer-membership explanation. | Original plots and relevant `fuzzy.c` logic. |
| Input vector | The shortened take ends after EV 8; the “verified, not live hardware” disclaimer sentence is removed. | Evaluator-verified example; no claim of a live sensor sample. |
| Rule 41 | The spoken explanation ends after “de, toward”; its hardware-measurement disclaimer is removed. | Original, unaltered `rules3.png` row 41. |
| Centroid circuit | The spoken output explanation ends after the 50/80-percent motor values; the physical-circuit-test disclaimer is removed. | Source-documented PIC/circuit diagram; illustrative vector. |
| Close | Separate 5.1-second takeaway card remains in silence after narration. | “Read the rules. Let the controller act.”; no CTA/logo. |

## Asset handoff

- `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`: supplied source images, byte-preserved.
- `assets/screenshots/simulink-model.jpg`: authentic supplied Simulink screenshot, preserved.
- `assets/models/report.slx`: staged source model; its UT slider lower bound remains distinct from the FIS UT range.
- `assets/mfs/*.png`: authentic membership plots, copied unchanged.