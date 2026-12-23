# Spinner SB-CNC | Siemens EXE pinout for LinuxCNC (Mesa 7i80 + 7i77)

**Working pinout.** Siemens documents **1 = A, 2 = B, 3 = R** on the internal EXE output connector. The photographed 10-pin header matches the expected location and markings. No continuity readings or scope traces from this machine have been recorded. Standalone power wiring remains unresolved.

## Hardware and orientation

- Machine: Spinner SB-CNC, serial 1962789. Original control: SINUMERIK 810 GA1.
- Carrier: Siemens `6FX1126-8BA00`. Two installed EXE daughterboards marked `570 354 9001.00` convert the linear scales' analog signals to single-ended TTL quadrature and reference pulses.
- Photo `IMG_0893.jpeg`: component side, Siemens label on the right. Locate the horizontal 10-pin row at the lower left, below the SN74LS04N and SN74LS11N. The silkscreen reads 10 on the left and 1 on the right. In `IMG_0892.jpeg` the same row is at the upper left, again with pin 1 on the right. Check the silkscreen if the board or image is rotated.
- The other header, beside the yellow capacitors, is on the analog side. The pin numbers below apply only to the 10-pin EXE output row. The external 15-pin D-sub has a separate pinout.

```text
Component side as photographed in IMG_0893.jpeg

      SN74LS04N            SN74LS11N
    [10][ 9][ 8][ 7][ 6][ 5][ 4][ 3][ 2][ 1]
      ?   ?   ?   ?   ?   M? MON  R   B   A
                                          ^ rightmost pad
```

## EXE output to Mesa 7i77

Each EXE feeds one 7i77 encoder channel. The 7i77 on sserial port 1 provides encoders 3 to 5 on **TB4** (24 pins, three 8-pin plugs). Measured on the machine (2026-12-17): X = encoder 0, Z = encoder 1, spindle = encoder 2, hand wheel = encoder 3. The TB4 terminal numbers below were written for encoders 3 to 5; check them against the 7i77 manual for channels 0 to 2.

| EXE contact | Siemens function | X: enc 3 (TB4) | Z: enc 4 (TB4) |
|---|---|---|---|
| 1 | TTL A, quadrature | 1 QA3 | 9 QA4 |
| 2 | TTL B, quadrature | 4 QB3 | 12 QB4 |
| 3 | TTL R, reference mark | 7 IDX3 | 15 IDX4 |
| 4 | Signal monitoring / fault | Leave open for testing | Leave open for testing |
| 5 | EXE presence selection, shown tied to M in Siemens diagram | Verify before use as ground | Verify before use as ground |
| 6-10 | Functions unresolved | Leave unconnected | Leave unconnected |
| Verified logic 0 V | Common signal reference | 3 GND | 11 GND |

Leave /QA, /QB and /IDX unconnected (X: TB4-2/5/8, Z: TB4-10/13/16). Spindle encoder 5 would use TB4-17 QA5, 20 QB5, 23 IDX5, 19 GND.

**Power:** TB4-6 (enc 3) and TB4-14 (enc 4) are +5 V outputs from the 7i77, short-circuit protected. Leave them disconnected when using the original supply. The 7i77's 5 V section draws about 650 mA before encoder load. Do not feed any EXE pin from the 7i77 until the supply rails, polarity and current requirements for the EXE and scale head are verified. Pin 5 is a selection contact. It is not a confirmed power return.

**Input mode:** The 7i77 defaults to differential on all encoders, so the jumpers **must be changed** for these single-ended TTL signals. With the card upright, set all three jumpers of each used channel to the left-hand position (single ended). The groups sit next to the encoder connectors.

| Encoder | A | B | Z (index) |
|---|---|---|---|
| 3 (X) | W22 | W20 | W18 |
| 4 (Z) | W16 | W14 | W11 |
| 5 (spindle, if single-ended) | W9 | W7 | W3 |

TTL input threshold is about 1.4 to 1.8 V, which suits the EXE TTL outputs. Count rate limit is about 2 MHz with default firmware. Check this against scale speed and interpolation (5x or 10x EXE): peak edge rate = max feed / scale pitch * interpolation * 4.

**HAL side:** these channels are `hm2_7i80.0.encoder.00` (X) and `.01` (Z) in `config/spinner-sb/spinner-sb.hal`. Wire the index to `index-enable` only after the reference pulse is verified. If the EXE reference output is not a clean once-per-rev style index, homing uses the home switch and `HOME_USE_INDEX = NO` (the current setting).

## Spindle encoder (AMI Elektronik 100/3) to 7i77 encoder 5

Label: AMI Elektronik 100/3, 5 V, Fab. Nr. 26222. 1024 PPR (4096 counts/rev). A 5 V supply means TTL-level signals, so it connects directly. Not yet verified: wire colours, whether the outputs are single-ended or differential (complement signals), and its current draw.

| Encoder signal | 7i77 TB4 pin |
|---|---|
| A | 17 QA5 (19 GND shared) |
| B | 20 QB5 |
| Index | 23 IDX5 |
| /A, /B, /Index (if present) | 18 /QA5, 21 /QB5, 24 /IDX5 |
| +5 V supply | 22 (from 7i77), GND 19 |

Unlike the EXEs, this encoder can be powered from the 7i77's +5 V (TB4-22) once its current draw is checked against the roughly 650 mA budget. Jumpers W9/W7/W3: left for single-ended (A, B, index only, leave complements open), right (default) if it has complementary outputs and all six are wired. Mixing modes on one channel is not recommended.

## Spindle encoder via PCB socket X331 (from photos, unverified)

Photo `spindle motor encoder input PCB.HEIC` (taken rotated 180 degrees): the PCB next to the spindle input has **DS26LS32ACN** quad RS-422 differential line receivers (D7, D9, D10, U2). The spindle input stage is therefore differential: it expects A, /A, B, /B, R, /R. The photos cannot show whether the AMI encoder itself drives complementary outputs, so single-ended or differential is still open.

**X331** is an 8-pin female 2.54 mm socket (two blue 4-pin blocks), silkscreen `X331`, pin 1 marked at the end nearest `U2`. Count pins 1 to 4 in the lower block and 5 to 8 in the upper block. Eight pins fit A, /A, B, /B, R, /R, +5 V and 0 V. Which pin carries which signal is **not readable from the photos**.

Find the function of each pin (power off, then drives inhibited):

1. 0 V: continuity from the pin to U2 pin 8 (GND). +5 V: to U2 pin 16 (VCC). Both pin numbers are on the DS26LS32 datasheet (pin 1 is next to the notch).
2. Signal pins: continuity from X331 to U2 inputs. DS26LS32 inputs: 1B=1, 1A=2, 2A=6, 2B=7, 3B=9, 3A=10, 4A=14, 4B=15. Pairs on the same receiver are a signal and its complement (A on pin 2/6/10/14 is the non-inverting input).
3. Which receiver is A, B or R: turn the spindle by hand with the system powered, scope each pair. A and B are ~90 degrees apart, R is a short pulse once per revolution (1024 counts). The leading channel swaps with direction.
4. If an X331 pin has no signal pair for /A, /B or /R (complement missing or tied to a bias network), the encoder is single-ended.

Record the result here once measured:

| X331 pin | Function |
|---|---|
| 1 | |
| 2 | |
| 3 | |
| 4 | |
| 5 | |
| 6 | |
| 7 | |
| 8 | |

**7i77 side** (encoder 5, TB4): A to 17, /A to 18, B to 20, /B to 21, R to 23, /R to 24, GND to 19, +5 V to 22. Differential: leave jumpers W9/W7/W3 at the default right-hand position. Single-ended: connect A, B, R only, jumpers left. Do not connect +5 V from both the PCB and the 7i77 at once: pick one source, and keep the other end of the +5 V line unconnected.

## Verification before commissioning

1. **Power off, EXE disconnected.** Check header pin 5 against SN74LS04N pin 7 (logic GND). Pin 14 of that IC is VCC. Record resistance relative to shorted probe leads. A continuity check identifies a net, not the current rating of a supply path.
2. **Photo-based trace hypotheses.** Check header 1 to SN74LS11N pin 2 and header 2 to SN74LS11N pin 1. These IC pins are gate inputs on the suspected A/B nets. Continuity would support the orientation. Only a waveform test establishes the signals present.
3. **Known original power arrangement, drives inhibited, Mesa disconnected.** With a suitable probe and verified reference, check A and B for TTL square waves about 90° apart during motion. The leading channel should swap on reversal. Check R for a short pulse while crossing a reference mark. Record signal levels and index polarity for each board.
4. **LinuxCNC feedback-only test.** With drives disabled, watch `halcmd show pin hm2_7i80.0.encoder.00.rawcounts` (and `.01`) while moving the slide by hand. Verify which axis changes each counter, count direction, counts per millimetre of physical slide travel and reference repeatability before closing the position loop. Investigate the polarity and interface of the pin 4 fault signal before relying on scale feedback in operation.

## Configuration assumptions to keep open

- Carrier positions X131 and X111 appear to have the two EXEs. X121 appears to be the spindle channel. Trace the cables before assigning axes. The spindle encoder is a separate device.
- Siemens describes nominal 11 µA analog A/B inputs and both 5× and 10× EXE variants. The actual scale pitch, interpolation factor and resulting counts/mm remain unverified. Keep these values configurable. Determine counts/mm from observed count change divided by independently measured travel.
- Preserve the distinction between EXE interpolation and quadrature edge counting. A reference pulse marks a scale position. The machine's homing sequence and offsets still need to be established.

## References

- [Siemens SINUMERIK 850 commissioning manual, 6ZB5 410-0ED01](https://cache.industry.siemens.com/dl/files/877/22111877/att_73549/v1/413_850_Inbetriebnahme-Anweisungen.pdf#page=119), §§8.1.1, 8.1.4 and 8.1.6, printed pages 8-1, 8-4 and 8-6. Covers the 6FX1126-8B carrier family. The diagram identifies the internal signals but does not give a complete standalone supply pinout for this board revision.
- [Mesa 7i77 manual](https://www.mesanet.com/pdf/parallel/7i77man.pdf), encoder input modes (jumpers), TB3/TB4 pinout, encoder interface section.
- Texas Instruments DIP pinouts: [SN74LS04](https://www.ti.com/lit/ds/symlink/sn74ls04.pdf) and [SN74LS11](https://www.ti.com/lit/ds/symlink/sn74ls11.pdf).
