# From Rule Images to a Running Controller — Storyboard

Frame ranges are zero-based, half-open at 30 fps. The current root timeline is approximately 5,087 frames / 169.565166667 seconds, within the five-minute maximum. Twelve narration clips are active. The three specified disclaimer sentences and take 10's leftover ending phrase are excluded from edited copies; original takes remain untouched. Take 13 is not mounted; the 5.1-second closing scene remains silent. Short 80 ms pauses separate takes 1–2, 2–3, 8–9, 10–11, and 11–12. Rule 41 and every later beat move earlier together to close the unwanted gap.

| Beat | Current picture / narration notes | Source / handoff |
| --- | --- | --- |
| Opening and OCR | Original source images flow through during the opening narration; the OCR/source-file scene follows. | `assets/screenshots/rules1.png`, `rules2.png`, `rules3.png`; conceptual OCR, no captured interface. |
| Vocabulary | Four inputs and four outputs resolve with ranges and labels. | `system.rules` / FIS declarations. |
| Generation | `system.rules` + existing FIS template → `generate_fis.py` → updated FIS, with a distinct Simulink screenshot, direct FIS-to-C-table generation, and header include. | `assets/screenshots/simulink-model.jpg`; source-grounded illustrations. |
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