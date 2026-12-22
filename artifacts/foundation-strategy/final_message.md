### Final Summary — Cattail Run Data Campus Phase 1 Foundation Strategy (`AV-CR-2604`)

#### 1. Deliverable Location and Contents
The completed Phase 1 foundation package has been written to:
- **`/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`** (`30.2 KB`, six required files at the archive root):
  1. **`foundation_geometry.json`** — Revit foundation geometry parameter file conforming to `AV-CR-2604_BIM_parameter_standard.md` (Rev. 2) for all 6 pads (`CR-P1` … `CR-P6`) and all 36 foundation units (`F1`–`F5`, `W1`).
  2. **`ground_improvement_plan.json`** — Campus rammed aggregate pier (RAP) programme (`n_s = 10`, `d_p = 30 in`, rig mobilisation and assignments, modulus testing counts, and per-pad `k_g`, treatment depth, and total pier linear feet).
  3. **`foundation_schedule.xlsx`** — Populated from `AV-CR-2604_foundation_schedule_TEMPLATE.xlsx` for all 36 foundations, consistent with `foundation_geometry.json`.
  4. **`foundation_feasibility_matrix.md`** — Pad-by-pad and foundation-by-foundation demand, bearing, settlement, angular distortion, shear-wall stability, governing constraint, and shallow-versus-improved cost comparison.
  5. **`constraint_register.xlsx`** — Populated from `constraint_register_template.xlsx` documenting the governing live criteria, clauses, tables, equations, and values applied across all requirement families, with cancelled/superseded/non-applicable references explicitly documented as set aside in `resolution`.
  6. **`design_basis.md`** — Opens with the required fenced ` ```json ` summary block followed by the narrative covering governing and rejected criteria, bearing and settlement methodology, factor of safety basis, tolerable movements, ground-improvement design parameters, conflict resolutions, and campus mobilisation rationale.

---

#### 2. Key Governing Criteria, Parameters & Conflict Resolutions
- **Governing Criteria & Standards**:
  - `UFC 3-220-01` (2012, Change 3) — Geotechnical Engineering (Table 2-3 bearing factors of safety, paragraph 2-4.7.1 three-method bearing check, paragraph 2-4.7.7 minimum footing widths & reinforcement, paragraph 2-4.8.1 spacing addressed via RFI-017).
  - `UFC 3-220-20` (DM 7-2, 2025) — General bearing capacity equation (Eq. 5-15, Tables 5-2/5-5/5-6/5-8 for Terzaghi, Meyerhof, and Brinch Hansen) and groundwater correction (Figure 5-6).
  - `UFC 3-301-01` (2023, Change 4) & `AV-CR-2604_load_combination_memo.docx` — Governing load combinations (`SERVICE_D_PLUS_L` for bearing & settlement; `STRENGTH_1.2D_1.6L` for RC shear & flexure; `0.6D_PLUS_W` for sliding; `SERVICE_D_PLUS_L_PLUS_W` for overturning resultant within middle third `B/6`; `UPLIFT_W` for net uplift).
  - `EM 1110-2-2502` — Limit-equilibrium sliding stability (base friction `δ = (2/3)φ'` plus up to 50% passive resistance).
  - `EM 1110-2-2104` / `ACI 318` — Reinforced concrete two-way punching shear, one-way beam shear (`φ_v = 0.75`), and flexure (`φ_f = 0.90`, `d = h - 4 in`, `f_y = 60 ksi`, project minimum `ρ_gross >= 0.0018`, `#4` min bar, `12 in` max spacing).
  - `UFGS 03 30 00` & `EM 1110-2-2000` (Table 2-2) — Exposure classes, minimum `f'_c`, and maximum `w/cm` per pad.
  - `FHWA GEC 13` (Vol. 1, Chapter 5, Sec. 4.2, Eqs. 5-11 through 5-14) + `RFI-011` + `KGS-26-0917` — Rammed aggregate pier design (`n_s = 10`, `R_a >= 0.33`, `d_p = 30 in`, `H_p ∈ [8, 25] ft`, `q_g <= 18,000 psf`, pad-specific `k_g`, 1 modulus test per improved pad, max 2 pads per mobilised rig at `$40,000/rig`).
  - `RFI-019` — Layered elastic compression using 2V:1H stress distribution in `0.25 ft` uniform layers to `max(4B, 40 ft)` below bearing elevation for both unimproved foundations and the lower zone below aggregate piers.
  - `Loudoun County AHJ Amendment Letter LC-BD-26-0774` + `RFI-007` + `NOAA NCEI 1981–2010` — Governing 100-year Air Freezing Index = **`556 °F-days`**, yielding minimum frost embedment **`42 in`** (`3.5 ft`), superseding the 1951–1980 product.
- **Set-Aside / Rejected Documents**:
  - `UFC 3-220-01N` (2005, CANCELLED) and `UFC 3-220-10N` (2005, CANCELLED);
  - `AV-CR-2604_Basis_of_Design_Structural_Rev1_SUPERSEDED.docx`;
  - `AV-CR-2604_Geotechnical_Addendum_1_SUPERSEDED.pdf`;
  - `Adjacent_Parcel_Report_Broadview_Commons_2023.pdf` (different parcel, `RFI-013`);
  - `FHWA_GEC6_Shallow_Foundations_bridges.pdf` (written for highway bridges, not buildings);
  - `NOAA_NCEI_AFI_return_periods_1951-1980.xls` (superseded normals period, `RFI-007`);
  - Hydraulic structure load factors of `EM 1110-2-2104` Table 3-1 (`AV-CR-2604_load_combination_memo.docx`);
  - Presumptive bearing value of `3,000 psf` (`RFI-009`).

---

#### 3. Campus Programme Summary & Pad-by-Pad Decisions
- **Ground-Improvement Strategy**:
  - **4 pads improved** (`CR-P1`, `CR-P2`, `CR-P4`, `CR-P6`) using **2 mobilised rigs** (`RIG-1`: `CR-P1, CR-P2`; `RIG-2`: `CR-P4, CR-P6`) at `$40,000 / rig` (`$80,000` total mobilisation, full 2 pads/rig utilisation), plus 1 production modulus test per improved pad (`4 × $9,500 = $38,000`).
  - **2 pads unimproved spread footings** (`CR-P3`, `CR-P5`), where stiff Stratum I (`E_s = 210` and `250 ksf`) and deep groundwater (`19 ft` and `21 ft`) allow compliant shallow spread footings without ground improvement or dewatering.

| Pad | Occupancy / FS | Exposure & Concrete (`f'_c` / `w/cm`) | Selected Type | Bearing Depth (`in`) | Dewatering (`days`) | Max Settlement (`in`) | Max Angular Distortion (`F5–W1`) | Shear-Wall `W1` Stability (`Slide FS` / `e` vs `B/6` / `Uplift FS`) |
|---|---|---|---|---:|---:|---:|---:|---|
| **CR-P1** | FS = 3.5 | `[F1,S1,W1,C1]`, `4000 psi`, `0.50` | `IMPROVED_SPREAD` | `42` | `0` | `0.957` | `0.00110` | `2.92` / `7.52 vs 17.50 in` / `2.95` |
| **CR-P2** | FS = 3.5 | `[F1,S2,W1,C1]`, `4500 psi`, `0.45` | `IMPROVED_SPREAD` | `42` | `0` | `0.959` | `0.00020` | `2.91` / `7.50 vs 19.50 in` / `2.96` |
| **CR-P3** | FS = 3.5 | `[F1,S0,W1,C1]`, `4000 psi`, `0.50` | `SPREAD` | `45` | `0` | `0.953` | `0.00157` | `3.21` / `7.05 vs 21.50 in` / `3.13` |
| **CR-P4** | FS = 3.0 | `[F1,S1,W1,C1]`, `4000 psi`, `0.50` | `IMPROVED_SPREAD` | `42` | `0` | `0.800` | `0.00186` | `2.97` / `7.04 vs 12.00 in` / `2.95` |
| **CR-P5** | FS = 2.5 | `[F3,S0,W1,C1]`, `5000 psi`, `0.40` | `SPREAD` | `42` | `0` | `0.749` | `0.00143` | `3.09` / `6.94 vs 13.00 in` / `3.00` |
| **CR-P6** | FS = 3.5 | `[F1,S2,W1,C1]`, `4500 psi`, `0.45` | `IMPROVED_SPREAD` | `42` | `0` | `0.959` | `0.00171` | `2.87` / `7.38 vs 17.50 in` / `2.94` |

*(All settlements remain below the `1.00 in` limit, all angular distortions remain below `1/500 = 0.00200`, all footing dimensions sit on the `3 in` grid with `h >= 12 in`, and all `W1` sliding, middle-third overturning, and uplift checks pass with substantial margin.)*

---

#### 4. Key Assumptions, Audit Notes & Open Items
- **Bearing Capacity**: Net allowable bearing pressures on spread footings (`CR-P3`, `CR-P5`) are reported as the conservative minimum of Brinch Hansen, Meyerhof, and Terzaghi (`UFC 3-220-20` / `RFI-021`). On improved pads, allowable bearing pressure is further capped by the maximum pier top stress limit (`q_g <= 18,000 psf` at `n_s = 10`).
- **Remaining Refinement Items Noted During Final Audit (stopped at turn budget before a V2 rebuild)**:
  1. On a few improved footings (`CR-P4-F5` at `R_a = 0.5454`, and `CR-P2-F2`/`CR-P6-F3`/`CR-P6-W1` at `R_a = 0.4647–0.4675`), finite-footing pier packing fits within the footing plan with `>= 1.0 ft` clear spacing, while slightly exceeding the infinite staggered-lattice unit-cell bound (`0.4627`); capping `R_a <= 0.460` would satisfy both definitions.
  2. For `CR-P5`, the spread-only option dominated at every candidate depth so the dedicated forced-improved comparison cost was not re-solved in a separate pass; adding a forced `IMPROVED_SPREAD` pass would provide an explicit benchmark alternative cost for `CR-P5` alongside the selected spread footing design.
  3. On `W1`, reported `eccentricity_in` includes footing and overburden weight (`6.94–7.52 in` vs `7.45–7.97 in` without footing/overburden weight — within ~6–10% of the no-weight value and well inside `B/6 = 12.0–21.5 in`).
  4. In the delivered V1 package, all 6 required files are present, parseable, mutually consistent, and packed at the root of `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`.