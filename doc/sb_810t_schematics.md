# Spinner SB-Drehautomat 810T GA2: electrical schematics (transcription)

Source: `sb_810t_1992_06_26.pdf` (36-page scan, 200 dpi, no text layer; "UR PLAN 10.92").
Transcribed by reading each page image. Original is German (kept for labels, translated in brackets).
**Caveats**
- **This machine has no tool turret.** All turret sheets (18.x, 19.0 turret parts, A3.x outputs, E3.1-E3.3, bridges "ohne Option Revolver") are irrelevant here; ignore them.
- **The documentation is from a slightly different machine** (810T GA2 with options such as C-axis, bar feeder, driven tools, Sinumerik 810T/S5-100U). Option set, I/O numbers and valve types may differ on this lathe. Treat everything here as a hint and verify against the real wiring before relying on it.

Hand annotations in the scan are marked **(hand)**. Items that were hard to read are marked `?`.

Conventions
- **Sheet ID** = number in the title block (bottom right). The two numbers in the bottom corners are the previous and next sheet. PDF page = order in the file.
- Cross-references like `1.2.9/1L1` = sheet 1.2, column 9, signal 1L1. Columns 0-9 are printed along the top edge.
- Title block: SPINNER, 8029 Sauerlach, SB-DREHAUTOMAT, drawn by HI, 13 Nov 1991.
- Device tags: `<sheet-digit><letter><n>`: Q breaker, F fuse/MCB, K contactor/relay, M motor, X terminal strip, S switch, H lamp, A assembly, R resistor, T transformer.

---

## Index (PDF page -> sheet)

| PDF p | Sheet | Content |
|-|-|-|
| 1 | cover | options table, terminal strips |
| 2-3 | 1.1, 1.2 | main supply, coolant pump, lamp, socket, PE table |
| 4-5 | 2.0, 2.1 | Elektro I/II/III, EXE supply, bar feeder, chip conveyor |
| 6 | 3.0 | feed-drive power supply (SIMODRIVE) |
| 7-8 | 3.1, 3.2 | **spindle, X, Z drives (analog setpoint, enable, tacho)**, driven tool, C-axis |
| 9-10 | 4.0, 4.1 | 24 V supply, Sinumerik 810T, S5-100U PLC |
| 11-12 | 5.0, 6.0 | **E-stop (Pilz)**, contactors, panel pushbuttons |
| 13-18 | 7.0 to 11.0 | PLC inputs E0.0 to E3.7 |
| 19-20 | 12.0, 12.1 | PLC inputs E4.x, E5.x (feed override code) |
| 21-25 | 13.0 to 17.0 | **PLC outputs A0.0 to A3.7** (clamp, tailstock, lube, lamps) |
| 26-29 | 18.2 (inserted), 18.0, 18.1, 18.2 | turret (**not present on this machine**) |
| 30-31 | 19.0, 20.0 | BCD / helper outputs A4.x, A5.x |
| 32-34 | 21, 22, 23 | terminal strips X0, X1, X2 |
| 35-36 | 24, 24.1 | cabinet layout |

## Retrofit-relevant findings

- **Drives:** SIMODRIVE 6SC 610x rack **3A1**, analog setpoint (terminal 56/14) + enable (terminal 9/65, via contact **5K1**) per axis, tacho feedback. Motors: spindle **3M1** 18 Nm / 60 A, X **3M2** and Z **3M3** 2.2 Nm / 6.1 A (sheet 3.1). The drives report ready on terminal 73.2 -> PLC E0.7, and "drives on" via 5K2 53-54 (sheet 16.0).
- **E-stop chain:** Pilz **5A0.0** with E-stop buttons 5S1/5S1.1, end-limit relays 10K1..10K4 and feeder/turret loops (sheet 5.0). Contactors 5K1 (charging) and 5K2 (mains) power the drives.
- **Limits and reference:** NC reference switches X (S24.1) and Z (S25.1) on E1.7 / E2.0, NC end limits +X S21, -X S20, +Z S23(+S23.1 tailstock), -Z S22 on E2.1-E2.4. All NC (sheet 10.0).
- **Clamp (collet) pneumatics:** two valves, **14Y1 = Spannen vor (M68)** on A1.0, **14Y2 = Spannen zurück (M69)** on A1.1 (sheet 14.0). Panel button 7S2.0E / foot switch 7S2.2 -> E0.2 "Spannen/Entspannen"; 7S3E "Spannen innen/aussen" -> E0.3; lamp 13H5 "gespannt" on A0.4. Air pressure switch 8S3 -> E1.1.
- **Tailstock pneumatics:** two valves, **15Y1 = Reitstock vor (M15)** on A1.7, **15Y2 = Reitstock zurück (M16)** on A2.0 (sheet 15.0); panel pushbuttons 11S2 / 11S3 on E3.4 / E3.5.
- **Spindle indexing option:** A2.5 (M19) via 15K5, E3.6 feedback.
- **Coolant:** pump 1M1 via contactor 6K1 (panel button 6S1); Kühlmittel I/II valves via 15K1 / 15K2 (A2.1 / A2.2).
- **Lube pulse (M57):** A1.6 -> 14K1 -> valve/pump 14Y7.
- **Feed override:** 5-bit coded rotary switch 12B1.0 on E5.0-E5.4 (sheet 12.1).
- **Guard door / bypass:** 8S5 door switch E1.3, key bypass 8S4 E1.2; lamp 17H1 on A3.7.
- **Measuring system:** option "25-fach EXE" (Heidenhain EXE interpolation box) supplied via 2F4 and plug 2X4 / 2A1 (sheets 2.1, 24).
- **Supply:** 3x380 V + N, 35 A main; 24 V DC from **4G1** via 4Q1 (control 16 A); Sinumerik 810T supply 4F1 6 A, load supply 4F2 10 A (sheet 4.0).

---

## PDF p1: Cover sheet (Deckblatt), sheet 1.1 area

**SB-Drehautomat 810T GA2**, "UR PLAN 10.92" (hand), "Intern II" (hand).

| Item | Value |
|-|-|
| Betriebsspannung (supply) | 3x380 VAC / 220 V, 35 A |
| Steuerspannung (control) | 24 VDC, 16 A |
| Leiterfarben, Hauptstromkreis (main) | black 1.5 / 2.5 / 6 mm² |
| Leiterfarben, Steuerkreise 24 VDC | blue 1.0 / 1.5 / 2.5 mm² |

Terminal strips (Klemmenleisten)
| Strip | Meaning |
|-|-|
| X1 | 380/220 V / N / PE |
| X2 | 24 VDC in cabinet |
| X3 | input of terminal converter (Eingang Klemmenleistenumsetzer) |
| X3.1 | input of terminal converter (extension) |
| X4 | output of terminal converter |
| X5 | 24 V DC rear side (hand: "24V DC Rückseite") |
| X6 | (blank) |

Options table (Option / Bezeichnung / M-command / fitted)
| # | Option | M-cmd | Fitted |
|-|-|-|-|
| 1 | Spindel-Indexierung (Elektro III) [spindle indexing] | | |
| 2 | Spindel-Spülung (Kühlmittel II) [spindle flushing] | | |
| 3 | Elektro I | M70/M71 | X |
| 4 | Elektro II | M72/M73 | X |
| 5 | Stangenvorschub [bar feeder] | | (hand X) |
| 6 | Reitstock [tailstock] | M15-16 | |
| 7 | Werkzeugrevolver [turret] | | |
| 8 | Elektro III | M81-91 | |
| 9 | Luft 1-4 [air] | | |
| 10 | Autom. Mess-Station | | |
| 11 | Späne-Förderer [chip conveyor] | | |
| 12 | ANGWGZ. (angetriebene Werkzeuge? driven tools) `?` | | (hand X) |
| 13 | Stückzähler [part counter] | | |
| (hand) | C-Achse | | X |
| (hand) | Teilabgr. `?` | | X |
| (hand) | Ext. VKS `?` | | X |

---

## Sheet 1.1 (PDF p2): Einspeisung Hauptstromkreis (main supply)

Prev 1.0 / next 1.2.
- Input `X0`: L1, L2, L3, PE, N. Cover note `*`: "Abdecken und mit Warnschild versehen" [cover and fit warning sign].
- **Q1** main switch (poles 1-2, 3-4, 5-6) -> **1F0** 35 A fuses (3-pole) -> distribution.
- Outgoing bus (right edge): `1L1`, `1L2`, `1L3`, `2L3`, `N`, `PE`, to sheet 1.2.0 (column 9 -> `1.2.9`? as printed `/1.2.0`).
- **1F1** 16 A MCB (aux contact 23/24, ref 8.0.5) on L2 -> terminals X4 / X5 (N, PE):
  - **1S2** switch (13-14, crossed out in the scan), terminal X5-60.
  - **1A1** heat exchanger (Wärmetauscher) KG 4166, 250 W, 3.2 A, terminals 60/61/PE.
  - **1P1** operating hours counter (Betriebsstundenzähler), terminals 4 and N.

## Sheet 1.2 (PDF p3): Hauptstromkreis 2

Prev 1.1 / next 2.0. Inputs `1L1 1L2 1L3 2L3 N PE` from 1.1.9; outputs to 2.0.0.
- **1F2** 10 A MCB -> **6K2** contact (13-14, ref 6.0.3) -> X1-6, X1-7 (N), PE -> **1H1** machine lamp (Maschinenbeleuchtung).
- **2F1** 10 A MCB -> terminals X1-8, X1-9(N), PE -> **1X1** Schuko socket on panel (Schukosteckdose Panel).
- **1Q2** motor protection 0.25 A or 1.5 A (aux 13-14, ref 8.0.5) -> **6K1** contactor (6.0.2) poles 13-14, 23-24, 33-34 -> **1M1** 3~ coolant pump (Kühlmittel), terminals X1-1/2/3. **1RC1** RC suppressor across 6K1 contacts.
  - Pump types noted: TB40/120 0.12 kW / 0.25 A; TB21/120 0.63 kW / 1.5 A.
- **PE connection table** (PE-Anschlüsse), cross-sections:
  | Part | mm² |
  |-|-|
  | Maschinenbett (machine bed) | 35 |
  | Trafo/s | 6 / 2.5 |
  | Trafoplatte | 6 |
  | Schaltschranktüre (cabinet door) | 6 |
  | Widerstandsplatte | 6 |
  | Schaltschrank (cabinet) | 16 |
  | LSC-Montagerahmen | 6 |
  | Regler (hand) | 6 |
  | Rückwand (hand) | 6 |
  | Steuerung (hand) | 16 |
  | Panel (hand) | 6 |
  | Trennkl. (hand) | 2.5 |
  | Revolver (hand) | 1.5 |
  | PE OX5.1 (hand) | 1.5 |
  | CPU 100 (hand) | 1.5 |
  | X 131 (hand) | 16 |
  Hand note: "(7 x PE von unten inkl. X131)" `?`. Each row ticked off (hand).

## Sheet 2.0 (PDF p4): Hauptstromkreis 3

Prev 1.2 / next 2.1. Bus 1L1-1L3, N, PE in from 1.2.9, out to 2.1.0.
- **Elektro I, option 3 (M70-M71)**, "Versorgung für Elektro I HF-Spindel 450 W" [supply for HF spindle], START-STOP:
  - **2F3** 10 A MCB (aux 23-24, 8.0.5) -> X1-10; N at X1-11; PE.
  - **13K1** contactor (13.0.7), contacts 11-14 and 21-22 -> X1-12/13/14/15 -> plug **2X1** pins 1, 2, 3, 4, PE (2X1 pins 1/3 and 4/2 loop outputs; 2/3 bridged).
- **Elektro II, option 4 (M72-M73)**: **2F2** 10 A MCB (aux 23-24, 8.0.5) -> **13K2** contact (13.0.0, 13-14) -> X1-16, X1-17 (N), PE -> plug **2X2** A3, C2, PE.
- **Elektro III, option 8 (M81-M91)**: **2Q1.1** motor protection (aux 13-14, 8.0.5) -> **13K0** contactor (13.0.6, poles 13-14, 33-34, 43-44) with **2RC1** RC suppressor -> plug **2X3** A1, A2, A3, PE; X1 PE31.

## Sheet 2.1 (PDF p5): Hauptstromkreis 4

Prev 2.0 / next 3.0. Bus in from 2.0.9; out to 3.0.0 (`1L1 1L2 1L3`, `PE`, `P24` -> 3.0.9, `N24` -> 4.0.0).
- **Messsystem option: 25-fach EXE** [25x interpolation EXE scale electronics]: **2F4** 10 A MCB (aux 23-24, 8.0.5) -> X1-18, X1-19 (N), PE -> **2A1** (EXE measuring system).
- **Option 5 Stangenvorschub (bar feeder)**, plug strip **2X4**:
  - Inputs via X5-4 / X2-5, X2-10: **15K4** contact (15.0.6, 13-14) on 24 V.
  - Signals to PLC: `E25/10.0.6`, `NA1/5.0.0`, `NA2/5.0.0`, `E26/10.0.6`.
  - Devices: **2S2** (P) "Stangenende" [end of bar], **2S3E** "Stangenvorschub Automatik" (3-4), pressure command (Druckbefehl) coil on B5/B4, plug pins B2, B3, C2, C3, C1, C4, B5, B4, A1-A3, PE.
  - Feeder motor 3~ via **2Q1** (aux 13-14, 8.0.5) on X1-20/21/22, PE31.
  - Note `*`: "NOT-AUS bei Betrieb ohne Stangenende: C2 und C3 brücken" [for operation without bar end, bridge C2 and C3].
- **Option 11 Späneförderer (chip conveyor)**: **2Q2** motor protection 0.58 A -> **6K3** contactor (6.0.4) with **2RC2** RC suppressor -> plug **2X5** 1/2/3/PE -> reversing switch **2S1** (pos. 0/1, contacts 2,5 / 6,7 / 9,10) -> **2M3** 3~ conveyor motor.

## Sheet 3.0 (PDF p6): Vorschubantriebe Stromversorgung (feed drive power supply)

Prev 2.1 / next 3.1. Bus in from 2.1.9; out to 4.0.0.
- **3F1** 20 A 3-pole MCB -> **5K1** (5.0.5) contactor -> **5K2** (5.0.7) contactor with brake/discharge resistors **R4.1** 22 Ω, **R4.2** 22 Ω, **R4.3** 22 Ω (printed "220hm") -> **T1** 3-phase transformer (choke/trafo).
- Power module (Stromversorgung BG G0), "Einspeisung 3x165 V" input U/V/W, PE (X1-PE39, 10 mm²).
  - Optional **Zwischenkreis-Spannungsbegrenzung BG** with **G20** (R ext. max. 1.1 Ω), terminals 1, 3, P200A.
  - 24 V (`P24/2.1.9`) feeds terminals 1 and 3 on the DC-link limiter.
  - Terminal 44 hand-wired: "Kl. 96 Spindel" (hand).
  - Terminals/signals: 7 and 5 (1 kΩ 0.5 W between them), 72, 73.2, 74 (BTB, ready-to-operate), 73.1 (Impuls FG, pulse enable), 63, 9, 9, 64 (Alle Achs FG, all-axes enable).
  - Outputs to PLC: `163/16.0.7` (hand: X0.0 B0.5), `E07/8.0.5` (hand: X3.0 B0.7), `X24/8.0.5` (hand: X2 4), `E30/11.0.0` (hand: X3.0 B3.0).
  - X131 -> PE B10 (`PE B10/4.0.5`), 16 mm², "Direkt mit SINUMERIK 810 verbinden" [connect directly to Sinumerik 810].
- Notes "Neu ab KW 33/90": Rea. BG N11 Wid. R605 = 1.1 MΩ, Kund.print R31 = 1 kΩ; G0 R22 unsolder, G0 resistor 1.0 kΩ between terminals 5 and 7; bridge from Kl. 44 to Kl. 96 (Reg. Sp.); G0 Kl 63-9, Kl 64-9.

## Sheet 3.1 (PDF p7): Vorschubantriebe Spindel, X-Achse, Z-Achse (drives: spindle, X, Z)

Prev 3.0 / next 3.2. Drawn 15 Mar 1991, rev 28 Jan 1992. **Most relevant sheet for the retrofit.**

Analog drive modules in rack **3A1** (Siemens SIMODRIVE 610-style: "Regler BG" control card + "Leistungsteil" power section):
| Axis | Control card | Power section | Motor | Tacho / feedback |
|-|-|-|-|-|
| Spindle | N11 (N21 with option C-axis) | A90 | **3M1**, 18 Nm, 60 A, 3~ | **TG** via XS311 / X311 (N1), cable "11" |
| X-Achse | N12 | A28 | **3M2**, 2.2 Nm, 6.1 A | **TG** via XS321 / X321 (N1) |
| Z-Achse | N13 | A28 | **3M3**, 2.2 Nm, 6.1 A | **TG** via XS331 / X331 (N1) |

Power inputs: spindle L1 L2 L3; X 1L1 1L2 1L3; Z 2L1 2L2 2L3. PE from 3.0.9/PE.

Setpoint / enable wiring from the NC (Sinumerik 810, connector **NC X141**), shielded pairs to ERDE (earth). Per drive: terminal 56 = Sollwert + (setpoint), 14 = Sollwert - (setpoint ground), 9 = Freigabe + (enable), 65 = Freigabe (enable relay contact side).
| Axis | NC X141 pins (in order 56, 14, 9, 65) | Wire colours as drawn |
|-|-|-|
| Spindle | 12, 25, 9, 22 | ws/gn, ws/ge, ws/rt, ws/or |
| X-Achse | 4, 17, 19, 14 | or, rt, sw, br |
| Z-Achse | 16, 5, 21, 8 | ws, gr, bl, vio |
- Enable path (terminal 65): through contact **5K1** (5.0.5): spindle 5K1 63-54, X 5K1 63-64, Z 5K1 73-74.
- Spindle: additionally **15K5** (15.0.8) NC contact 21-22 in series (X5-33 / X5-32), note "Ohne Index: Klemmen brücken" [without index, bridge terminals].
- **Option C-Achse** (dashed box): extra tacho on N1 X331 / XS311, goes to `N2/3.2.4`.
- Motor wiring U/V/W and PE as drawn; some crossed-out terminal numbers X-Achse 24-27 (X1) and Z 27-29 `?`.
- Note: the drives use **analog ±10 V setpoint + enable + tacho**, which is why the retrofit uses the 7i77 analog outputs.

## Sheet 3.2 (PDF p8): Werkzeugantrieb, C-Achse Optionen (driven tool, C-axis options)

Prev 3.1 / next 4.0. Drawn 15 Mar 1991, rev 28 Jan 1992.
- **Angetriebenes Werkzeug** (driven tool): control card N21 (N23 with C-axis option), power section for 3M6; setpoint `SW+/4.1.6`, `SW-/4.1.6` (from PLC S5 analog out, sheet 4.1) "Sollwert für AG WGZ"; enable via contact **20K1** (20.0.5); terminals 56/14/9/65; power 3L1 3L2 3L3 -> plug **3X1** C1/C3/C5 -> **3M6** 1.2 Nm, 6000/min; tacho **TG** via XS341 / X341; PE27.
- **C-Achse** option: control N22, power section shared with spindle ("Leistungsteil = Spindel"); NC X141 (Servo 2) pins 12, 25, 9, 22 (hand: "Servo 2 X141"), cable 4x0.34 mm², colours gn, ws, br, ge; tacho X341 / `3.1.3/N2`.

## Sheet 4.0 (PDF p9): Steuerspannung (control voltage)

Prev 3.2 / next 4.1.
- **4Q1** motor protection 0.87 A on 1L1-1L3 -> **4G1** 3~ -> DC power supply (24 V, terminals L1 L2 L3, -, PE, +) -> `P24` and `N24`. Connections X2-10 (N24), terminal 1 to earth-conductor disconnect terminal.
- **4X1** "Erdleiter-Trennklemme Phönix GTF76" [PE disconnect terminal], two lamps, terminals 4X1-3, -1, -2, -4.
- **4F1** 6 A MCB -> X2-2 -> **4A1** **Sinumerik System 810T** (terminal 1 = +24 V, 2 = N24, PE x2; PE to `3.0.8/PE 810`, X131 hand, 6 mm²), 16 mm² link.
- **4F2** 10 A MCB -> `P24/4.1.0` "Versorgung Lastteil" (load supply) and X2-3.
- **4A3** I/O: **X2403** ("untere Klemme"), modules: Handrad (handwheel), Erweiterung 64E/32A (extension), Grundmodul 64E/32A (base module 64 in / 32 out). View of terminal strip **X02403**: PE, 2 (-), 1 (+).
- **X02842 Handrad** (handwheel connector): pins 1-4 colours ge, bn, ws, gr; labels +5, 0 V (hand).
- Outputs: `PE/18.0.0`, `N24/4.1.0`, `P24/4.1.0`.

## Sheet 4.1 (PDF p10): Sollwerterzeugung (setpoint generation)

Prev 4.0 / next 5.0. Drawn 12 Mar 1991, 13 Nov 1991.
- **A01** Zentralbaugruppe **SIMATIC S5-100U**: CPU with battery (BAT) and memory (MEM), power terminals L+ (24 V from X2-8), ON (N24, X2-15), PE.
- Three 4-channel digital input modules: inputs **E0.0-E0.3**, **E1.0-E1.3**, **E2.0-E2.3** (each with LED indicator, 1 = +, 2 = - supply pair).
- One analog output module (CH0, CH1): terminals 4/3/9/10 and 8/7/9/5/10 with resistors. Analog output pair to `SW+` (3,4 +, hand "SW") and `SW-` (5,6 -, hand "WS") on `3.2.2/SW+`, `SW-` (setpoint for driven tool).
- Outputs: `P24/5.0.0`, `N24/5.0.0`.

## Sheet 5.0 (PDF p11): NOT-AUS (emergency stop)

Prev 4.1 / next 6.0. Drawn 15 Mar 1991, 13 Nov 1991. Bus `P24`, `N24` in from 4.1.9, out to 6.0.0.
- **5A0.0** (hand "5A0.0 A1") **Pilz P-75/PNOZ** safety relay (terminals A1, A2, T11, T12, T22, T33, T34, X1, X2). Contacts: `5A0.0.5` 13-14, `7.0.1` 23-24, `10.1.5` 33-54 `?`. Hand-written labels "13 23 33 5A0.0".
- E-stop pushbuttons, 2 channels each: **5S1.1** "NOTAUS Maschinenbett" (11-12, 21-22; terminals X2-21, X2-22), **5S1** "NOTAUS Panel" (11-12, 21-22; X2-23, X2-24). Hand table "X2 / 5S1": X2-21 = 5S1 pin 11 br, X2-22 = 21 gr, X2-23 = 12 gb, X2-24 = 22 ws.
- Feedback loop contacts: **10K1, 10K2, 10K3, 10K4** (10.0.3 .. 10.0.6, 13-14), **15K3** (15.0.5) in series with start loop; **18K1** (16.1.5?, 43-44) via X2-19/X2-20; plug **18X1** D1/D2.
- Inputs `NA1`, `NA2` from `2.1.4` (bar feeder), X2-17, X2-18; bridge `*`.
- Notes: `*` "Brücke ohne Option Stangenvorschub" [bridge when no bar feeder]; `**` "Brücke ohne Option Revolver" [bridge when no turret]; `***` "Mit Option Revolver Dummy, wenn kein Revolver vorhanden".
- Power contactors: **5K1** ("Ladeschütz", charging contactor) coil A1/A2 via contact `5A0.0.2` 13-14, with diode **5V1**; **5K1.1** coil (X) ; **5K2** ("Netzschütz", mains contactor) coil with diode **5V2**, enabled via **5K1.1** (15-18 delay) and **5K1** 83-84 ("Einschaltverzögerung" = switch-on delay). Contact index lists beneath: 5K1 contacts at 3.0.2 (1-2, 3-4, 5-6), 3.1.2 (53-54), 3.1.5 (63-64), 3.1.7 (73-74), .7 (83-84); 5K2 at 3.0.2 (1-2, 3-4, 5-6), 16.0.6 (53-54).
- Terminal X2-5 (P24), X2-11 (N24 to Pilz A2), X2-12.

## Sheet 6.0 (PDF p12): Steuerung (control)

Prev 5.0 / next 7.0. Drawn 13 Nov 1991. Bus `P24`/`N24` in from 5.0.9, out to 7.0.0 / 9.0.0.
Panel (dashed box, strip X0, terminals X0-1..X0-8, hand-wired to X2):
- **6H1** lamp "Steuerspannung ein" (control voltage on), X0-1/X0-2, X2-4, X2-13.
- **6S1** pushbutton "Kühlmittelpumpe ein" (coolant pump on) -> relay **6K1** (coil A/A2). Contacts of 6K1 at 1.2.4 (13-14, 23-24, 33-34).
- **6S2E** "NC ein" (NC on) 3-4, to **NC 810T** connector X131 pins 1, 2 ("NC-ON").
- **1S1** "Licht" (light) -> relay **6K2** -> contact 1.2.1 (13-14) = machine lamp.
- **6S3** "Späne-Förderband ein" (chip conveyor on) -> relay **6K3** -> contacts 2.1.7 (1-2, 3-4, 5-6).
- X2-6, X2-7, X5-1, X0.0 / X4.1 / X4.0 / X3.0 (X3.1) hand notes: cabinet terminal references.
- **Option 1** "Indexierung Spindel (Elektro III)": **15K5** (15.0.8) -> valve **6Y1** (terminals X5-34, X5-46).
- **Kühlmittel I**: **15K1** (15.0.3) -> valve **6Y2** (X5-35, X5-47).
- **Option 2** "Kühlmittel II Spindelspülung": **15K2** (15.0.4) -> valve **6Y3** (X5-36, X5-48).
- Further contacts shown: **14K1** (14.0.8), **15K4** (2.1.3), X5-10, `N24 X5/14.0.1`.
- Hand table "5S1": 11 br, 12 gb, 21 gn, 22 ws.

## Sheet 7.0 (PDF p13): Belegung Eingänge 0.0-0.3 (PLC inputs E0.0 to E0.3)

Prev 6.0 / next 8.0. Drawn 14 Mar 1991, 13 Nov 1991. Input module via connector X3.0 (pins B0.0-B0.3) / X002 404.
| Input | PLC terminal | Function | Source |
|-|-|-|-|
| **E0.0** | X3.0 B0.0 | NOT-AUS (emergency stop OK) | contact `5A0.0` 23-24 (5.0.2) from Pilz relay |
| **E0.1** | X3.0 B0.1 | NC-START / Zyklus (cycle start) | **7S1.0E** panel button (X0-2, X2-25 -> X50.0-22, XL0.0 B2.5), also **7S1.1E** (Maschinenbett, X5-11) |
| **E0.2** | X3.0 B0.2 | Spannen / Entspannen (clamp/unclamp) | **7S2.0E** panel button (X2-26, XL0.0 B2.6), **7S2.1E** (Maschinenbett), **7S2.2** Fusstaster (foot switch, optional, X5-1/X5-12) |
| **E0.3** | X3.0 B0.3 | Spannen innen/aussen (clamp inside/outside) | **7S3E** "Pneumatik" switch (X5-2, X5-13) |
- Supply: `P24`, `P24P`, `P24X5` (to 8.0.0 / 8.1.0), "N24". Hand notes "B1.0 / B2.7 X3", terminals 6 and 14.
- Terminals + and - for sensor supply at X3.0 right end.

## Sheet 8.0 (PDF p14): Belegung Eingänge 0.4-0.7 (PLC inputs E0.4 to E0.7)

Prev 7.0 / next 8.1. Drawn 15 Mar 1991, 13 Nov 1991. Connector X3.0 B0.4-B0.7 / X02 404.
| Input | PLC terminal | Function | Source |
|-|-|-|-|
| **E0.4** | X3.0 B0.4 | Störung quittieren (acknowledge fault) | **8S1E** panel button (X50.0-24 -> XL0.0 B2.7) |
| **E0.5** | X3.0 B0.5 | EDIT | **8S2** panel switch (X-27 -> B3.2) |
| **E0.6** | X3.0 B0.6 | Sicherungsfall (protection tripped) | series chain of auxiliary contacts: **1Q2** (1.2.4), **2Q1** (2.1.6), **2Q1.1** (2.0.7), **18Q1** (18.0.2), **1F1** (1.1.6), **2F2** (2.0.4), **2F3** (2.0.1), **2F4** (2.1.1), **18F1** (18.1.1), via X2-3 |
| **E0.7** | X3.0 B0.7 | Antriebe BTB (drives ready) | `E07` from sheet 3.0.7 = SIMODRIVE terminal 73.2 (hand: X3.0 B0.7); X2-4 links "K1.72 Regler G0" (terminal 72 = `X24`) and "K1.73.2 Regler G0" |
- Bus: `P24/8.1.0`, `P24P/8.1.0`.

## Sheet 8.1 (PDF p15): Eingänge E1.0-E1.2 (title says E1.0-E1.2, four inputs drawn)

Prev 8.0 / next 9.0. Drawn 13 Mar 1991, 13 Nov 1991. Connector X3.0 B1.0-B1.3 / X02 404. Bus `P24`, `P24X5`, `P24P`.
| Input | PLC terminal | Function | Source |
|-|-|-|-|
| **E1.0** | X3.0 B1.0 | +24 V Betriebsspannung (operating voltage present) | X2-6 (hand "X3.0 +") |
| **E1.1** | X3.0 B1.1 | Luftdruck (air pressure OK) | **8S3** pressure switch (P) via X5-2, X5-14 |
| **E1.2** | X3.0 B1.2 | Schutztürüberbrückung (guard door bypass) | **8S4** key switch "Schlüsselschalter Schutztürüberbrückung" (panel, X50.0-26, XL0.0 B3.1), X2-28 |
| **E1.3** | X3.0 B1.3 | Sicherheitsschalter Schutztüre (guard door safety switch) | **8S5** door switch, X5-2, X5-16. Hand note: "ab 1.93 Wot Flos 8F1" `?` (from Jan 1993) |

## Sheet 9.0 (PDF p16): Eingänge E1.3-1.7

Prev 8.1 / next 10.0. Drawn 14 Mar 1991. Bus `P24` in from 8.1.9, `N24` from 6.0.8.
- **Option 13** Stückzähler (part counter): **9A1** counter, coil 1/2 fed through **13K3** (13.0.3, 11-14) from X2-7 and N24 at X2-14; contact 24/21 -> **E1.4** (X3.0 B1.4) "Stückzahl erreicht" (count reached).
- **E1.5**, **E1.6**: RESERVE (spare). (E1.7 is on the next sheet.)

## Sheet 10.0 (PDF p17): Eingangsbyte 02 (E1.7, E2.0 to E2.7)

Prev 9.0 / next 11.0. Drawn 14 Mar 1991. Connector X3.0 B1.7-B2.7 / X02 404. All switches are NC contacts (1-2) on `P24X5`.
| Input | PLC terminal | Function | Switch / terminals |
|-|-|-|-|
| **E1.7** | B1.7 | Referenzpunkt X (RED = reference point X, reduce-speed switch) | **S24.1** X5-3 -> X5-17 |
| **E2.0** | B2.0 | Referenzpunkt Z | **S25.1** X5-3 -> X5-18 |
| **E2.1** | B2.1 | Notendschalter +X (emergency end limit +X) | **S21** (term. 3 -> 19), drives relay **10K1** |
| **E2.2** | B2.2 | Notendschalter -X | **S20** (3 -> 20), relay **10K2** |
| **E2.3** | B2.3 | Notendschalter +Z | **S23** and **S23.1** in series ("Reitstock" tailstock end switch, X5-21 / 22), relay **10K3** |
| **E2.4** | B2.4 | Notendschalter -Z | **S22** (3 -> 23), relay **10K4** |
| **E2.5** | B2.5 | Stangenende (bar end) | `2X4: B3 Stangenende` = `2.1.4/E25`, X-24 |
| **E2.6** | B2.6 | Stangenvorschub Automatik | `2X4: C4 Stangenvorschub` = `2.1.4/E26`, X-25 |
| **E2.7** | B2.7 | +24 V (sense) | X2-6 (hand "X3.0 +") |
- Relays 10K1..10K4 (coils A1/A2 to N24, X2-13) have contacts 13-14 in the E-stop loop (sheet 5.0, ref 5.0.2).
- Note: each end switch is wired to **both** a PLC input and an e-stop relay: hitting a hard end limit trips the safety circuit.

## Sheet 11.0 (PDF p18): Eingangsbyte 03 (E3.0 to E3.7)

Prev 10.0 / next 12.0. Drawn 14 Mar 1991. Connector X3.0 B3.0-B3.7 / X02 404. Bus `P24X5`, `P24P` from 10.0.8 / 8.1.8.
| Input | PLC terminal | Function | Source |
|-|-|-|-|
| **E3.0** | B3.0 | Motor Übertemperatur (motor overtemperature) | `E30` from sheet 3.0.7 (SIMODRIVE terminal 5, hand "X3.0 B3.0") |
| **E3.1** | B3.1 | NOTAUS von Revolver (turret e-stop; unused, no turret) | `E31/18.1.2`, bridge `*` without turret |
| **E3.2** | B3.2 | Revolver Freigabe (turret enable) | `E32/18.1.2`, bridge `*` without turret |
| **E3.3** | B3.3 | Revolver manuell (turret manual) | **11S1E** panel button (X50.0-25, XL0.0 B3.0) |
| **E3.4** | B3.4 | RM-M15 Reitstock vorn (tailstock forward, option) | **11S2** pushbutton, X5-5 / X5-26 |
| **E3.5** | B3.5 | RM-M16 Reitstock hinten (tailstock back, option) | **11S3**, X5-5 / X5-27 |
| **E3.6** | B3.6 | RM-M20/21 Spindelindexierung (option) | **11S4**, X5-5 / X5-28 |
| **E3.7** | B3.7 | RM-M74 (option) | **11S5**, X5-5 / X5-29 |
- Note `*`: "Brücken ohne Option Revolver" [bridges when no turret].
- "RM" = Rückmeldung (feedback) for the named M-code. M15/M16 = tailstock forward/back, as in the options list on the cover.

## Sheet 12.0 (PDF p19): Eingangsbyte 04 (E4.0 to E4.7)

Prev 11.0 / next 12.1. Drawn 14 Mar 1991. Connector X3.1 B0.0-B0.7 / X02 405. Bus `P24X5` from 11.0.8.
All eight inputs are return messages (RM = Rückmeldung) of Elektro III (option 8) M-codes; no devices drawn, only terminals:
| Input | PLC terminal | Function |
|-|-|-|
| E4.0 | X3.1 B0.0 | RM M77 |
| E4.1 | X3.1 B0.1 | RM M78 |
| E4.2 | X3.1 B0.2 | RM M79 |
| E4.3 | X3.1 B0.3 | RM M80 |
| E4.4 | X3.1 B0.4 | RM M87 |
| E4.5 | X3.1 B0.5 | RM M88 |
| E4.6 | X3.1 B0.6 | RM M89 |
| E4.7 | X3.1 B0.7 | RM M90 |

## Sheet 12.1 (PDF p20): Eingangsbyte 05 (E5.0 to E5.7)

Prev 12.0 / next 13.0. Drawn 13 Mar 1991. Connector X3.1 B1.0-B1.7 / X02 405. Bus `P24`, `N24` from 10.0.8.
- **Vorschub-Korrektur Wahlschalter Code** (feed override selector switch, BCD-like code): switch **12B1.0**, common C to P24 (wire gr), contacts 1, 2, 4, 8, 16 (wires ws, br, ge, bl, gn) -> inputs
  | Input | PLC terminal | Code weight / wire |
  |-|-|-|
  | E5.0 | X3.1 B1.0 | A = 1 (ws) |
  | E5.1 | X3.1 B1.1 | B = 2 (br) |
  | E5.2 | X3.1 B1.2 | C = 4 (ge) |
  | E5.3 | X3.1 B1.3 | D = 8 (bl) |
  | E5.4 | X3.1 B1.4 | E = 16 (gn) |
  | E5.5, E5.6, E5.7 | B1.5-B1.7 | RESERVE |
- Terminals `+` / `-` (X2-6 / 14, hand) for supply.
- Relevant for LinuxCNC: a 5-bit (32 position) Gray/binary-coded feed override rotary switch exists on the panel. Could be read via 7i77 inputs for feed override (not yet wired).

## Sheet 13.0 (PDF p21): Ausgangsbyte 00 (outputs A0.0 to A0.7)

Prev 12.1 / next 14.0. Drawn 14 Mar 1991. Output module X02 402 / connector X4.0 B0.0-B0.7. Bus `P24`, `N24`, `N24P`.
| Output | PLC terminal | Function | Load |
|-|-|-|-|
| **A0.0** | X4.0 B0.0 | Zyklus Stop (cycle stop lamp) | **13H1** panel lamp (XL0.0 B0.1, X50.0-2) |
| **A0.1** | X4.0 B0.1 | Zyklus Start (cycle start lamp) | **13H2** panel lamp |
| **A0.2** | X4.0 B0.2 | Zählimpuls für Stückzahlen (part count pulse) | relay **13K3** (option 13); contact at 9.0.2 (11-14) |
| **A0.3** | X4.0 B0.3 | RESERVE | (none) |
| **A0.4** | X4.0 B0.4 | **Gespannt** (clamped indicator) | **13H5** panel lamp (XL0.0 B0.2, X50.0-3), also relay **13K4** (hand, X2-16) |
| **A0.5** | X4.0 B0.5 | Elektro III M81-91 (option 8) | relay **13K0** (contacts 2.0.6: 13-14, 33-34, 43-44) |
| **A0.6** | X4.0 B0.6 | Elektro I M70-71 (option 3) | relay **13K1** (contacts 2.0.2: 11-14, 2.0.3: 21-22) |
| **A0.7** | X4.0 B0.7 | Elektro II M72-73 (option 4) | relay **13K2** (contact 2.0.4: 13-14) |
- Module supply: `+`, `-` at X4.0, hand X2-6 / X2-14.
- Lamp return `N24P` to `15.0.1`.

## Sheet 14.0 (PDF p22): Ausgänge A1.0 to A1.6

Prev 13.0 / next 15.0. Drawn 13 Nov 1991. Output module X02 402 / connector X4.0 B1.0-B1.6. Bus `P24` from 13.0.9, `N24X5` (valve supply return) from 6.0.8, `N24`.
Valve solenoids have quench diodes in the valve plug (`*` "Löschdioden im Ventilstecker"). **Option 9 "Luft 1-4"** (air outputs).
| Output | PLC terminal | Function | Load / terminals |
|-|-|-|-|
| **A1.0** | X4.0 B1.0 | **Spannen vor M68** (clamp forward) | valve **14Y1**, X5-37 / X5-49 |
| **A1.1** | X4.0 B1.1 | **Spannen zurück M69** (clamp back) | valve **14Y2**, X5-38 / X5-50 |
| **A1.2** | X4.0 B1.2 | Luft 1, M77-87 | valve **14Y3**, X5-39 / X5-51 |
| **A1.3** | X4.0 B1.3 | Luft 2, M78-88 | valve **14Y4**, X5-40 / X5-52 |
| **A1.4** | X4.0 B1.4 | Luft 3, M79-89 | valve **14Y5**, X5-41 / X5-53 |
| **A1.5** | X4.0 B1.5 | Luft 4, M89-90 `?` (M80-90 expected) | valve **14Y6**, X5-42 / X5-54 |
| **A1.6** | X4.0 B1.6 | Schmierimpuls M57 (lube pulse) | relay **14K1** (A1/A2, N24 at X2-13), contact `14K1.7` 13-14 from X2-8 -> X5-43 -> **14Y7** (lube pump?) X5-55 |
- Note: the clamping (collet) uses **two** valves, 14Y1 for clamp forward (M68) and 14Y2 for clamp back (M69), i.e. a double-solenoid (5/3 or 5/2) arrangement, plus input E3.x/ E2.x feedback `Gespannt` (A0.4 lamp).
  This contradicts the single-solenoid assumption made in `config/spinner-sb/io.hal` for the collet latch.

## Sheet 15.0 (PDF p23): Ausgänge A1.7 to A2.5

Prev 14.0 / next 16.0. Drawn 13 Nov 1991. Output module X02 402 / connector X4.0 B1.7-B2.5. Bus `P24`, `N24`, `N24X5`, `N24P`. Quench diodes in valve plugs (`*`).
| Output | PLC terminal | Function | Load / terminals |
|-|-|-|-|
| **A1.7** | X4.0 B1.7 | **Reitstock vor M15** (tailstock forward), option 6 | valve **15Y1**, X5-44 / X5-56 |
| **A2.0** | X4.0 B2.0 | **Reitstock zurück M16** (tailstock back), option 6 | valve **15Y2**, X5-45 / X5-57 |
| **A2.1** | X4.0 B2.1 | Kühlmittel I M07-27 (coolant I) | relay **15K1** (contact 6.0.7, 13-14) |
| **A2.2** | X4.0 B2.2 | Kühlmittel II M08-28 (option 2) | relay **15K2** (contact 6.0.8) |
| **A2.3** | X4.0 B2.3 | Achsen freifahren (retract axes) | relay **15K3** (contact 5.0.3) |
| **A2.4** | X4.0 B2.4 | Stangenvorschub ein (bar feeder on, option 5) | relay **15K4** (contact 2.1.4) + lamp **15H1** (X2-29, XL0.0 B0.6, X50.0-7) |
| **A2.5** | X4.0 B2.5 | Spindelindexierung M19 (option 1) | relay **15K5** (contacts 6.0.6 11-14, 3.1.2 21-22) |
- **The tailstock is a two-valve (forward/back) pneumatic cylinder, like the clamp (14Y1/14Y2).**

## Sheet 16.0 (PDF p24): Meldungen (signals)

Prev 15.0 / next 17.0. Drawn 14 Mar 1991. Output module X02 402 / connector X4.0 B2.6, B2.7.
| Output | PLC terminal | Function | Load |
|-|-|-|-|
| **A2.6** | X4.0 B2.6 | Automatik Betrieb (automatic mode, option) | relay **16K1** (contact `16K1.1` 13-14, ref 2.13-14) |
| **A2.7** | X4.0 B2.7 | Störung (fault) | panel lamp **16H1** (XL0.0 B0.3, X50.0-4) |
- **16H2** "Antriebe ein" (drives on): fed from **5K2** 53-54 contact (5.0.7, hand 73/74) via X2-5, lamp at XL0.0 B0.4 / X50.0-5.
- **16H3** "Antriebe aus Störung" (drives off, fault): fed from drive terminal `163` (sheet 3.0.7, "73.1 Regler G0" pulse-enable), XL0.0 B0.5 / X50.0-6.
- Return `N24P`.

## Sheet 17.0 (PDF p25): Ausgangsbyte 03 (outputs A3.0 to A3.7)

Prev 16.0 / next 18.0. Drawn 15 Mar 1991. Output module X02 402 / connector X4.0 B3.0-B3.7. Bus `P24X2` (to 18.1.0), `N24P` from 16.0.9.
| Output | PLC terminal | Function | Destination |
|-|-|-|-|
| A3.0 | X4.0 B3.0 | Wertigkeit 1 (code bit 1) | -> sheet 18.1.6 `A30` (turret position code) |
| A3.1 | X4.0 B3.1 | Wertigkeit 2 | -> `A31` |
| A3.2 | X4.0 B3.2 | Wertigkeit 4 | -> `A32` |
| A3.3 | X4.0 B3.3 | Wertigkeit 8 | -> `A33` |
| A3.4 | X4.0 B3.4 | Rechtslauf (turret clockwise) | -> `A34`; also **18S1E** "Störung quittieren" 1-2 / 3-4 contact on `P24X2` |
| A3.5 | X4.0 B3.5 | Linkslauf (turret counter-clockwise) | -> `A35` |
| A3.6 | X4.0 B3.6 | Rev. manu. schwenken (turret manual swing) | -> `A36`; **18S2E** "Manuell" 1-2 |
| A3.7 | X4.0 B3.7 | Sicherheitstür offen (guard door open lamp) | panel lamp **17H1** (XL0.0 B0.7, X50.0-8) |
- The A3.0-A3.6 outputs exist for the tool turret (Revolver) option. This machine has no turret, so they are unused (sheets 5.0 and 11.0 say bridge without turret).

## Sheet 18.2 (PDF p26): Sauter turret control overview (different drawing format). NO TURRET ON THIS MACHINE

Different title block: "SB - Drehautomat, Typ: Sinumerik System 810T", "Zusammenfassung Übersicht 'Sauter' Werkzeugrevolver Ansteuerung", **Blatt 18.2**. Drawn 10.10.91 (Seebacher), cross-references changed 14.10.91 and 21.02.92 (Hagn). Grid A-F x 1-8.
Contents (summary only; this machine has no turret):
- Turret motor **M1** (3~, with thermistor) on contactors **18K1** (main), **18K2** (clockwise), **18K3** (counter-clockwise); RC unit **Z1**; protection **18Q1** 1.6 A, **18F1**.
- Interface unit **18A2** "INT69V" and **18A1** "Sauter Werkzeugrevolver Steuereinheit" (EK400-V0-00 8-fold, W0-00 12-fold).
- Pre-indexing magnet **Y1** via **18K4** (coupler), motor stop via **18K5**, angle encoder "Winkelpositionsgeber" with outputs bits 1/2/4/8, Strobe, Parity-check (plug A1-A8, B1-B7, C1/C3/C5, wire numbers 1 to 16).
- PLC lines: inputs from E0.3 area (`see sheet 17.0`), outputs `A3.0`-`A3.6`, enable `07`, NOT-AUS message `D3`, `D8`, `D6`; "Blindstecker für Betrieb ohne Werkzeugrevolver" (dummy plug for operation without turret) 18X1 D1/D2, D3/D5/D6/D8.
- Hand-annotated terminals X2-9, X2-13, X2-31.

## Sheet 18.0 (PDF p27): Werkzeugrevolver (turret drive), option 7. NO TURRET ON THIS MACHINE

Prev 17.0 / next 18.1. Drawn 14 Mar 1991. Turret motor circuit: **18Q1** 1.6 A motor protection (aux 8.0.5) -> **18K1** (18.1.5) main contactor -> **18K2** (18.1.6, forward) and **18K3** (18.1.7, reverse) reversing pair, RC suppressor **18RC1** -> plug **18X1** C1/C3/C5 (X18.1 1/2/3) -> **M1** 3~ turret motor with thermistor (a/b -> 18X1 B4/B5 -> `T1`, `T2` to 18.1.0). PE via 18X1 PE.

## Sheet 18.1 (PDF p28): Werkzeugrevolver Ansteuerung 2 (turret control 2). NO TURRET ON THIS MACHINE

Prev 18.0 / next 18.2. Drawn 15 Mar 1991.
- Motor full protection (Motorvollschutz) **18A2**; **18F1** 4 A MCB (aux 8.0.5); dummy plug note `*`: "Blindstecker zum Betrieb ohne Revolver" (D6, D8, D3/D4).
- Turret control unit **18A1**, inputs `A30..A36` from sheet 17.0 (bits 2^0..2^3 "2 exp. 0..3", "rechts", "links", "manuell"), enable `E30` (turret enable from `5A0.0` 33-34), outputs `01..07`; feedback to PLC `E31/11.0.2`, `E32/11.0.3`.
- Relays: **18K1** (Freigabe von Revolver / enable, via **18A2** contact), **18K2** (Antriebsmotor vorwärts), **18K3** (zurück), **18K4** (Vorindexiermagnet, coupler), **18K5** (Motorschnellstop). Pre-index magnet **Y1** with diode **18V1** (X18.1 6/7).
- This machine has no turret (dummy plug / bridges per sheets 5.0, 11.0 apply).

## Sheet 18.2 (PDF p29): Werkzeugrevolver Position (turret position). NO TURRET ON THIS MACHINE

Prev 18.1 / next 19.0. Drawn 14 Mar 1991. Note: there are two sheets numbered 18.2 in the file (this one and the inserted overview at PDF p26).
- **S1** Winkelpositionsgeber (angle encoder) 4 bits + strobe + parity check -> `E04.00..05` (X18.1 A1-A7), wires ws, ge, gn, vio, sw.
- **S7** pre-index sensor ("Vorindexer", A8, `06`), **S8** interlock ("Verriegelung", A10, `07`; "entfällt ab 7/91" = dropped from July 1991).
- Control unit **18A1**: old (up to 7/91) EK400-R0-00 12-fold, G0-00 8-fold; new (from 7/91) EK400-V0-00 12-fold, W0-00 8-fold.
- Supplies `A02`, `N24`.

## Sheet 19.0 (PDF p30): Ausgänge Byte 04 (AGWG2), BCD helper-function output

Prev 18.2 / next 20.0. Drawn 13 Mar 1991. Output module X02 402 / connector X4.1 B0.0-B0.7. "Ausgabe Hilfsfunktionen NC-PLC, H-Wort (nur im Kanal 1)" [auxiliary function output NC to PLC, H word].
| Output | Connector | Value | Goes to (AG 100 inputs) |
|-|-|-|-|
| A4.0 | X4.1 B0.0 | BCD lower byte 1 | terminal 4, E0.0 |
| A4.1 | X4.1 B0.1 | BCD lower byte 2 | 6, E0.1 |
| A4.2 | X4.1 B0.2 | BCD lower byte 4 | 8, E0.2 |
| A4.3 | X4.1 B0.3 | BCD lower byte 8 | 10, E0.3 |
| A4.4 | X4.1 B0.4 | BCD higher byte 10 | 4, E1.0 |
| A4.5 | X4.1 B0.5 | BCD higher byte 20 | 6, E1.2 |
| A4.6 | X4.1 B0.6 | BCD higher byte 40 | 8, E1.3 |
| A4.7 | X4.1 B0.7 | (BCD 80? unlabelled) | 10, E1.3 `?` |
- Two blocks "AG 100 Eingänge" (SIMATIC S5-100 inputs): the NC (Sinumerik 810T) passes M-code numbers to the PLC as two BCD digits (units and tens).

## Sheet 20.0 (PDF p31): Ausgänge Byte 05 (AGWG2)

Prev 19.0 / next 21. Drawn 15 Mar 1991. Output module X02 / connector X4.1 B1.0-B1.7. Driven-tool (AG WGZ = angetriebenes Werkzeug) interface, see sheet 3.2.
| Output | Connector | Function | Goes to |
|-|-|-|-|
| A5.0 | X4.1 B1.0 | Änderung Lower-Byte (change, lower byte) | AG 100 input terminal 4, E2.0 |
| A5.1 | X4.1 B1.1 | Änderung Higher-Byte | terminal 6, E2.1 |
| A5.2 | X4.1 B1.2 | AG WGZ Rechtslauf **M23** (driven tool clockwise) | terminal 8, E2.2 |
| A5.3 | X4.1 B1.3 | AG WGZ Linkslauf **M24** (counter-clockwise) | terminal 10, E2.3 |
| A5.4 | X4.1 B1.4 | Freigabe für AG WGZ (enable) | relay **20K1** (contact 3.2.2 13-14); "M25 AG WGZ. STOP" |
| A5.5-A5.7 | B1.5-B1.7 | unused | |

## Sheet 21 / Blatt 21 (PDF p32): Terminal strip X0 (panel)

Table format: Seite/Pfad (sheet path), Klemmennummer, Anschluss/Zielbezeichnung both sides, Funktionstexte. X0 is the operator-panel strip. Read from a 2x zoom; `?` = uncertain.
| Terminal | Side A (device pin) | Side B (device pin) | Sheet | Function text |
|-|-|-|-|-|
| 1 | 6H1 X2 | X2-13 | 6.0.1 | Steuerspannung ein |
| 1 | X2-13 | 13H1 X2 | 13.0.2 | Zyklus Stop |
| 2 | 6H1 X1 | X2-4 | 6.0.1 | Steuerspannung ein |
| 2 | 7S1.0 pin 3 | X2-4 | 7.0.3 | NC-Start Zyklus |
| 3 | 6S2 pin 4 | (1) | 6.0.3 | Kühlmittelpumpe ein |
| 4 | 6S2 pin 3 | (2) | 6.0.3 | Kühlmittelpumpe ein |
| 5 | 6S1 pin 3 | X2-4 | 6.0.2 | Kühlmittelpumpe ein |
| 6 | 6S1 pin 4 | 6K1 A | 6.0.2 | Kühlmittelpumpe ein |
| 7 | 1S1 pin 3 | X0-5 | 6.0.3 | Licht |
| 8 | 1S1 pin 4 | 6K2 A | 6.0.3 | Licht |
| N | | X1-N | 1.1.2 | Einspeisung |
| 11 | 6S3 pin 3 | X0-7 | 6.0.4 | Späne-Förderband ein |
| 12 | 6S3 pin 4 | 6K3 A | 6.0.4 | Späne-Förderband ein |
| L1 / L2 / L3 | | 1F0 | 1.1.1 | Einspeisung |
| PE | | X1 PE | 1.1.2 | Einspeisung |

## Sheet 22 / Blatt 22 (PDF p33): Terminal strip X1 (380/220 V, motors, PE)

Read from 2x zoom. Terminals 1-3 etc. are in strip order. "Bridge" = terminals shown linked by a jumper (dots) in the table.
| Terminal | Field side (device pin) | Cabinet side (device pin) | Sheet | Function |
|-|-|-|-|-|
| 1, 2, 3, PE | 1M1 U / V / W / PE | 6K1 14 / 24 / 34, X1 PE | 1.2.4-1.2.5 | Kühlmittel (coolant pump) |
| 4 (x3 bridged) | X5-62 | 1F1 pin 1; 1P1 | 1.1.6-1.1.8 | Wärmetauscher, Betriebsstundenzähler |
| 5 | X5-61 | X1-N | 1.1.6 | Wärmetauscher |
| PE | X5 PE | X0 PE | 1.1.7 | Wärmetauscher |
| 5 (N) | | X1-5 | 1.1.7 | Wärmetauscher |
| 6 | 1H1 | 6K2 14 | 1.2.1 | Maschinenbeleuchtung |
| 7 | 1H1 | X1-N | 1.2.1 | Maschinenbeleuchtung |
| PE | | X1 PE | 1.2.1 | Maschinenbeleuchtung |
| 8, 9, PE | 1X1 | 2F1 pin 1, X1-7, X1 PE | 1.2.2-1.2.3 | Schukosteckdose Panel |
| N | X0 N, 1P1 | X1-5 | 1.1.2 / 1.1.8 | Einspeisung, Betriebsstundenzähler |
| 10, 11, PE | | 2F3 pin 1, X1-9, X1 PE | 2.0.1 | Versorgung Elektro I HF-Spindel |
| 12, 13, 14, 15, PE | 2X1 pin 1, 2, 3, 4, PE | 13K1 14, 11, 21, 22; X1 PE | 2.0.2-2.0.3 | Start-Stop (Elektro I) |
| 16, 17, PE | 2X2 A3, C2, PE | 13K2 14, X1-11, X1 PE | 2.0.4-2.0.5 | Elektro II |
| 18, 19, PE | 2A1 | 2F4 pin 1, X1-17, X1 PE31 | 2.1.1 | Mess-System |
| 20, 21, 22 | 2X4 A1 / A2 / A3 | 2Q1 pin 2 / 4 / 6 | 2.1.5 | Mess-System (bar feeder motor) |
| 24, 25, 26 | 3M2 U / V / W | names 1L1 / 1L2 / 1L3 | 3.1.4 | X-Achse |
| 27, 28, 29 | 3M3 U / V / W | names 2L1 / 2L2 / 2L3 | 3.1.6-3.1.7 | Z-Achse |
| PE | | X1 PE | 1.1.8 | Wärmetauscher |
| PE27 | 3M2 PE, 3X1 PE | PE, name 55 | 3.1.5, 3.2.2 | X-Achse, angetriebenes Werkzeug |
| PE31 | 2X3 PE, 2X4 PE, 3M3 PE | X1 PE | 2.0.6, 2.1.6, 3.1.7 | Elektro III, Mess-System, Z-Achse |
| PE32, PE33, PE37 (bridged) | 4G1 PE, 4X1-2, 4A1 PE | X1 PE27 | 4.0.2, 4.0.6 | control voltage PE |
| PE36 or PE38 `?` | 3M1 PE | PE | 3.1.2 | Spindel |
| PE39 (x2 bridged) | 2X5 PE | PE | 3.0.4 | (chip conveyor) |

## Sheet 23 / Blatt 23 (PDF p34): Terminal strip X2 (24 VDC control, I/O wiring)

Read from 2x zoom. Pairs of rows with the same terminal number are two wires on that terminal. Bridged groups are noted.
| Terminal | Side A (device pin) | Side B (device pin) | Sheet | Function |
|-|-|-|-|-|
| 1 | 4G1 + | 4X1-3 / 4F1 pin 2 | 4.0.2-4.0.3 | 24 V PSU + |
| 2 | 4A1 pin 1 (via 4F1 pin 1) | 4A3 pin 1 | 4.0.6-4.0.7 | Sinumerik supply |
| 3 | X2-8 (jumper) | | 4.0.6 | |
| 4 (bridged x5) | 5A0.0 A1 | X2-8 | 5.0.1 | Notaus Schaltgerät |
| 4 | X0-2 | X2-5 | 6.0.1 | Steuerspannung ein |
| 4 | X0-2 | 5A0.0 pin 23 | 7.0.3 | NC-Start Zyklus |
| 4 | 1Q2 pin 13 | X2-12 | 8.0.5 | Sicherungsfall |
| 4 | drive terminal 72 | | 8.0.7 | Antriebe BTB |
| 5 | X3.0 B1.0 | | 8.1.1 | +24 V Betriebsspannung |
| 5 | 15K5 pin 11 | X0-11 | 6.0.6 | Indexierung Spindel (Elektro III) |
| 5 | 5K1.1 pin 15 | 5A0.0 pin 13 | 5.0.7 | Netzschütz |
| 6 | 15K4 pin 13 | X5-4 | 2.1.4 | Mess-System |
| 6 | X3.0 B2.7 | 9A1 pin 20 | 10.0.8 | +24 V |
| 6 | X2-8 | 5K2 pin 53 | 16.0.6 | Antriebe ein |
| 7 | X2-5 | 13K3 pin 11 | 9.0.2 | |
| 7 | 12B1.0 C | X3.1 + | 12.1.8 | Reserve |
| 8 | X3.0 + | | 7.0.8 | Spannen innen/aussen |
| 8 | (1) | X2-3 | 4.1.1 | |
| 8 | X4.0 + | 14K1 pin 13 | 14.0.8 | Schmierimpuls M57 |
| 10 (bridged x6) | 2X4 B4 | | 2.1.4 | Mess-System |
| 10 | | 4G1 - | 4.0.2 | 24 V PSU - (N24) |
| 10 | 4X1-4, 4A1 pin 2, 4A3 pin 2 | | 4.0.3-4.0.8 | |
| 11 | X2-15 | 5A0.0 A2 | 5.0.1 | Notaus Schaltgerät |
| 12 | X3.0 - | X2-9 | 7.0.8 | Spannen innen/aussen |
| 13 | X4.0 - | X0-1 | 13.0.2 | Zyklus Stop |
| 13 | X0-1 | 5K2 A2 | 5.0.1 | Steuerspannung ein |
| 14 | 6K3 A2 | 9A1 pin 2 | 9.0.2 | |
| 15 (N) | X2-10, X2-11 | A01 N, 2 | 4.1.1 | |
| 15 | 10K4 A2 | X3.1 - | 12.1.8 | Reserve |
| 16 | X5-6 | X2-13 | 6.0.2 | Steuerspannung ein |
| 17 | 2X4 C2 | 5A0.0 T11 | 5.0.1 | Notaus |
| 18 | 2X4 C3 | 10K1 pin 13 | 5.0.1 | Notaus |
| 19 | 15K3 pin 14 | 18K1 pin 43 | 5.0.3 | Notaus |
| 20 | 18X1 D1 | 18K1 pin 44 | 5.0.3 | Notaus |
| 21 | 5S1 pin 11 | 5S1.1 pin 12 | 5.0.3 | Notaus |
| 22 | 5S1 pin 21 | 5S1.1 pin 22 | 5.0.3 | Notaus |
| 23 | 5A0.0 T12 | 5S1 pin 12 | 5.0.3 | Notaus |
| 24 | 5A0.0 T22 | 5S1 pin 22 | 5.0.3 | Notaus |
| 25 | X3.0 B0.1 | XL0.0 B2.5 | 7.0.3 | NC-Start Zyklus (E0.1) |
| 26 | X3.0 B0.2 | XL0.0 B2.6 | 7.0.4 | Spannen/Entspannen (E0.2) |
| 28 | X3.0 B1.2 | XL0.0 B3.1 | 8.1.5 | Schutztürüberbrückung (E1.2) |
| 29 | XL0.0 B0.6 | 15K4 A1 | 15.0.7 | Stangenvorschub ein |
| 31 | 18A2 L1+ | | 18.1.1 | Motorvollschutz |
| 32 | 18X1 D4 | | 18.1.1 | Motorvollschutz |
(Terminals 9, 27, 30 appear unused in the table.)

## Blatt 24 (PDF p35): Aufbauzeichnung Schaltschrank Siemens SB (cabinet layout)

Different title block: "Aufbauzeichnung, Schaltschrank Siemens SB", Typ Sinumerik System 810T, drawn 17.10.90 (Krauss/Hagn), changed 06.02.91. Layout (3 panels, grid A-F x 1-8):
- Left panel (front mounting): **4A1** Sinumerik 810T (top left); X6 terminal option, **H1** hours counter; **X3** Eingang / **X4** Ausgang I/O module connectors with **4A2** Ein-Ausgabe-Modul; **5A0.0** Pilz, **18A1/18A2** turret control; relay row 13K1, 15K5, 18K4, 18K5; **X0** Panel strip with breakers 3F1, 1F1, 1F2, 2F1, 2F3, 4F1, 4F2, 1Q2, 4Q1, 18Q1; **1S2** switch; **X0.0** panel terminal converter, contactors **5K1, 5K2, 6K1, 18K1, 18K2, 18K3**, main fuse block **1F0**; **X2** (24 V) and **X1** (380/220 V N PE) terminal strips; **3A1** SIMODRIVE 6SC 6101 rack (slots N1 N2 G0 A1-A6; cards N11 N12 N13, N21; V0, C0.1-C0.3); **3T1** transformer, **4G1** 24 V supply.
- Middle panel "Rückseite": **X5 / X5.1** strips, **2Q1 / 2Q1.1 / 13K0** option components, option "25-fach EXE, Fa. Heidenhain" (EXE interpolation box).
- Right panel (2nd mounting level): **R4.1 / R4.2 / R4.3** 22 Ω inrush-current limiting resistors ("Einschaltstrombegrenzung").

## Blatt 24.1 (PDF p36): Aufbauzeichnung, Siemens SB with driven tool

Same layout as Blatt 24 for the version with driven tool (angetriebenes Werkzeug): adds **X4.1** (second output connector), **4A1** 810T, **AG Simatic S5 100U AGW2** (CPU, 3x digital input 4x24 V, analog output 2x10 V +/-), **X3 / X4** I/O connectors moved to the rear panel, relay rows as before. Drawn 17.10.90, changed 06.02.91.

