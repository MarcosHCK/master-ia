# Voiceover draft — From Rule Images to a Running Controller
**Status:** The twelve user-approved original clips remain unchanged. The two additional generator-explanation clips have been synthesized locally with Kokoro and mounted; measured durations are recorded in `voiceover-assets.json`. Take 10's leftover ending phrase and redundant take 13 remain excluded; original WAVs are preserved.
**Picture runtime:** 3:01.6 (181.565166667 seconds; picture expanded by 12 seconds). Narration takes 14 and 15 are mounted; the complete take 15 runs 80 ms past its reserved read window, so later narration audio is shifted by 80 ms without changing picture timing.
**Delivery direction:** One warm, clear, neutral English narrator. Curious and precise, not salesy. Speak at a measured, conversational pace; leave air around the evidence and let the music carry the visual holds.
**Use:** The 12 active approved takes remain in their original order, speed, and audio content. New explanation clips 14 and 15 are mounted after the FIS and C-table narration, respectively. The complete measured take 15 is retained; narration takes 07–12 are shifted 80 ms later to make room, with picture timing unchanged.

## Timed narration

### 1. Source images · 00:00–00:05.7787

**Read window:** 00:00.6–00:05.6987; 80 ms pause before take 2.

> Three scanned rule images become a controller that can run on a PIC.

### 2. OCR to source file · 00:05.7787–00:11.6116

> Here, the images lead to a structured rule file. This is a conceptual reconstruction.

### 3. The rules' vocabulary · 00:11.6116–00:27.9476

> Four inputs and four outputs each have a range and named fuzzy sets. Together, those labels let the rule table describe how the controller should respond. There are forty-eight rules; we’ll follow one example rather than read them all.

### 4. FIS and embedded-table generation · 00:27.9476–01:20.8863

**Source rules + FIS template · 00:27.9476–00:43.7343**

> The rule file supplies names, ranges, labels and rules. An existing FIS template supplies the system settings and membership shapes. The FIS generator combines both to update the system FIS.

**Measured read:** 00:43.7343–00:49.1103 (5.376 s); 624 ms remain before Simulink narration.

> It matches labels to existing curves; rules become FIS indices.

**Separate Simulink model simulation · 00:49.7343–00:57.0943**

> Separately, Simulink runs the fuzzy-controller model from the FIS. It does not generate C tables.

**FIS to C tables · 00:57.0943–01:12.3956**

> For firmware, a different script reads the FIS directly. It converts the fuzzy definitions and rule links into fixed-point C tables.

**Measured read:** 01:06.3956–01:12.4756 (6.080 s); the final ~80 ms is a low-level tail across the picture's header-stage boundary. Subsequent narration is shifted 80 ms later; the picture cut is unchanged.

> It checks FIS support, then scales inputs and output curves for fixed-point tables.

**Header included in firmware · 01:12.3956–01:20.8863**

> The generated header is included by the C source and compiled into firmware; it is not uploaded separately to the PIC.

### 5. Membership curves · 01:20.8863–01:28.6516

> A membership curve gives each input value a degree of belonging. These source plots show the shapes and their overlaps.

### 6. Fixed-point C · 01:28.6516–01:49.6596

> In C, membership uses an integer scale from zero to one thousand. For each rule, the evaluator takes the minimum of its input memberships. It then combines active output shapes by maximum. The fixed-point port follows the same fuzzy logic without floating-point membership calculations.

### 7. Worked input vector · 01:49.6596–02:07.1208

**Read window:** The edited take cuts at 02:07.0408, after “E-V eight” and before the leftover verification phrase; there is an 80 ms pause before Rule 41.

> Now a selected ten-bit ADC vector enters the evaluator. Five hundred eighty-five maps to U-T twenty-four; five hundred twelve to T-diff zero; eight hundred eighty-seven to T-D eighteen; and eight hundred nineteen to E-V eight.

### 8. Rule 41 · 02:07.1208–02:21.5743

**Read window:** Ends at 02:21.4943; 80 ms pause before the centroid scene.

> Those values match Rule 41: optimal, zero, humid, high. The rule points to medium, fast, “de,” toward.

### 9. Centroid outputs to PIC circuit · 02:21.5743–02:56.4652

> Centroid defuzzification returns four outputs: C-S fifty, F-s eighty, M-o sixteen and F-n eighty-four. The inputs reach the PIC through four potentiometers. Motor commands leave through gate resistors and MOSFET switches—not directly from PIC pins. Here, M-o is below the LED threshold, so the LED stays off. F-n crosses its threshold and commands the servo to ninety degrees. The displayed motor commands are fifty and eighty percent.

### 10. Close · 02:56.4652–03:01.5652

The closing title and READ → INFER → DRIVE scene remains, without narration.

## Pronunciation / read notes

- Say **PIC** like “pick.” Say **FIS** as the letters F-I-S. “C tables” means tables compiled into C firmware.
- Read `UT`, `Tdiff`, `TD`, and `EV` as letter names (U-T, T-diff, T-D, E-V). For output names, use the displayed labels: C-S, F-s, M-o, F-n. Keep all source labels visible and correctly cased on screen.
- “De” is the source’s literal output label; preserve it as a label rather than translating it.
- Keep **conceptual**, **representative**, and **evaluator-verified** qualifications. Do not imply an OCR screen capture, live sensor feed, or measured physical hardware result.
- The output threshold is source-grounded: `Mo 16` leaves the LED off and `Fn 84` selects the 90-degree servo command. The motor percentages are controller outputs, not evidence of motors turning.

## Timing and mix notes

- The original cut had an 80 ms handoff after take 10; the 12-second generation expansion now moves Rule 41 and all later picture/voice beats 12 seconds later. Take 13 is not mounted; the closing scene remains silent. Do not speed up or replace the approved takes. Music is still on hold.
- Treat the displayed filename/code details as visual evidence; the narration explains the relationship rather than spelling every path aloud.
- The takes use voice `am_michael` at speed `0.95`; durations and final text are listed in `voiceover-assets.json`. The original takes are preserved; the composition uses trimmed copies for clips 2, 10, 11, and 12.
- Fourteen narration clips are mounted. The rebuilt `renders/voiceover-timing-preview.wav` spans the picture runtime; the final scene is silent. No word-level timestamps are inferred from scene ranges.