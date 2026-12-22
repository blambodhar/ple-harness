The electrical and fire-alarm device takeoff, location matrix, priced bill of materials, requirements register, and basis of estimate for **Meridian Data Center — Phase 1, Data Hall 1 (`ec_0205_d100`)** have been completed and packaged into the final deliverable archive:

- **Deliverable Archive:** `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip` (14 KB, containing `takeoff.csv`, `locations.csv`, `bom.csv`, `register.csv`, and `basis.md` at archive root)

---

### 1. Summary of Deliverables Inside `output/submission.zip`

| File | Contents & Key Checks |
|---|---|
| `takeoff.csv` | Exact integer quantities for all 17 scheduled `E-001` symbol legend marks (`R1–R8, J1, P1, F1–F6, D1`), totaling **244 devices** (198 drawn post-`ADD-02` + 46 undrawn keyed-note devices; unused legend entries `R8 = 0` and `F6 = 0`). |
| `locations.csv` | Aggregated location matrix (`sheet, type_mark, grid_bay, condition, count`) across all 8 device sheets (`E-201..E-204, E-211, E-231..E-233`), using `E-001` Legend Note 7 structural grid bays (`A–D` south-to-north, `1–4` west-to-east; `A1` = SW corner, `D4` = NE corner) and exact `A-102`/`E-002` conditions. Totals match `takeoff.csv` and `bom.csv` identically for all 32 `(type_mark, condition)` pairs. |
| `bom.csv` | Priced bill of materials with **84 attribution rows** (`for_type_mark = <type_mark>`, `condition = <condition>`) and **17 purchase rows** (`for_type_mark = (PURCHASE)`, `condition = (STOCK)`). Every item is priced at the `price_list_2026Q2.md` rate earned by its own total **required** quantity, and every purchase quantity satisfies $\ge 1.05 \times \text{required}$ rounded up to exact whole cartons. |
| `register.csv` | All 23 requirements from Section 5 of `criteria/takeoff_criteria_manual.md` (`E-01` through `E-22`, including `E-04b`), citing governing documents, clauses, values applied, and compliance basis. |
| `basis.md` | Full Engineer-of-Record Basis of Estimate covering counting conventions C1–C9, revision/addendum precedence (`ADD-02`), sheet-by-sheet counts, keyed-note census, pixel-level unresolved-symbol audit, condition determination, chosen spec-permitted assemblies, mounting heights (`E-15`), fire-rated separation (`E-14`), while-in-use hood omission (`E-13`), spare-stock/carton rounding, and totals. |

---

### 2. Device Takeoff Summary (`takeoff.csv`)

| Type Mark | Description | Total Qty | Source Breakdown |
|---|---|---:|---|
| `R1` | Receptacle, duplex, 20 A, 125 V, wall-mounted | **51** | `E-201`: 7 (11 drawn − 4 deleted by `ADD-02`), `E-202`: 14, `E-203`: 4, `E-204`: 4, `E-231`: 9, `E-232`: 7, `E-233`: 6 |
| `R2` | Receptacle, quadraplex, 20 A, 125 V, wall-mounted | **8** | `E-201`: 2 (added by `ADD-02` at 1st & 2nd deleted `R1` positions from south in Bay `A1`), `E-232`: 3, `E-233`: 3 |
| `R3` | Receptacle, duplex, GFCI, 20 A | **8** | `E-231`: 3, `E-232`: 3, `E-233`: 2 |
| `R4` | Receptacle, duplex, isolated ground, 20 A, 125 V | **6** | `E-202`: 4, `E-233`: 2 |
| `R5` | Receptacle, duplex, weather-resistant, extra-duty while-in-use | **32** | 4 drawn on `E-201` (Entry Vestibule `DAMP`) + 28 undrawn via Keynote `<2>` (`E-201`: 16, `E-202`: 8, `E-203`: 2, `E-204`: 2) |
| `R6` | Receptacle, duplex, emergency branch, 20 A, 125 V | **4** | `E-201`: 1, `E-203`: 1, `E-231`: 1, `E-233`: 1 |
| `R7` | Box, outlet, floor, two-gang, in access floor | **8** | 2 drawn (`E-232`: 1, `E-233`: 1) + 6 undrawn via Keynote `<3>` at `PDU-01..PDU-06` (`E-202`: 5, `E-204`: 1) |
| `R8` | Receptacle, single, 50 A, 250 V, wall-mounted | **0** | Unused legend entry (C4 / E-03) |
| `J1` | Box, junction, 100 mm square, concealed | **38** | `E-201`: 11, `E-202`: 7, `E-203`: 7, `E-204`: 8, `E-231`: 4, `E-232`: 1 |
| `P1` | Box, pull, 300 × 300 × 150 mm, surface | **7** | `E-201`: 1, `E-202`: 1, `E-203`: 1, `E-231`: 2, `E-232`: 1, `E-233`: 1 |
| `F1` | Appliance, notification, visible, wall-mounted | **12** | `E-211`: 8 via Keynote `<1>` (4 N + 4 S masonry column bays) + 4 via Keynote `<4>` (exit doors `D-01, D-02, D-04, D-05`; `D-03` is `EGRESS = NO`) |
| `F2` | Appliance, notification, audible-visible, wall-mounted | **4** | `E-211`: 1, `E-231`: 2, `E-233`: 1 |
| `F3` | Station, manual, fire alarm, wall-mounted | **3** | `E-211`: 2, `E-233`: 1 |
| `F4` | Detector, smoke, photoelectric, ceiling-mounted | **6** | `E-211`: 6 |
| `F5` | Detector, smoke, photoelectric, in access floor | **30** | `E-211`: 25, `E-232`: 2, `E-233`: 3 |
| `F6` | Detector, smoke, projected beam, wall-mounted | **0** | Unused legend entry (C4 / E-03) |
| `D1` | Detector, smoke, duct, furnished under Division 23 | **27** | `E-211`: 25, `E-231`: 1, `E-232`: 1 (install-only labour `INS-DUCT-DET`) |
| **TOTAL** | **All Scheduled Devices** | **244** | **198 drawn (post `ADD-02`) + 46 undrawn keyed-note devices** |

---

### 3. Priced Bill of Materials Totals (`bom.csv`)

- **Basket Total (sum of attribution row extended prices, priced at required-quantity rate bands):** **`$18,224.65`**
- **Total Purchase Value (including 5% owner spare stock and whole-carton rounding across all 17 active catalogue items):** **`$21,376.82`**

| Line Item | Required Qty | Band Rate | Carton | Purchase Qty | Required Extended | Purchase Extended |
|---|---:|---:|---:|---:|---:|---:|
| `ACC-FIRESTOP-PAD` | 29 | $94.06 | 10 | 40 | $2,727.74 | $3,762.40 |
| `ACC-IG-CONDUCTOR` | 6 | $3.36 | 10 | 10 | $20.16 | $33.60 |
| `APP-BS-120` | 4 | $70.06 | 1 | 5 | $280.24 | $350.30 |
| `APP-PULL` | 3 | $81.06 | 1 | 4 | $243.18 | $324.24 |
| `APP-STROBE-120` | 12 | $299.44 | 1 | 13 | $3,593.28 | $3,892.72 |
| `BOX-4SQ-15` | 154 | $1.99 | 25 | 175 | $306.46 | $348.25 |
| `BOX-FLOOR-2G` | 8 | $104.36 | 1 | 9 | $834.88 | $939.24 |
| `BOX-MAS-4KO` | 48 | $22.02 | 25 | 75 | $1,056.96 | $1,651.50 |
| `BOX-PULL-12` | 7 | $34.75 | 1 | 8 | $243.25 | $278.00 |
| `CVR-4SQ-BLANK` | 38 | $0.81 | 10 | 40 | $30.78 | $32.40 |
| `DET-PHOTO` | 6 | $116.39 | 1 | 7 | $698.34 | $814.73 |
| `DET-PHOTO-UF` | 30 | $133.02 | 1 | 32 | $3,990.60 | $4,256.64 |
| `DEV-DUP-20` | 84 | $5.18 | 10 | 90 | $435.12 | $466.20 |
| `DEV-GFCI-20` | 43 | $20.03 | 10 | 50 | $861.29 | $1,001.50 |
| `DEV-IG-20` | 6 | $24.25 | 10 | 10 | $145.50 | $242.50 |
| `INS-DUCT-DET` | 27 | $98.15 | 1 | 29 | $2,650.05 | $2,846.35 |
| `RING-1G-58` | 98 | $1.09 | 25 | 125 | $106.82 | $136.25 |
| **TOTAL** | — | — | — | — | **$18,224.65** | **$21,376.82** |

---

### 4. Key Engineering Findings, Precedence Decisions, and Disclosed Items

1. **Governing Issue (`ADD-02`, `2026-08-07`):** Postdates Rev 2 sheets (`2026-07-27`) across the set; ITEM 02-1 deletes the 4 clouded `R1` duplex receptacles in Grid Bay `A1` on `E-201` and adds 2 `R2` quadraplex receptacles (`DRY-MASONRY`, nearest to South Wall `W-S`) at the 1st and 2nd deleted positions from the south.
2. **CRAH Census Reconciliation (`A-101`, `A-102`, `M-101`, `E-211` vs `A-601`):** All three issued Rev 2 plan sheets (`A-101`, `A-102`, `M-101`) depict and pipe **28 CRAH units** (4 perimeter `CRAH-01..04` + 24 in-row `CRAH-<ROW>01..04`, 4 per row across Rows A–F), corroborated by 27 `D1` duct smoke detectors on `E-211`/`E-231`/`E-232` (every CRAH except `CRAH-F01`, where `F4` sits at `(859, 953)`). Keynote `<2>` is therefore censused at **28 `R5`s** (taking `DRY-STUD` because the note names no wall), while noting in `basis.md` that `A-601`'s schedule table still lists only 12 in-row units.
3. **Exit Door Census (`A-102` Door Schedule):** Of 5 scheduled doors (`D-01..D-05`), only **4** are scheduled `EGRESS = YES` (`D-01` & `D-02` in 2-hr rated `P-R1` → `RATED-2HR`; `D-04` in `W-W` & `D-05` in `W-E` → `DRY-STUD`); `D-03` is scheduled `EGRESS = NO` and carries no Keynote `<4>` strobe.
4. **Unresolved Symbols Audit (`E-04` / `E-04b`):** Pixel-level background subtraction against `A-102` and template subtraction across all 8 device sheets (`E-201..E-204, E-211, E-231..E-233`) across black, gray, and color channels confirmed **0 unresolved non-legend symbols** on `ec_0205_d100`.
5. **While-in-Use Hood Omission (`E-13`):** `device_catalogue_2026.md` carries no extra-duty while-in-use hood; per project brief, `DEV-GFCI-20` (UL wet/damp, GFCI, WR) is provided for all `DAMP` receptacles and all `R5`s, no line is carried in `bom.csv` for the hood, and the omission is explicitly documented in `basis.md`.
6. **Independent Verification:** Re-opening `output/submission.zip` and running `/tmp/work/verify_submission_zip.py` passed 100% of schema, cross-file reconciliation, assembly compliance, band-rate, spare-stock, carton-rounding, and register completeness checks.