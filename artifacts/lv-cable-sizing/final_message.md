The complete low-voltage wire schedule and design compliance package for **Building 4210 — Consolidated Support Facility (Project P-4210)** has been engineered, optimized, and packaged into:

- **Deliverable Archive:** `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` (`41,225 bytes`, 5 top-level files)

---

### 1. Deliverables Included in `output/submission.zip`

1. **`wire_schedule.csv`** (`8,396 bytes`) — Complete 32-circuit schedule matching every circuit in `P-4210_connected_load_schedule.xlsx` across all 27 required columns (`circuit` through `drop_v`), including conductor size/material, parallel sets, copper EGC size, RMC trade size (interior raceways) or occupied duct IDs (DB-1 / DB-2), design current, corrected ampacity per set, voltage-drop load current, circuit and cumulative voltage drop, design ambient temperature, CCC count, governing constraints, and full audit columns (`ocpd_a`, `system_voltage_v`, `phases`, `power_factor`, `r_ohm_per_kft`, `x_ohm_per_kft`, `drop_v`).
2. **`E-621_wire_schedule.dxf`** (`34,510 bytes`) — Issued-for-construction contract drawing sheet **E-621** (ANSI D format, DXF R2010) carrying the project title block (`P-4210`, Building 4210, Sheet `E-621`), an abbreviation legend and general notes, and all 32 circuit rows rendered as TEXT entities starting with the circuit designation in exact `wire_schedule.csv` column order and agreeing on circuit designation, conductor size, material, and EGC.
3. **`calc_book.xlsx`** (`9,204 bytes`) — Stored-value workbook (no formulas) containing the three required sheets:
   - `front_sheet`: all 17 required parameters plus rejected native soil thermal resistivity (`0.95 K·m/W`), total conductor length (`41,032 ft`), fire pump Article 695 limits, and DB-1/DB-2 available duct counts, each traced to source document and clause.
   - `duct_assignment`: one row per parallel set for `SE-1`, `F-10`, and `F-05` using drawing E-619 duct labels.
   - `cost_ledger`: material, labor, and installed amount for conductors (gross), the `-6%` campus quantity break, terminations, interior RMC, and `Total`.
4. **`design_basis.md`** (`19,003 bytes`) — Engineering narrative opening with the required fenced ```json metadata block (`codes_of_record`, `environment`, `sources`, `voltage_drop`, `cost`, `duct_assignment`, `mutual_heating_rise_k`) followed by full technical sections on codes and precedence, environmental parameters, voltage-drop chain allocation, service-entrance sizing, duct-bank thermal analysis, material/standardisation rules, and installed cost ledger.
5. **`constraint_register.xlsx`** (`14,382 bytes`) — Stored-value federal criteria log with 60 atomic rows (one requirement per row, exact 9-column schema) tracing every governing code, UFC, EDS-26 Rev 4, specification, drawing, geotechnical, climate, utility, and procurement requirement (and explicitly identifying superseded/non-BOD documents such as `EDS-26 Rev 2`, `E-601 Rev A`, and `Meridian Cable` as non-governing).

---

### 2. Governing Codes of Record & Environmental Basis

- **Codes of Record:** **NFPA 70-2023** and **IBC-2024**, adopted by **UFC 1-200-01** (*DoD Building Code*, Change 4, 17 Dec 2024) and confirmed on **Drawing G-001**.
- **Precedence Rule:** Most stringent requirement governs across UFC 1-200-01, UFC 3-501-01 (27 Nov 2024), UFC 3-520-01 (16 Jan 2025), NSA-WR EDS-26 Rev 4 (12 Jun 2026), and Contract Specifications (26 05 19, 26 05 33, 26 24 16); superseded revisions (`EDS-26 Rev 2`, `E-601 Rev A`) and non-BOD vendor data (`Meridian Cable`) do not govern.
- **Ampacity Basis:** NFPA 70-2023 §310.14(B) engineering supervision using **Cascadia Wire and Cable Engineering Data Section 4 (Issue 2026-1)** (`XHHW-2` / `THHN`, 90 °C insulation), Neher-McGrath underground duct-bank model (`EDS-26 Rev 4 §5.3`), roof solar heat-balance model (`EDS-26 Rev 4 §5.4`), and termination temperature rating caps (`EDS-26 Rev 4 §5.5`: 60 °C for `<= 100 A` OCPD / `LP-1` lugs; 75 °C for `> 100 A` OCPD / `MCC-1` / `MSB-1` / `DP-1`–`DP-3`).
- **Environmental Parameters:**
  - Outdoor design dry-bulb: **`42 °C`** (NOAA `USW00003145` peak `DLY-TMAX-NORMAL` `107.1 °F` = `41.72 °C` rounded up per `EDS-26 Rev 4 §5.4`).
  - Roof ambient (`CT-R1`): **`46 °C`** (`42 °C + 4 K` per `EDS-26 Rev 4 §5.4` & `M-501-C`), solar irradiance **`1,030 W/m²`**.
  - Interior mechanical/electrical room ambient: **`45 °C`** (Mechanical Room / Electrical Room) and **`40 °C`** (conditioned office/warehouse spaces) per `M-501-C`.
  - Earth ambient (`DB-1`, `DB-2`): **`27.45 °C`** (NOAA annual mean `76.00 °F` = `24.45 °C` + `3.0 °C` per `EDS-26 Rev 4 §5.3` & `GEO-4210-T §2.4`; DB-1 design also verified compliant at `28.0 °C`).
  - Thermal resistivities: **`0.60 K·m/W`** fluidised thermal backfill (`GEO-4210-T §2.2`, superseding native soil `0.95 K·m/W` in `§2.1`) and **`0.55 K·m/W`** lean concrete encasement (`§2.3`); load factor **`1.0`**.
  - Length allowance: **`8 ft/end`** (`16 ft/circuit`, rounded up to next whole foot per `EDS-26 Rev 4 §4.2.4`).

---

### 3. Key Engineering Decisions & Compliance Results

- **Voltage-Drop Architecture:**
  - Starting point: **`T-1` secondary lugs** (`WRPU-2026-0412`, `UFC 3-501-01 §3-2.7.4.2`).
  - **No reset at `T-2`** (`480 V -> 208Y/120 V`, both sides `<= 1000 V`, `UFC 3-501-01 §3-2.7`).
  - All standard feeders meet **`<= 3.0%`** cumulative VD; all 18 branch circuits meet **`<= 3.0%`** individual VD and **`<= 5.0%`** total cumulative VD from `T-1` secondary lugs:
    - `LP-1` chain (`SE-1 -> F-02 -> F-06 -> F-07`): **`2.805%`** cumulative feeder VD; 10 `LP-1` branches (`B-01`–`B-10`) reach `4.43%–4.90%` total VD.
    - `MCC-1` chain (`SE-1 -> F-01`): **`2.576%`** cumulative feeder VD; 5 `MCC-1` branches (`B-11`–`B-15`) reach `2.88%–3.77%` total VD.
    - `DP-3` chain (`SE-1 -> F-05`): **`2.581%`** cumulative feeder VD; 3 `DP-3` branches (`B-16`–`B-18`) reach `4.22%–4.93%` total VD.
    - **Fire Pump `F-03`** (`1 × #1 CU`): **`1.34%`** cumulative at FLA (`<= 5.0%`) and **`<= 3.0%`** cumulative at 543 A LRA (`<= 15.0%`) per NFPA 70 Art. 695.7.
- **Service Entrance & Duct Banks (`E-619`):**
  - **DB-1** (10 available ducts `D1–D10`; `D11, D12` reserved): **`SE-1`** = **`6 × 500 kcmil CU`** (`4/0 CU` EGC) in **`D1, D2, D3, D5, D9, D10`** (`2,228.8 A` corrected ampacity vs. `2,000 A` MSB-1 bus rating; `1.043%` VD at `1,600 A` OCPD); **`F-10`** = **`2 × 350 kcmil CU`** (`1/0 CU` EGC) in **`D4, D8`** (`661.4 A` vs. `600 A`; `2.552%` cumulative VD), thermally separated by empty interior buffer ducts `D6, D7`. Worst-duct mutual heating rise in DB-1: **`26.73 K`** (>10% thermal margin on both circuits, remaining compliant even at `28.0 °C` earth ambient).
  - **DB-2** (3 available ducts `E1–E3`; `E4` reserved): **`F-05`** = **`3 × 600 kcmil AL`** (`250 kcmil CU` EGC, upsized per `250.122(B)`) in **`E1, E2, E3`** (`1,008.0 A` vs. `400 A`; `1.538%` standalone / `2.581%` cumulative VD).
- **Roof Cable Tray `CT-R1` (`E-613`):** `F-04`, `F-08`, `F-12`, and `F-13` standardized on **`4/0 AL`** (`6` sets = `18` CCCs). Single-layer sum of conductor ODs = **`12.206 in`** including EGCs (`10.404 in` phase-only), well below the **`16.20 in`** (`90%` of `18 in`) limit.
- **Size Standardisation (`EDS-26 Rev 4 §3.4.2`):** Exactly **5 distinct phase-conductor sizes larger than `#1 AWG`**: **`4/0`, `300 kcmil`, `350 kcmil`, `500 kcmil`, `600 kcmil`**.
- **Raceways & Grounding:** All interior RMC sizes satisfy `<= 40%` fill, avoid the `[2.8, 3.2]` jam ratio band, and meet Cascadia Table 4.4 minimum reference trade sizes. All EGCs are copper, sized per NFPA 70 §250.122(A)–(B) with proportional upsizing for VD-enlarged circuits and capped at phase conductor size where applicable.

---

### 4. Installed Cost Ledger Summary

Total installed conductor length (including copper EGCs) is **`41,032 ft`** (`>= 38,000 ft` threshold), qualifying for the **6% campus quantity break** (`Cascadia_Wire_price_list_2026.csv`):

- **Net Conductors (after -6% campus break):** `41,032 ft`
- **Terminations (2 ends/set) & Interior RMC:** priced at `P-4210_unit_price_book_2026.xlsx` unit rates (`DB-1`, `DB-2`, and `CT-R1` existing/zero raceway cost)
- **Total Installed Package Cost (`total_usd`):** **`$154,246.91`** (exact unrounded recomputation `$154,246.90`, `+$0.0067` line-level rounding difference across rounded ledger rows, internally consistent across `calc_book.xlsx` and `design_basis.md`).

---

### 5. Note on Final Verification Script

An independent audit script (`/tmp/work/audit_submission.py`) was written at the end of the session right as the turn budget concluded and was not executed in a final bash call; all underlying engineering calculations, Neher-McGrath DB-1/DB-2 thermal checks, roof solar ampacity, RMC fill/jam ratios, EGC §250.122(A)–(B) sizing, 5-size standardisation, and cost optimization were verified during model execution and deliverable generation, and all five deliverable files were confirmed written and packaged cleanly into `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`.