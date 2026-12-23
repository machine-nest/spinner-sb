# spinner-sb config

Mesa 7i80DB (ethernet, 192.168.42.121) + 7i77 on sserial port 1. Analog +-10V servo drives for X/Z,
0-10V spindle drive, quadrature encoder feedback, LinuxCNC position loop (`pid`).

Launch: `linuxcnc spinner-sb.ini`

| Function | 7i77 / FPGA |
|-|-|
| X drive | `7i77.1.1.analogout0`, `encoder.00` |
| Z drive | `7i77.1.1.analogout1`, `encoder.01` |
| Spindle speed | `7i77.1.1.analogout2`, `encoder.02` (index for threading) |
| Hand wheel (MPG) | `encoder.03` (not wired in HAL yet) |
| Estop chain OK | `7i77.1.0.input-00` |
| Home X / Z | `input-20` / `input-21` (NC) |
| Limit X- / X+ | `input-22` / `input-23` (NC) |
| Limit Z- / Z+ | `input-24` / `input-26` (NC) |
| Drive enable | `output-00` |
| Spindle fwd / rev | `output-01` / `output-02` |
| Flood | `output-03` |
| Collet clamp / unclamp solenoids | `output-04` / `output-05` |
| Tailstock forward / retract solenoids | `output-06` / `output-07` |
| Grease pump / relay | `output-08` |

Everything marked TBD in the INI (scales, limits, tuning) is a placeholder; I/O pins are provisional.

Pneumatics (collet, tailstock) keep their state across restarts: `pneu-state.py` writes `pneumatics.state` (git-ignored) on every change and restores it at startup; the solenoid outputs stay off until the restore is confirmed. No file = unclamped / retracted. Collet and tailstock ignore machine enable and e-stop (state and buttons stay); collet unclamp is blocked while the spindle is commanded on or turning (>= 20 rpm). The valve supply must not be cut by the hardware e-stop.

M-codes (remap/, via `motion.digital-out-NN` pulses into the latches in io.hal): M69 clamp collet, M10 release collet
(refused with an abort while the spindle is on or turning), M15 tailstock forward, M16 tailstock back, M57 grease impulse.
Grease also runs automatically: `lube.py` pulses 0.5 s every 40 m of X+Z travel
([LUBE] in the INI), remembers the distance in `lube.state` (git-ignored).

I/O monitor (from this directory, LinuxCNC running): `halshow inputs.halshow` (all 7i77 inputs, encoders 00..03),
`halshow outputs.halshow` (all 7i77 digital and analog outputs).
