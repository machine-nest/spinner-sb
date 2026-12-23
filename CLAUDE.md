# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

LinuxCNC configuration files (INI/HAL/XML) for retrofitting a Spinner SB-CNC lathe (1992 manual in
`doc/`). There is no application code, build system, or test suite — this is machine configuration under
version control. "Correctness" means the INI/HAL are internally consistent and match the physical
machine's kinematics.

## Repo layout

- `doc/` — original manuals/schematics (PDFs, read-only reference) plus our own notes:
  - `doc/kinematics.md` — authoritative source for scaling math (screw pitch, gearing, encoder counts).
    Mechanical changes go here first, then into the HAL/INI scale values.
  - `doc/retrofit-plan.md` — phased roadmap (bench → axes → spindle → I/O → tuning).
  - `doc/sb_810t_schematics.md` — searchable transcription of the original schematic PDF (sheets, PLC I/O
    map, terminal strips, drives). From a slightly different machine and this lathe has no turret: use as a hint, verify on the machine.
- `config/spinner-sb/` — the machine config: `spinner-sb.ini`, `spinner-sb.hal` (axes, spindle, encoders),
  `io.hal` (digital I/O, estop), `shutdown.hal`, `tool.tbl`, and a `README.md` with the pin map.
- `tools/` — helper scripts.

## Lathe specifics

- Kinematics: `trivkins coordinates=XZ`; X is diameter or radius per `doc/kinematics.md` — state which and
  keep G7/G8 usage consistent.
- Spindle needs an encoder with index for threading/G33 and CSS; wire `spindle.0.revs` /
  `spindle.0.speed-in` / `index-enable` accordingly.
- Tool table is lathe style (X/Z offsets, tool orientation), not mill length offsets.
- Hardware: Mesa 7i80DB (ethernet) + 7i77 on sserial port 1. Analog +-10V servo drives for X/Z, 0-10V spindle
  drive, quadrature encoders. LinuxCNC closes the position loop with `pid`.
- Pin map: X = `analogout0`/`encoder.03`, Z = `analogout1`/`encoder.04`, spindle = `analogout5` (signed)/`encoder.05`.
  Digital I/O in `io.hal` follows `doc/Spinner_SB_Mesa_7i77_Ein_Ausgaenge_Relais.pdf` (a planning proposal; polarity and wiring unverified).
- `OUTPUT_SCALE` = axis velocity (units/s) at full 10 V, `ENCODER_SCALE` = counts per unit (x4); both derive
  from `doc/kinematics.md`. Wrong sign on either causes runaway, so verify direction with drives disabled first.
- Values marked TBD in the INI are placeholders.

## Validating changes (no automated tests exist)

Validation is manual against LinuxCNC (`linuxcnc config/spinner-sb/spinner-sb.ini`, `halcmd show pin`, `halcmd show sig`).
Check consistency by hand:
- Scale values match `doc/kinematics.md` in magnitude (sign flips direction).
- `[KINS] JOINTS` / `KINEMATICS` match the number of `pid` instances and 7i77 analog outputs wired in HAL.
- 7i77 pin names used in HAL exist for the `[HOSTMOT2] CONFIG` (encoder count, sserial ports).
- Each `[JOINT_n]` block's limits/speeds/accels match the corresponding `[AXIS_x]` block.
- `HOME_SEQUENCE` values encode homing order; the same value means "home together".

## Conventions when extending

- New config variants go in their own `config/<name>/` directory with a short README.
- Keep `doc/kinematics.md` the single source of truth for scaling math; cross-reference, don't recompute inline.
- Keep comments and docs short and on point. Don't copy INI values into docs.
- Don't commit generated/runtime files (see `.gitignore`).
