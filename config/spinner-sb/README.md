# spinner-sb config

Mesa 7i80DB (ethernet, 192.168.42.121) + 7i77 on sserial port 1. Analog +-10V servo drives for X/Z,
0-10V spindle drive, quadrature encoder feedback, LinuxCNC position loop (`pid`).

Launch: `linuxcnc spinner-sb.ini`

Pin map from `doc/Spinner_SB_Mesa_7i77_Ein_Ausgaenge_Relais.pdf` (planning proposal, wiring not verified).
Pins are `hm2_7i80.0.7i77.1.0.input-NN` / `output-NN`.

| Function | 7i77 / FPGA |
|-|-|
| X drive | `7i77.1.1.analogout0`, `encoder.03` |
| Z drive | `7i77.1.1.analogout1`, `encoder.04` |
| Spindle speed (signed, sign = direction) | `7i77.1.1.analogout5`, `encoder.05` (index for threading) |

| Input | Function | | Output | Function |
|-|-|-|-|-|
| IN00 | Estop chain OK (PNOZ) | | OUT00 | Lamp cycle stop (not running) |
| IN01 | NC start (`halui.program.run`) | | OUT01 | Lamp cycle start (running) |
| IN02 | Collet clamp / release toggle | | OUT02 | Lamp collet clamped |
| IN09 | Air pressure (`motion.digital-in-02`) | | OUT03 | Lamp fault (estop active) |
| IN11 | Door contact (`motion.digital-in-03`) | | OUT04 | Lamp door open |
| IN20 / IN21 | Reference X / Z (inverted) | | OUT05 | Grease impulse (14K1) |
| IN22 / IN23 | End switch +X / -X (inverted) | | OUT06 | Coolant flood (15K1) |
| IN24 / IN25 | End switch +Z / -Z (inverted) | | OUT07 | Spindle flush (15K2), M7 |
| IN29 / IN30 | Tailstock front / back (`digital-in-00 / 01`) | | OUT08 / OUT09 | Collet clamp / release solenoid |
| others | named signals in `io.hal`, no logic yet | | OUT10 / OUT11 | Tailstock forward / back solenoid |
| | | | OUT12 | Spindle indexing (15K5): not driven |

No outputs for spindle direction or a drive-enable relay: direction is the sign of the analog setpoint, drives are enabled through the TB5 ENA pins.

Everything marked TBD in the INI (scales, limits, tuning) is a placeholder; I/O pins are provisional.

Pneumatics (collet, tailstock) keep their state across restarts: `pneu-state.py` writes `pneumatics.state` (git-ignored) on every change and restores it at startup; the solenoid outputs stay off until the restore is confirmed. No file = unclamped / retracted. Collet and tailstock ignore machine enable and e-stop (state and buttons stay); collet unclamp is blocked while the spindle is commanded on or turning (>= 20 rpm). The valve supply must not be cut by the hardware e-stop.

M-codes (remap/, via `motion.digital-out-NN` pulses into the latches in io.hal): M69 clamp collet, M10 release collet
(refused with an abort while the spindle is on or turning), M15 tailstock forward, M16 tailstock back, M57 grease impulse.
Grease also runs automatically: `lube.py` pulses 0.5 s every 40 m of X+Z travel
([LUBE] in the INI), remembers the distance in `lube.state` (git-ignored).
