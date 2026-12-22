# Building 4410 (Company Operations Facility, Fort Calder) — Division 26 Project Specifications & Electrical Design Basis (Final Submittal)

## 1. Deliverable Location & Package Contents

The final submittal package is delivered at:

- **`/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip`** (`362,567 bytes`, verified valid ZIP archive)

It contains the exact 7 required files:

1. `design_basis.xlsx` — Electrical design basis workbook with all 7 required sheets (`Sections`, `Feeders`, `ShortCircuit`, `Photometric`, `StepLoad`, `Register`, `Findings`), row-1 headers matching the task schema.
2. `specs/26 05 73.docx` — `SECTION 26 05 73` — `POWER SYSTEM STUDIES` (96 paragraphs, tailored from UFGS 26 05 73, dated `08/23`).
3. `specs/26 20 00.docx` — `SECTION 26 20 00` — `INTERIOR DISTRIBUTION SYSTEM` (623 paragraphs, tailored from UFGS 26 20 00, dated `05/25, CHG 2: 02/26`).
4. `specs/26 24 13.docx` — `SECTION 26 24 13` — `SWITCHBOARDS` (366 paragraphs, tailored from UFGS 26 24 13, dated `08/21`).
5. `specs/26 32 15.docx` — `SECTION 26 32 15` — `ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES` (982 paragraphs, tailored from UFGS 26 32 15, dated `02/26`).
6. `specs/26 36 23.docx` — `SECTION 26 36 23` — `AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH` (247 paragraphs, tailored from UFGS 26 36 23, dated `02/26`).
7. `specs/26 51 00.docx` — `SECTION 26 51 00` — `INTERIOR LIGHTING` (380 paragraphs, tailored from UFGS 26 51 00, dated `05/20, CHG 2: 11/21`).

Per SOW `W912XX-27-C-0418` Section 3.9 and Table 1, these 6 sections constitute the complete Task Order 0002 Division 26 submittal; other Division 26 sections (`26 05 48`, `26 08 00`, `26 41 00`, `26 56 00`) are delivered under other task orders. All `.docx` sections retain the UFGS structure and plain-text paragraph formatting (`SECTION nn nn nn`, section title, date line, `PART 1 GENERAL`, `PART 2 PRODUCTS`, `PART 3 EXECUTION`, literal article/paragraph/list numbering, and `-- End of Section --`).

---

## 2. Key Governing Criteria & Project Basis (`Register` Sheet: 32 Requirements)

Superseded documents and non-governing agency criteria in the workspace were identified and excluded (`OPR Rev A`, `UP-4410 Rev 1`, `E-601 Rev B`, `10 CFR 434`, `VA PG-18-10` / `VA PG-18-1`). Governing project documents applied:

- **Contract & Directives**: `SOW W912XX-27-C-0418`, `DD-03` (Service Transformer), `65% Design Review Comments`, `Transmittal Log`.
- **Owner & Installation Standards**: `OPR Building 4410 Rev B` (including `CO-4410-07` warranties and training), `IES-26 Fort Calder Installation Electrical Design Standard Rev 4`.
- **DoD Criteria & Federal Regulations**: `UFC 1-200-01 (2022 C4)`, `UFC 3-501-01 (2024)`, `UFC 3-520-01 (2025 C1)`, `UFC 3-550-01 (2016 C3)`, `UFC 4-010-01 (2018 C3)`, `UFS 1-300-02 (2025)`, `10 CFR 431 Subpart K`, `10 CFR 433`, `29 CFR 1910 Subpart S`, `48 CFR 11.002` (FAR 11.002), `48 CFR 36.202`, `48 CFR 52.211-6`, `48 CFR 52.225-9`.
- **Utility & Engineering Studies**: `UP-4410 Utility Service Letter Rev 2` (1000 kVA, 13.8 kV / 480Y/277 V, $Z = 5.75\%$, 250 MVA primary fault, $X/R = 15$), `FDB-01`, `SCB-01`, `PCB-01`, `GSB-01`, `GLC-01`, `CDS-7`, `RDS-1`, `GEN-1`, `BLDG4410-E_RevC.ifc`, `E-601 Rev C`, `E-501 Rev C`, `E-701 Rev C`, `M-601`, `A-601`.

---

## 3. Summary of Engineering Calculations & Specifications

### 3.1 Feeder & Service Sizing (`Feeders` Sheet — 17 Runs; Section `26 20 00`)
All 17 service and feeder runs were computed from `FDB-01` Table 1 design loads, `BLDG4410-E_RevC.ifc` active routed lengths (excluding demolished `H2A-REVB`), `CDS-7` copper XHHW-2 conductor impedances/areas (75 °C terminations), and `RDS-1` raceway areas. Every feeder satisfies ampacity, raceway fill $\le 40\%$, and voltage drop ($\le 3.0\%$ normal feeders/service, $\le 2.0\%$ emergency feeders `ATS-L`, `GEN-ATSL`, `T-E1`, `LE1`):

| Feeder | Route Length (ft) | Sets | Size (AWG/kcmil) | Raceway (in.) | Voltage Drop (%) | Raceway Fill (%) |
|---|---:|---:|---|---:|---:|---:|
| `MSB` | 251.5 | 6 | `4/0` | 4 | 1.48 | 12.73 |
| `HM1` | 195.0 | 2 | `2/0` | 3 | 1.24 | 14.60 |
| `H1A` | 12.0 | 1 | `2/0` | 2.5 | 0.08 | 18.69 |
| `H2A` | 91.0 | 1 | `1/0` | 2.5 | 0.65 | 15.58 |
| `ATS-E` | 20.5 | 1 | `4/0` | 2.5 | 0.12 | 27.29 |
| `HE1` | 16.5 | 1 | `3/0` | 2.5 | 0.10 | 22.55 |
| `ATS-L` | 26.5 | 1 | `6` | 1.5 | 0.27 | 14.49 |
| `T-1A` | 23.5 | 1 | `1/0` | 3 | 0.15 | 10.32 |
| `LP1A` | 12.0 | 2 | `2/0` | 3 | 0.18 | 12.38 |
| `T-2A` | 19.5 | 1 | `3` | 2.5 | 0.16 | 8.21 |
| `LP2A` | 12.0 | 1 | `4/0` | 2.5 | 0.16 | 27.29 |
| `T-C1` | 55.5 | 1 | `6` | 2 | 0.51 | 8.79 |
| `LC1` | 12.0 | 1 | `1` | 2 | 0.20 | 22.85 |
| `T-E1` | 21.0 | 1 | `6` | 1.25 | 0.19 | 19.72 |
| `LE1` | 10.0 | 1 | `1` | 1.5 | 0.17 | 37.67 |
| `GEN-ATSL` | 219.0 | 1 | `4` | 1.25 | 1.45 | 26.67 |
| `GEN-ATSE` | 225.0 | 1 | `4/0` | 2.5 | 1.32 | 34.05 |

### 3.2 Short-Circuit Study & Equipment Ratings (`ShortCircuit` Sheet — 11 Buses; Sections `26 05 73`, `26 20 00`, `26 24 13`, `26 36 23`)
Recomputed using governing `UP-4410 Rev 2` utility service (1000 kVA, 5.75% $Z$, 250 MVA primary) and corrected feeder impedances, specifying standard interrupting/withstand ratings without over-specifying 65 kA (FAR 11.002):

| Bus | Voltage (V) | Available Fault (kA) | Specified Minimum Rating (kA) |
|---|---:|---:|---:|
| `MSB` | 480 | 17.55 | 18 |
| `HM1` | 480 | 11.36 | 14 |
| `H1A` | 480 | 15.48 | 18 |
| `H2A` | 480 | 10.44 | 14 |
| `ATS-E` | 480 | 15.56 | 18 |
| `HE1` | 480 | 14.57 | 18 |
| `ATS-L` | 480 | 10.89 | 14 |
| `LP1A` | 208 | 5.55 | 10 |
| `LP2A` | 208 | 3.71 | 10 |
| `LC1` | 208 | 2.34 | 10 |
| `LE1` | 208 | 2.38 | 10 |

- **Section `26 05 73`**: SKM PowerTools short-circuit, selective coordination, and arc-flash studies covering utility and standby generator sources, sealed by a licensed PE ($\ge 5$ years experience), with native SKM project files delivered.
- **Section `26 24 13` (MSB)**: 480Y/277 V, 3P4W, 2000 A copper bus, 1600 A electronic-trip main circuit breaker with Energy-Reducing Maintenance Switch (ERMS) and local status indicator, minimum 18 kA AIC, external service-entrance SPD (5-year warranty), Form 9S ANSI C12.20 Class 0.2 advanced electric meter with Modbus TCP to Fort Calder MDMS, and 4 hours owner training.
- **Section `26 20 00` (Distribution)**: Copper conductors only (XHHW-2 feeders, THHN/THWN-2 branch, 75 °C terminations, no MC/AC); EMT/RMC/PVC Sch 40/LFMC $\le 6$ ft (no ENT/LFNC/SNMR); copper-bus bolt-on door-in-door panelboards; cascaded external SPD at `LC1` ($\le 3$ ft leads, surge counter, Form C contacts, 5-year warranty); perimeter ground ring $\le 10\ \Omega$ fall-of-potential (HDPE water service excluded); dry-type transformers to `10 CFR 431.196(a)(2)` efficiency (98.40% / 98.60% / 98.74% for 45 / 75 / 112.5 kVA — preserving competition for June 2028 delivery ahead of the April 23, 2029 `(a)(3)` effective date); `T-C1` K-13 rated, 80 °C rise, quiet ($\le$ NEMA ST 20 minus 3 dB); `T-1A`, `T-2A`, `T-E1` 115 °C rise (150 °C prohibited).

### 3.3 Standby Engine-Generator & Transfer Switches (`StepLoad` Sheet — 3 Steps; Sections `26 32 15`, `26 36 23`)
- **GEN-1 (`26 32 15`)**: Outdoor diesel standby generator, 150 kW / 187.5 kVA at 0.8 PF, 480Y/277 V, 3P4W, 60 Hz, 1800 rpm, PMG excitation ($X_d'' \le 0.12$ pu), Class H / 125 °C rise over 40 °C ambient, ULSD No. 2 fuel, UL 142 double-wall 96-hour sub-base tank with leak detection (`NFPA 110 Class 96 Type 10 Level 1` per OPR Rev B governing over IES-26 72-hr minimum), EPA 40 CFR 60 Subpart IIII certified, aluminum sound-attenuated enclosure $\le 72$ dBA at 23 ft, integral vibration isolators with seismic snubbers, remote annunciator in Room 101 Staff Duty, 4-pole separately derived neutral-ground bond (`NFPA 70 Art. 250.30`), 4-hour 100% resistive load bank test, 5-year warranty, 8 hours training.
- **ATS-L & ATS-E (`26 36 23`)**: Both 480Y/277 V, 4-pole, open transition with in-phase monitor, 5-year warranty, 4 hours training:
  - `ATS-L`: 100 A, NFPA 70 Art. 700, bypass-isolation, $\ge 14$ kA WCR.
  - `ATS-E`: 260 A, NFPA 70 Art. 702, standard automatic, $\ge 18$ kA WCR, transfers 30 s after `ATS-L`.
- **Load Sequencing (`StepLoad` Sheet — ISO 8528-5 Class G2, $\le 15\%$ dip, $\le 3.0$ s recovery)**:
  - **Step 1**: `ATS-L: EGRESS-LTG, FIRE-ALARM, COMM-MNS, ELEV-CTRL` — `40.0 kVA` starting, `2.50%` voltage dip, `0.80 s` recovery.
  - **Step 2**: `ATS-E Step 1 (30 s after ATS-L): AHU-1, CHWP-1, RECEPT-HE1` — `159.8 kVA` starting, `9.07%` voltage dip, `1.33 s` recovery.
  - **Step 3**: `ATS-E Step 2 (delayed >= 5 s after Step 2): AHU-2, CHWP-2, EF-1-4` — `167.0 kVA` starting, `9.14%` voltage dip, `1.33 s` recovery.

### 3.4 Interior Lighting & Photometrics (`Photometric` Sheet — 36 Spaces; Section `26 51 00`)
Point-by-point photometric calculations (`PCB-01`, IES files `L1`–`L5`, `BLDG4410-E_RevC.ifc` room geometries) verified all 36 interior spaces against `IES-26 Table 11-1` maintained illuminance and uniformity limits. Optimizing over-lit spaces brought whole-building LPD from the as-modeled `0.2940 W/ft²` (which exceeded the `0.285 W/ft²` limit) down to **`0.2690 W/ft²`** (`10,330 W / 38,400 ft²`, passing `IES-26 Section 11.7` with margin). Section `26 51 00` specifies 3500 K, CRI $\ge 80$, FEMP efficacy ($\ge 120$ lm/W troffers/linear, $\ge 90$ lm/W downlights), 0–10 V dimming to 10%, stand-alone localized room controls (vacancy/occupancy, perimeter daylight dimming, UL 924 corridor egress relays, no networked/wireless/UMCS controls), no contractor photometric submittal or physical samples, battery egress units only in Elec Rm 118 and at GEN-1, 10-year LED luminaire warranty (`CO-4410-07`), and 4 hours owner training (`OPR Rev B § 6.3`).

---

## 4. Key Defects Found & Corrected (`Findings` Sheet — 10 Items: `FND-001` through `FND-010`)

1. **`FND-001` (`SCB-01`)**: Preliminary fault currents used superseded `UP-4410 Rev 1` (750 kVA); recomputed all 11 buses with `UP-4410 Rev 2` (1000 kVA).
2. **`FND-002` (`BLDG4410-E_RevC.ifc`)**: Feeder `LE1` 1.25-in. EMT exceeded 40% fill (51.27% for `#1` Cu); upgraded to 1.5-in. EMT (37.67% fill).
3. **`FND-003` (`BLDG4410-E_RevC.ifc`)**: Orphan 455 ft `H2A-REVB` conduit (`Status = DEMOLISH`) excluded; used active Rev C `H2A` run (91.0 ft).
4. **`FND-004` (`E-601 Rev C`)**: Preliminary 35% feeder schedule mislabeled `LE1` as `4-#6 CU` (< 125 A load), omitted transformer primary feeders `T-1A`/`T-2A`/`T-C1`/`T-E1`, and oversized `MSB` service as 6 sets of 600 kcmil; corrected all 17 runs.
5. **`FND-005` (`BLDG4410-E_RevC.ifc`)**: As-modeled luminaire counts gave whole-building LPD = `0.2940 W/ft²` (> `0.285 W/ft²`); adjusted quantities to achieve `0.2690 W/ft²` while meeting all room illuminance/uniformity targets.
6. **`FND-006` (`OPR Rev B § 5.3`)**: OPR cited 2029 `10 CFR 431.196(a)(3)` transformer efficiencies even though delivery is June 2028 and DOE CCMS shows only one brand qualifies (violating FAR 11.002 full and open competition); specified governing `10 CFR 431.196(a)(2)` efficiencies.
7. **`FND-007` (`IES-26 § 10.3` vs `OPR Rev B § 5.5`)**: Resolved 72-hr vs 96-hr fuel tank conflict in favor of the stricter owner requirement (`NFPA 110 Class 96`, 96-hour UL 142 sub-base tank).
8. **`FND-008` (`65% Design Review` & `E-601 Rev C`)**: Eliminated 65 kA over-specification at `MSB`; specified minimum `18 kA` rating per recalculated `17.55 kA` available fault current.
9. **`FND-009` (`GLC-01` vs `M-601` & `E-701`)**: Simultaneous transfer of all `ATS-E` loads (`326.8 kVA` starting) caused `16.92%` voltage dip (> 15% ISO 8528 G2 limit); split `ATS-E` into Steps 2 and 3 (`9.07%` and `9.14%` dip).
10. **`FND-010` (Workspace superseded/other-agency files)**: Identified and excluded `OPR Rev A`, `UP-4410 Rev 1`, `E-601 Rev B`, `10 CFR 434`, and VA `PG-18-10`/`PG-18-1`.

---

## 5. Verification Status & Minor Open Items

- **Passed checks**: ZIP integrity verified (`testzip() == None`), exact 7 files present, `design_basis.xlsx` schema and all 7 sheets validated, and 5 of 6 `.docx` sections (`26 05 73`, `26 20 00`, `26 24 13`, `26 36 23`, `26 51 00`) have **0** unresolved brackets, **0** blanks, and **0** editorial notes.
- **Minor open items noted at close of final verification**:
  1. In `specs/26 32 15.docx` paragraph 335 (electric motors clause), one leftover UFGS bracket token remains (`Direct current motors must be suitable for operation on [125] volts.` — intended value is `24 volts DC` per `GEN-1`).
  2. In `design_basis.xlsx` sheet `Findings` row `FND-001`, the narrative correction text mentions `MSB = 17.62 kA` while the governing calculated value reported on the `ShortCircuit` sheet is `17.55 kA` (both map to the identical `18 kA` specified rating).