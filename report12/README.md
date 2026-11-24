
# ia2

## Getting Started

- Press **Ctrl + Shift + B** to build the project.
- Open the Command Palette (**Ctrl + Shift + P**) and search for "MPLAB" to discover other available commands.
- Need more help? Visit the [MPLAB support site](https://www.microchip.com/en-us/support/all) or the [MPLAB website](https://www.microchip.com).
- Found a bug or have feedback? Open the Command Palette (**Ctrl + Shift + P**) and run
  **MPLAB: Report Issue** to let us know.

## Inputs and Outputs

All four potentiometers should have their outer terminals connected to the PIC's
**VDD** and **GND**; connect each wiper to its corresponding analog input. This
maps each 0–VDD reading linearly across that FIS input's range. Never let an
analog input exceed VDD. Each control-loop iteration includes a 20 ms delay, in
addition to ADC, fuzzy-evaluation, and LCD update time.

| Control | PIC pin | Function |
| --- | --- | --- |
| P1 | RA0/AN0 | Fuzzy input `UT`, linearly mapped to 16–30 |
| P2 | RA1/AN1 | Fuzzy input `Tdiff`, linearly mapped to -5–5 |
| P3 | RA2/AN2 | Fuzzy input `TD`, linearly mapped to 5–20 |
| P4 | RA3/AN3 | Fuzzy input `EV`, linearly mapped to 0–10 |
| L1 | RB0 | LED output; use a current-limiting resistor |
| M1 MOSFET gate | RB1 | Software PWM speed output, approximately 1 kHz (5% steps) |
| M2 MOSFET gate | RB2 | Software PWM speed output, approximately 1 kHz (5% steps) |
| S1 signal | RB3 | Software servo PWM, approximately 50 Hz; 1–2 ms maps to 0–90° |
| LCD RS | RC6 | HD44780-compatible LCD register select |
| LCD E | RC7 | HD44780-compatible LCD enable |
| LCD D4–D7 | RD4–RD7 | LCD 4-bit data bus |

The Mamdani fuzzy controller in `system.fis` is implemented in `fuzzy.c` and
`fuzzy.h` using fixed-point arithmetic and centroid defuzzification. ADC readings
are linearly scaled into the FIS input ranges. Its `CS` and `Fs` outputs set M1
and M2 speed from 0–100%. `Mo` turns the LED on at 0.5 or above. `Fn` selects a
0-degree servo position below 0.5 and 90 degrees at or above 0.5 (the crossover
between its `away` and `toward` output membership functions). The current FIS has
48 rules and defines two `TD` memberships: `optimal` and `humid`. If no rule fires,
the evaluator safely returns zero outputs. The firmware reads all four inputs on
each control-loop iteration.

### Regenerating the FIS tables used by the firmware

`system.fis` is the source for the fixed-point membership and rule tables in
`fuzzytables.h`. After changing the FIS, regenerate the header with:

```sh
python3 generate_fuzzy_tables.py
```

The script validates the FIS against the fixed-point evaluator's supported
Mamdani methods and table capacities. `fuzzystructs.h` holds the shared table
types and fixed capacities; `fuzzy.c` includes the generated `fuzzytables.h`.
Do not edit `fuzzytables.h` by hand. The separate `generate_fis.py` script
rebuilds `system.fis` from `system.rules` when the rule table is the source of
an update.

The firmware alternates between
an input page (`UT`, `Tdiff`, `TD`, `EV`) and an output page (`CS`, `Fs`, `Mo`,
`Fn`), changing pages about once per second. Tie the LCD `R/W` pin to GND; connect
its contrast pin through a suitable contrast potentiometer. Wire `RS` to RC6,
`E` to RC7, and LCD `D4`–`D7` to RD4–RD7 in that order; also connect LCD `VSS` to
GND and `VDD` to the LCD's supply voltage. The firmware disables the EUSART and
clears `TRISE.PSPMODE` (bit 7) so PORTD works as GPIO. Connect the backlight
anode/cathode only as specified by the module; add a series resistor if the board
does not already include one.

Use an n-channel IRLZ44N as a low-side switch for each type 130 motor, with a
**1 kΩ gate resistor**. Connect each MOSFET source to ground and its drain to the
motor's low side; connect the motor's other side to its suitable motor supply.
Fit a flyback diode across each motor (cathode to the positive supply) rated for
the motor current. Connect the motor supply ground, PIC ground, servo supply
ground, and potentiometer ground together. Do not power the motors or servo
directly from PIC I/O pins.

## Project Structure

- 📦 `_build` — The [CMake build tree](https://cmake.org/cmake/help/latest/manual/cmake.1.html#introduction-to-cmake-buildsystems); safe to delete, regenerated on next build.
- 📦 `cmake` — Generated [CMake](https://cmake.org/) files; can be deleted if `user.cmake` has not been added.
- 🚀 `out` — Final build artifacts.
- ⚙️ `.vscode` — VS Code workspace configuration; see [VS Code docs](https://code.visualstudio.com/docs/getstarted/settings).
- ⚙️ `.vscode\settings.json` — Workspace-specific settings.
- 📝 `.vscode\ia2.mplab.json` — The MPLAB project file. ❗ Should not be deleted.

## Compile

```sh
"C:\Users\marco\.mplab\app-finder\apps\cmake\v4.5.0\cmake-4.5.0-windows-x86_64\bin\cmake.exe" --build ".\_build\ia2\default"
```