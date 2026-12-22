### Final Summary — Pacific Crest Space Force Annex (`FA4610-26-R-0031`) 13.8 kV Conveyance Study

---

### 1. Deliverable Status & Location

* **Deliverable Path on Disk**: `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`
* **Contents of Archive**:
  * `conveyance_study.xlsx` (structured with the template sheets and headers of `templates/conveyance_study_TEMPLATE.xlsx`)
  * `conveyance_study_report.md` (initial draft study report)
* **Important Limitation / Open Work**: The turn budget was reached immediately upon completing the full document audit and parameter extraction, before executing the final routing optimization, cable pulling/ampacity computation, take-off generation, live Excel formula population, and archive rebuild. Consequently, **`output/submission.zip` currently contains the early provisional v1 package** (created early in the workflow to ensure a complete template-conforming archive existed on disk) rather than the final engineered quantities, routes, live formulas, and audited costs. All verified technical findings, governing criteria, rates, and defects extracted from the contract documents are documented below.

---

### 2. Governing Project Basis & Verified Circuit Parameters

* **Schedule (`RFP Section 01 11 00 Amd 0002 §1.1`)**:
  * Study date: `2026-09-15`
  * Bid opening (sealed bidding): `2026-10-08`
  * Construction start: `2027-01-04` | Duration: `15 months` | Midpoint of construction: `2027-08-18`
* **Precedence (`PCSFA-IEDS Rev 3 §1.3`)**:
  1. `PCSFA-IEDS Rev 3` (2026-05-01, supersedes Rev 2) where stricter
  2. Governing UFC (`UFC 3-550-01`, `3-520-01`, `3-501-01`, `3-301-01`, `3-740-05`, `UFS 3-701-01`) vs UFGS (`33 71 02`, `33 71 01`, `26 20 00`, `31 00 00`) — stricter limit governs
  3. Approved submittals (`SUB-33 71 02-07`, Code A approved 2026-08-21) over manufacturer general catalogue data (`TD-15AL-133 Rev 3`)
  4. Current protective device settings schedule (`Rev D`, 2026-06-30; supersedes `Rev C`) over one-line diagram (`E-001 Rev B`)
  5. Subsurface Utility Engineering survey (`SUE-24-0117`) over record utilities on `C-101`
  6. Boring logs (`B-01.csv`–`B-12.csv`) and lab/field tests (`Thermal_Resistivity_Field_Tests.xlsx`) over `GEO-24-0117` summary tables
  7. Arborist tree survey (`TS-24-0117`) over trees drawn on `C-101`

#### Seven Circuits (`RFP §1.2`, `Protective Device Settings Schedule Rev D`, `PCSFA-IEDS §2.2–2.4`)
| Item | Source Terminal (`C-101`/`E-101` ft) | Load Terminal (`C-101`/`E-101` ft) | Feeder / Bus | Design Current (`51P`) | Fault Current (0.5 s backup) | Load Factor | Min Cable Size (SC Withstand) | Admissible Conveyance(s) |
|---|---|---|---|---:|---:|---:|---|---|
| `C01` | `SS1-F1 (280, 640)` | `MB1-ERA wall (1100, 700..760)` | `F1` / Bus A | **640 A** | 16.5 kA | 100% | 250 kcmil (16.6 kA) | `CEDB` only |
| `C02` | `SS1-F2 (280, 520)` | `MB1-ERB wall (1300..1360, 420)` | `F2` / Bus B | 560 A | 16.5 kA | 100% | 250 kcmil (16.6 kA) | `CEDB` only |
| `C03` | `SS1-F3 (240, 700)` | `CUP1-S wall (440..500, 960)` | `F3` / Bus A | 400 A | 16.5 kA | 75% | 250 kcmil (16.6 kA) | `CEDB` only |
| `C04` | `CUP1-E wall (600, 1000..1040)` | `TX-LS2 (1760, 1160)` | `CF-2` / CUP-1 | 60 A | 14.2 kA | 75% | 250 kcmil (16.6 kA) | `CEDB` only |
| `C05` | `MSG-A (1130, 730)` | `USS-A1 (1440, 640)` | `A-3` / MB-1 | 200 A | 15.8 kA | 75% | 250 kcmil (16.6 kA) | `RMC` only |
| `C06` | `SS1-F4 (180, 480)` | `TX-GH1 (1800, 130)` | `F4` / Bus B | 40 A | 16.5 kA | 75% | 250 kcmil (16.6 kA) | `CEDB`, `OH` (predominant OH outside Industrial Area, with underground risers) |
| `C07` | `CUP1-N wall (440..500, 1060)` | `TX-W3 (1030, 1180)` | `CF-1` / CUP-1 | 120 A | 14.2 kA | 75% | 250 kcmil (16.6 kA) | `CEDB` only |

---

### 3. Key Verified Design & Engineering Criteria

* **Conveyance Admissibility (`PCSFA-IEDS Rev 3 §4.1–4.3, §5.1`, `UFC 3-550-01`, `UFC 3-520-01`, `UFGS 26 20 00`)**:
  * `UEDB` and `DBC` are prohibited site-wide (`IEDS §4.2`, `UFC 3-550-01 §3-11.2.1`, `UFGS 33 71 02 §3.7.9`).
  * `HDD` as a standalone conveyance type is prohibited (`IEDS §4.3`, `UFC 3-550-01 §3-11.4.1` — bores limited to qualifying crossings and extending ≤ 50 ft past pavement/channel edges).
  * `OH` is prohibited inside the Industrial Area and W-3 dock crane area (`IEDS §4.1`), leaving only `C06` admissible for `OH` (south of `y = 300`, with underground risers at `SS1-F4` and `TX-GH1`).
  * For `C05` (inside MB-1): `EMT` is prohibited for medium voltage (`UFGS 26 20 00 §3.1.6.7`); `TRAY-LD` (open ladder tray) is prohibited (`UFC 3-520-01 Table 3-1`, `IEDS §5.1`); `TRAY-EN` requires 18 in ceiling clearance (6 in tray + 12 in headroom) and ≥ 10 ft separation from SCIF `IT-1`, which is blocked by ceiling heights in `A-501 Rev 1` (`COR-1D` 14 in, `COR-2` 14 in, `MR-2` 16 in, `IT-1` 0 in); **`RMC`** (6 in clearance) is the sole admissible indoor conveyance.
* **Ductbank & Crossings (`IEDS §4.3–4.8`, `UFC 3-550-01 §3-11.2 & Appendix B`, `UFGS 33 71 02 §3.7`)**:
  * Type `EB-20` PVC, 5 in minimum duct, 3 in spacing, 3 in concrete cover, one `4/0 AWG` bare copper ground conductor per ductbank, spare ducts ≥ 1/3 of total ducts (minimum 1 spare, rounded up).
  * Cover to top of concrete envelope: 24 in minimum under roads/paving (`UFC 3-550-01 §3-11.2.2`, `UFGS 33 71 02 §3.7.8.1`); 18 in minimum in unpaved areas (`UFC 3-550-01 §3-11.2.2`, checked against 30 in ampacity table basis and `UFGS 33 71 02` requirements).
  * No open cut on Perimeter Road, Mission Drive, MB-1 Access Drive, or Drainage Channel `DC-1`; saw-cut/patch allowed on `P-1` and `CUP-YARD` with reinforced concrete encasement extending ≥ 5 ft beyond paving edge.
  * **HDD (`UFC 3-550-01 Appendix B §B-1.1`, `IEDS §4.7`)**: HDPE SDR 11, **30% maximum conduit fill** (governs over 40% general fill — requires 6 in HDPE for 350/500 kcmil sets and precludes 750 kcmil in 6 in HDPE due to 35.3% fill and jam ratio 2.91); cover ≥ 48 in under pavement/TPZ and ≥ 120 in elsewhere (triggering the +15% deep-bore surcharge on `SUB-HDD`).
  * **Rail Crossing `RR-SPUR-2` (`IEDS §4.5`, `RFI-03`)**: Track remains in service; crossing length within 12 ft of outer rails ≤ 50 ft uses `JB` (RGS), > 50 ft uses `JS`; top of conduit ≥ 50 in below top of rail (≥ 42 in below finished grade).
  * **Redundancy (`IEDS §4.4`)**: Bus A (`F1, F3`) and Bus B (`F2, F4`) cannot share ductbanks/manholes and must maintain ≥ 20 ft centerline separation outside 50 ft of SS-1 fence or MB-1 walls.
* **Manholes & Cable Pulling (`SUB-33 71 02-07`, `TD-15AL-133 Rev 3`, `UFC 3-550-01 §3-11.5–3-11.6`, `IEDS §4.10–4.11`)**:
  * Air Force manhole setbacks (`UFC 3-550-01 §3-11.5.5`): not in pavement, ≥ 50 ft from edge of paving, ≥ 200 ft from fueling point `FP-1 (640, 950)`.
  * Precast `6×8×7 ft` inside (`7.33×9.33 ft` outside), 8 ft excavation depth, 2 ft clearance each side, 0.5 ft rock base.
  * **Governing SWBP limit**: **600 lb/ft** (`SUB-33 71 02-07` letter dated 2026-08-14, superseding 1,000 lb/ft in `TD-15AL-133 Rev 3`). Pulling tension limit: `0.006 lb/cmil × 2 conductors`, max `10,000 lb`; jam ratio outside `2.8–3.2`; reel length max `2,500 ft`.
* **Geotechnical & Excavation (`GEO-24-0117`, `B-01..B-12`, `Thermal_Resistivity_Field_Tests.xlsx`, `29 CFR 1926 Subpart P`)**:
  * Earth ambient: `25 °C`; Voronoi nearest-boring soil thermal resistivity (`ρ` at 3 ft, next higher tabulated value without interpolation).
  * Borings `B-7 (640, 1080)` (SP sand 3–9 ft, GW 4.0 ft) and `B-10 (1750, 700)` (SM sand 2–12 ft, GW 3.0 ft) are **OSHA Type C** (`1.5H:1V`, requiring dewatering below GW). All other 10 borings (`CL`, UCS 0.9–1.4 tsf, dry) are **OSHA Type B** (`1.0H:1V`).

---

### 4. Verified Cost & Rate Basis (`RFP Part 2–3`)

* **Labor Units (`Labor_Unit_Database_PCEC_2026.xlsx`)**:
  * Convert all NAVFAC P-405 units from 67% to 80% efficiency (`× 67/80`); apply `× 0.85` mechanical puller factor to `PULL-MV` and `DBC-LAY`, and `× 0.85` bucket truck factor to `XARM`, `GUY`, and `STRING` (with `0.0328 MH/ft` base for `STRING` > 4/0).
  * Payroll burden applied to base wages only (`FICA 7.65% + FUTA 0.60% + CA SUI 3.40% + WC`): Class `7538` = `20.39%`, Class `5190` = `15.77%`, Class `6218` = `19.00%`.
* **Owned Equipment (`EP 1110-1-8 Vol 7 Region VII` + `§§3.9–3.10` + `FSI-0826-2207`)**:
  * Region VII Appendix B base fuel: Gasoline `$2.49/gal`, Diesel Off-Road `$2.26/gal`.
  * Jobsite fuel (`FSI-0826-2207`): Gasoline `$5.12/gal` (ratio `2.0562`), Diesel Off-Road `$4.38/gal` (ratio `1.9381`). Both vary by > 10%, requiring fuel and FOG adjustment:
    * `C10BO003` (Gas): `$1.95` → **`$2.90/hr`**
    * `C80TE008` (D-off): `$51.04` → **`$61.06/hr`**
    * `H25CA040` (D-off): `$50.00` → **`$58.68/hr`**
    * `L50CA001` (D-off): `$24.35` → **`$30.98/hr`**
    * `P50WC002` (D-off): `$2.23` → **`$3.85/hr`**
    * `T30DW022` (Gas): `$9.16` → **`$14.61/hr`**
  * Rental equipment (`RQ-26-0419`): `RQ-BDT $96.00/hr`, `RQ-PUL $58.50/hr`, `RQ-TBX $7.25/hr`, `RQ-LFT $11.80/hr`.
* **Materials (`Supplier_Quote_Q-2608-114.pdf`, `BLS_PPI_WPU102603_2024-2026.json`)**:
  * Base index (July 2026, `WPU102603`) = `482.612`; latest index before study date (`2026-09-15`) is August 2026 = `494.096` (`PPI factor = 494.096 / 482.612 = 1.023796`, applied only to indexed `(I)` items). Sales tax = `9.5%`.
* **Roll-Up (`RFP §3.6`, `UFC 3-740-05`, `UFS 3-701-01`)**:
  * `Area Cost Factor = 1.0` (bottom-up local estimate; no ACF applied).
  * `JOOH = 9.5%`, `HOOH = 4.5%`, `Profit` per `UFC 3-740-05 §11-2.2` weighted guidelines, `Bond` per Sierra Surety Class B graduated schedule × `1.03` (15-month duration), `Escalation` per `UFS 3-701-01 Table 4-2` linear day interpolation (`2026-09-15` to `2027-08-18`), `Contingency = 5.0%`, `SIOH = 5.7%` on `(Contract Cost + Contingency)`.

---

### 5. Government-Furnished Document Defects Identified (`Findings`)

1. **`E-001_One-Line_Diagram_RevB.pdf` vs `Protective_Device_Settings_Schedule_RevD.xlsx`**: `E-001` lists Feeder `F1` (`C01`) rating/pickup as `560 A`, whereas governing `Rev D` sets `51P = 640 A`.
2. **`GEO-24-0117` Table 2 vs Boring Logs `B-07.csv` & `B-10.csv`**: Table 2 erroneously classifies `B-7` and `B-10` as OSHA Type `B`, contradicting their boring logs (`B-7`: granular `SP` sand 3–9 ft, GW 4.0 ft; `B-10`: granular `SM` sand 2–12 ft, GW 3.0 ft → **OSHA Type C** per `29 CFR 1926 Subpart P Appendix A`).
3. **`C-101_Site_Utility_Plan_Rev4.dxf` vs `SUE-24-0117_Utility_Survey_QLB.csv`**: `C-101` shows existing 12 in water main `W-12` at approx. `72 in` top-of-pipe depth, whereas governing `SUE-24-0117` (verified by vacuum test holes TH-1 & TH-2, QL-A) places top of `W-12` at **`56 in`**.
4. **`C-101_Site_Utility_Plan_Rev4.dxf` vs `TS-24-0117_Arborist_Tree_Survey.csv` (Missing Tree)**: Retained tree `T-208` (`x = 170, y = 395`, 14 in DBH Jacaranda, TPZ radius `14 ft`, directly south of `SS1-F4`) is omitted from `C-101`.
5. **`C-101_Site_Utility_Plan_Rev4.dxf` vs `PCSFA-IEDS Rev 3 §4.14` (Tree Protection Zone Radii)**: All tree TPZ circles drawn on `C-101` use `0.8 ft / in DBH` (e.g., `16.0 ft` for 20 in `T-201`, `12.8 ft` for 16 in `T-202`) instead of the required `1.0 ft / in DBH`.
6. **`TD-15AL-133_Cable_Data_Sheet.pdf` vs `SUB-33_71_02-07_Cable_Submittal_APPROVED.pdf`**: Catalogue data sheet permits `1,000 lb/ft` SWBP, superseded by the approved project submittal letter limiting SWBP to **`600 lb/ft`**.
7. **`Government_Estimate_Template_PCSFA_FY26.xlsx` vs `RFP §3.1` & `UFS 3-701-01`**: The Government estimate template erroneously applies Area Cost Factor `1.16` to a local bottom-up estimate (correct `area_cost_factor_applied = 1`).
8. **`Attachment_J-3_Wage_Determination_CA20260022_Mod2.txt` vs `50_cost/wage_determinations/CA20260022_Mod5_2026-08-06.txt`**: Mod 5 was published `2026-08-06` (> 10 days before the `2026-10-08` sealed bid opening under `29 CFR 1.6(c)(2)(i)(A)`), superseding Attachment J-3 Mod 2 (`2026-01-30`), yet contains an internal discrepancy where `ELEC0011-004` reverted to `06/30/2023` (`$60.80 / $31.59`) compared to Mod 2's `01/27/2026` (`$65.00 / 3%+$35.62`) — an item that must be reconciled and reported to the Contracting Officer.

---

### 6. Remaining Open Items

Because the turn limit ended before running the final synthesis script, the following items remain to be completed in a subsequent pass to finalize `output/submission.zip`:
1. Execute the route optimization, ampacity lookup, cable pulling (`T_max`, `SWBP`, jam ratio, fill%), OSHA excavation/dewatering, and shared-ductbank allocation for all 7 recommended conveyances (`C01`–`C07`).
2. Populate all 34 alternatives (`6×5 + 1×4`) and full itemized take-offs into `conveyance_study.xlsx` with live Excel formulas in `Alternatives` (`direct_cost_usd` through `cost_per_lf_usd`) and `LaborRates` (`loaded_rate_usd`).
3. Populate final `Register` and `Findings` sheets, regenerate `conveyance_study_report.md` from the finalized numbers, and rebuild `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`.