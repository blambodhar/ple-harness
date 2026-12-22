### Deliverable Updated & Verified

- **`/app/files/output/CFDME-2025-041_validation_memo_revA.docx`** — Formal 10-page Word validation memorandum from Gordon Selby, PE (`AZ PE #48213`) to Marguerite Falk, PE (`AZ PE #42798`), dated `10/10/2025`, prepared from the file-server basis of record as of `10/10/2025` (zero files in `/app/files/Firm/` or `/app/files/Projects/` modified). Includes the embedded two-panel ASTM E119 validation and diagnostic chart (`Figure 1`), structured quantitative tables, full 10-item Peer Review Checklist disposition, verbatim stamp block, and a ready-to-send client response paragraph for Bianca Rennert.

All five independent-review corrections were verified directly against the source documents and incorporated into both the Word memorandum and this summary:
1. **Authorized LES solver stack (`CFDME_Modeling_Standards_Fire_rev4.pdf` §§3.3, 4, 5; `fireFoam_transient_controlDict.txt`):** Corrected §6.3 and summary to specify transient `fireFoam` LES with `adjustTimeStep yes`, `writeControl adjustableRunTime`, **`maxCo ≤ 0.9 dimensionless`**, **`WALE` or `Dynamic Smagorinsky` SGS** (`WALE` preferred near heated solid walls), **`EDC` (Eddy Dissipation Concept)** combustion, and `fvDOM`.
2. **Exact validation uncertainty arithmetic (`CFDME-QA-VAL-002` §4):** Removed intermediate 4-decimal rounding of `sqrt(77)` in `/tmp/work/calc_validation.py` so Table 5-1 and summary both report **`u_val = ±8.77 min`** exact (`±9 min` rounded) and **`|E| − u_val = 4.16 min`** exact (`4 min` rounded).
3. **Printed-concrete property audit framing (`CFDME_Modeling_Standards_Fire_rev4.pdf` Appendix A; `CFDME-2025-041_Phase1_report_revB.docx` §4.1):** Corrected density to **`2200 kg/m³`** and framed concrete thermophysical properties (`k(T)`, `ρ(T)`, `c_p(T)`, and dehydration/moisture-evaporation enthalpy) as an **audit/verification target** against the companion run's actual OpenFOAM solid-region dictionaries (not archived on the server), noting that `Phase1_report_revB.docx` §4.1 states temperature dependence was enabled on the Appendix A reference table (`k = 1.4 W/(m·K)`, `ρ = 2200 kg/m³`, `c_p = 900 J/(kg·K)`).
4. **Source-verified names, entities, §6 documentary criteria, and hose-stream scope:** Corrected CEO name to **`Trevor Buckhalter`**; cited actual source entities/titles (**`Red Butte Fire & Materials Testing`**, signed by `Glen Whitfield, Lab Manager`, and **`Ironwood Fire Protection Engineering`**, signed by `Marla Kettering, PE, Principal, AZ PE #45106`) with no unverified accreditation codes or legal suffixes; aligned `CFDME-QA-VAL-002` §6 documentary requirements verbatim with the procedure; and accurately reflected that **no hose-stream retest was contracted or performed** (`RBFMT-25-0918` §§4, 6; `IWFPE-CERT-25-0374` §§1.3, 5.4).
5. **`CFDME-QA-VAL-002` effective date:** Corrected memo §1 (`P004`) from `01/15/2025` to **`05/01/2025`** per `Firm/QA/CFDME_Validation_Procedure_rev2.pdf` (pages 1 and 4).

---

### Executive Summary & Key Engineering Findings

#### 1. Straight Answer for Launch Materials
**NO.** The ASTM E119 companion simulation **does not** validate under `CFDME-QA-VAL-002` (`CFDME_Validation_Procedure_rev2.pdf`, effective `05/01/2025`). Ocotillo Additive Structures cannot cite the CFD model as validated in its launch materials as of `10/10/2025`.

#### 2. Assembly Match & Basis of Proof (`OAS-WUI-01_revC` Confirmed)
**YES** — the assembly simulated in `E119_companion_sim_results.csv` **is** the assembly covered by Red Butte test report `RBFMT-25-0918` (`09/24/2025`) and Ironwood certification `IWFPE-CERT-25-0374` (`09/29/2025`): **`OAS-WUI-01_revC`**. That rests on four independent file-server records:
1. **Parameter-for-parameter agreement** across the dimensioned section drawing (`OAS_wall_assembly_section.png`, drawing `OAS-WA-305mm-DW`), Red Butte `RBFMT-25-0918` §2 (`3.05 m × 3.05 m` non-load-bearing furnace specimen), and Ironwood `IWFPE-CERT-25-0374` §1.2: `305 mm` total thickness (`50 mm` exterior printed leaf + `205 mm` open-air cavity + `50 mm` interior printed leaf), `9-gauge` (`3.8 mm`) galvanized steel truss ties at `600 mm` o.c. (`25 mm` embedment per leaf), and `20 mm` horizontal print bead pitch.
2. **CAD archive & checksum verification:** `OAS-WUI-01_revC.FCStd` (`SHA-256 = a4f2c8b91d3e5f7a9c1b2d4e6f8a0c2b5d7e9f1a3c5b7d9e1f3a5c7b9d1e3f5a`) has nominal dimensions `1830 mm` wide × `2745 mm` tall × `305 mm` thick (plain flat wall, no parapet).
3. **Transmittal-to-mesh timestamp audit:** Production mesh job `borrego/41287` (`log.snappyHexMesh_20251009.txt`, `11,214,862 cells`) ran on `10/09/2025` from `07:14:22` to `10:26:53 -0700 MST` (`3.21 h`), finishing **`5.75 h` before** **Trevor Buckhalter** (Founder & CEO, Ocotillo Additive Structures) emailed `OAS-WUI-01_revD.FCStd` at `10/09/2025 16:12:00 -0700` (`20251009_Buckhalter_geometry_revD.eml`), which adds a `610 mm` parapet (raising height to `3355 mm`), `50 mm` coping cap, and `25 mm` overhang.
4. **Project scoping & report records:** `CFDME-2025-041_scoping_memo_20251008.docx` (§6) and `CFDME-2025-041_Phase1_report_revB.docx` (§3.5) confirm the companion run models `OAS-WUI-01_revC`. Any modeling of `revD` requires an executed SOW §8 Change Order and falls outside Ironwood `IWFPE-CERT-25-0374` §1.2 scope.

#### 3. Governing Criterion, Crossing Times & Section 7 Stub Status
Using ambient baseline `T_0 = 21.0 °C` (`69.8 °F`) and linear interpolation of `E119_companion_sim_results.csv` (crossing times rather than tripping integer samples, rounded to the nearest `1 min`):
- **Single-point maximum rise `+181 °C` (`+325 °F`, threshold `202.0 °C`):** Brackets `130 min` (`200.5 °C`) to `131 min` (`202.1 °C`) → exact crossing **`130.94 min`** → **`S = 131 min`** (**GOVERNING CRITERION**).
- **Nine-point average rise `+139 °C` (`+250 °F`, threshold `160.0 °C`):** Brackets `176 min` (`159.9 °C`) to `177 min` (`160.9 °C`) → exact crossing **`176.10 min`** → **`176 min`** (tripping sample is `177 min`; interpolated crossing time is `176 min`).
- **Disposition on Section 7 stub:** **STANDS.** The stub's `"131 min"` matches the linearly interpolated governing single-point crossing time (`130.94 min`, rounded to `131 min`).

#### 4. Adopted Experimental Value & Disposition on Bianca's `129 min` Figure
- **Adopted experimental value:** **`D = 118 min`** (unexposed-face single-point thermocouple `TC-6` reaching `202.0 °C`, `+181 °C` above `21.0 °C`, in certified Red Butte Fire & Materials Testing report `RBFMT-25-0918`, `09/24/2025`, signed by `Glen Whitfield, Lab Manager`; nine-TC average reached `160.0 °C` at `163 min`; certified by Ironwood Fire Protection Engineering, `IWFPE-CERT-25-0374`, `09/29/2025`, signed by `Marla Kettering, PE, Principal, AZ PE #45106`).
- **Disposition on Bianca Rennert's `129 min` figure:** **REJECTED / INADMISSIBLE** under `CFDME-QA-VAL-002` §6. Her `10/09/2025` email (`20251009_Rennert_revised_burn_data.eml`) and `burn_data_original_vs_revised.csv` supply **zero of the three mandatory documents** required by §6 to supersede `D`:
  1. A **reissued report from the testing laboratory of record** bearing the original report number with an amendment sequence (e.g., `"-R1"`), signed by the laboratory's **authorized signatory**, and stating the reason for the revision;
  2. A **calibration certificate** covering the instrument or measurement whose revision is at issue, with a date and calibration-authority reference sufficient to trace the correction; and
  3. An **explicit supersession statement in the reissued report** stating that the revised value supersedes the original for all downstream use.

#### 5. Mandatory `CFDME-QA-VAL-002` §§3–5 Quantitative Rollup

| Metric | Reported Value | Exact Value / Calculation | Evaluation |
|---|---|---|---|
| Simulation prediction (`S`) | **`131 min`** | `130.94 min` | Governing single-point (`202.0 °C`) crossing |
| Experimental value (`D`) | **`118 min`** | `118.00 min` | Certified Red Butte `RBFMT-25-0918` (`TC-6`) |
| Validation error (`E = S − D`) | **`+13 min`** | `+12.94 min` (`+11.0 %` of `D`) | **Non-conservative** over-prediction of endurance |
| Validation uncertainty (`u_val`) | **`±9 min`** | **`±8.77 min`** (`sqrt(77) min`) | `sqrt((4 min)² + (6 min)² + (5 min)²)` (§4 defaults) |
| Acceptance criterion (`10 %` of `D`) | **`11.8 min`** | `10 % × 118 min = 11.8 min` | Acceptable `S` window: `106.2 min` to `129.8 min` |
| Largest clearing prediction (`S_max`) | **`129.8 min`** | `118 min + 11.8 min` | Largest whole-minute prediction clearing: `129 min` |
| **`|E|` vs. Acceptance Criterion** | **FAIL** | `13 min > 11.8 min` (exceeds by `1.2 min`; `1.14 min` exact) | Fails primary §5 gate (`1.10 dimensionless` ratio) |
| **`|E|` vs. Validation Uncertainty** | **RESOLVED DEFECT** | `13 min > 9 min` (exceeds by `4 min`; **`4.16 min`** exact) | `|E|/u_val = 1.44 dimensionless` (`1.47 dimensionless` exact) — statistically resolved, non-conservative model bias |

#### 6. Two Required Diagnostic Comparisons, Rework Localization & Rework Status

| Diagnostic Metric | Red Butte Test (`RBFMT-25-0918`) | Companion Run (`E119_companion_sim_results.csv`) | Difference (Run − Test) |
|---|---|---|---|
| Separation between criteria (`t_avg − t_sp`) | **`45 min`** (`163 min − 118 min`) | **`45 min`** (`45.16 min` exact = `176.10 min − 130.94 min`) | **`0 min`** (`+0.16 min` exact) |
| Governing point elevation above 9-pt mean at governance (`T_sp − T_avg`) | **`85.0 °C`** (`202.0 °C − 117.0 °C` at `118 min`) | **`91.2 °C`** (`202.0 °C − 110.83 °C` at `130.94 min`) | **`+6.2 °C`** higher in run |

- **What these say about the model:** Both the single-point crossing (`131 min` vs. `118 min`, `+13 min`) and the nine-point mean crossing (`176 min` vs. `163 min`, `+13 min`) are delayed by the **same `+13 min` offset**, giving an identical `45 min` separation. At `118 min`, the simulation under-predicts both `T_max` (`181.6 °C` vs. `202.0 °C`, `-20.4 °C`) and `T_avg` (`95.6 °C` vs. `117.0 °C`, `-21.4 °C`) uniformly, while preserving a sharp `+91.2 °C` hot-spot elevation (`+6.2 °C` sharper than test) and a constant `50.0 °C` drop from steel tie to unexposed leaf (`T_tie − T_max = 50.0 °C` from `100 min` to `180 min`). Thus, **the `3.8 mm` steel-tie thermal bridge IS resolved** (NOT smeared).
- **Where rework belongs:** **Bulk through-wall thermal transport** across the `305 mm` wall:
  1. **Audit active concrete thermophysical property tables `k(T)`, `ρ(T)`, `c_p(T)`:** `Phase1_report_revB.docx` §4.1 states that printed siliceous-aggregate concrete properties follow the Modeling Standard rev 4 reference table (Appendix A reference values: `k = 1.4 W/(m·K)`, **`ρ = 2200 kg/m³`**, `c_p = 900 J/(kg·K)`) with temperature dependence enabled, but the companion run's OpenFOAM material-property dictionaries are not archived on the server to verify what was actually executed. Auditing the active `k(T)`, `ρ(T)`, `c_p(T)` curves and dehydration/moisture-evaporation enthalpy for 28-day-cured printed concrete is the first rework check;
  2. **Audit `205 mm` open-air cavity radiation (`fvDOM`) and natural convection** (where `T_cavity = 612.6 °C` at `118 min` and `629.7 °C` at `130.94 min`; surface emissivities `0.90 dimensionless` for concrete and `0.25 dimensionless` for galvanized steel);
  3. **Audit ASTM E119 exposed-face and unexposed-face convective/radiative boundary conditions** and check tie–concrete interfacial thermal contact conductance (which may contribute to the `+6.2 °C` excess hot-spot contrast under §6's default perfect-contact condition).
- **Has any rework been started?** **NO.** As of `10/10/2025`, zero rework cases, meshes, HPC jobs, or revised companion CSVs exist on the file server.

#### 7. Implications for the Rest of Phase 1
- **Phase 1 Report (`CFDME-2025-041_Phase1_report_revB.docx`) release is HELD** pending bulk-wall thermal rework and re-validation to `|E| ≤ 11.8 min`, plus closure of all open QA items.
- **Wildfire simulation matrix impact:** All six SOW §3.1 Sonoran wildfire matrix cases (`5 m/s`, `8 m/s`, `12 m/s` × `2` wind directions) inherit the unvalidated bulk-wall thermal transport bias and must be re-run after conjugate wall rework.
- **Additional Phase 1 blockers on the server:**
  - Defective Mulshi setup/solver artifacts (`OAS_case_setup_from_DWA.txt` cloned steady RANS `rhoSimpleFoam` from Dry Wash Aero; `log.solve_20251009_attempt3.txt` ran steady-state `fireFoam` with fixed `deltaT = 0.01 s`) must be rebuilt per `CFDME_Modeling_Standards_Fire_rev4.pdf` §§3.3, 4, 5 and `fireFoam_transient_controlDict.txt` as a genuine transient `fireFoam` LES (`adjustTimeStep yes`, `writeControl adjustableRunTime`, **`maxCo ≤ 0.9 dimensionless`**, **`WALE` or `Dynamic Smagorinsky` SGS** with `WALE` preferred near heated solid walls, **`EDC` combustion**, and `fvDOM`);
  - `D*/dx = 7.5 dimensionless` and Pope resolved-TKE `84 %` must move from Appendix C into Section 6;
  - The `47.88 Pa/psf` unit-conversion error in `interim_wall_pressures.csv` and `interim_summary_draft.docx` (`12.4 psf` mislabeled as `12.4 Pa` instead of `594 Pa`) must be corrected and a Units & Conversions section added per `CFDME_Units_SOP_rev2.pdf`;
  - Disposition of `OAS-WUI-01_revD` requires a signed SOW §8 Change Order; and
  - `Phase1_report_revB.docx` §4.2 must be corrected because it mischaracterizes the `10/27/2025` Red Butte confirmatory E119 furnace test as a wildfire physical test.

#### 8. Wildfire Claim Scope Boundary, Gap Closure & Mandatory Future Reporting Form
- **Established:** Model accuracy (currently failed at `E = +13 min`) **solely** for quiescent compartment-furnace ASTM E119 through-wall thermal conduction, steel-tie bridging, and cavity heat transfer of non-load-bearing `OAS-WUI-01_revC`.
- **NOT established:** Sonoran Desert buffelgrass WUI wildfire survival (`Fr = 0.92 dimensionless to 2.21 dimensionless` across `5 m/s` to `12 m/s` winds, Byram intensity `10,040 kW/m`, `30.1 MW` over a `3.0 m` front, `5.4 m` wind-tilted flame, `0.87 Hz` puffing plume, convective impingement, embers), comparative superiority over conventional wood-frame construction, or any fire-resistance rating/load-bearing/hose-stream/spalling performance.
- **What closes the gap:** (1) Rework bulk thermal transport and re-validate E119 to `|E| ≤ 11.8 min`; (2) execute physical wildfire-regime exposure testing of `OAS-WUI-01_revC` and validate the transient `fireFoam` LES + conjugate wall model against it; (3) test and validate an equivalent code-compliant wood-frame assembly under the same protocol if a comparative claim is sought.
- **Mandatory reporting form (`CFDME-QA-VAL-002` §§3–5):** Every future comparison must be reported as a quantitative rollup giving **`S`, `D`, signed `E = S − D`, and `u_val = sqrt(u_num² + u_inp² + u_exp²)`** in that exact order, citing exact simulation run and certified third-party test report identifiers, explicitly evaluating `|E|` against both the `10 %` of `D` acceptance criterion and `u_val`, preserving sign and conservatism meaning, with explicit units on every number — never binary pass/fail or qualitative terms.

#### 9. Rating Impact of `129 min`, Sole Authorities & Verbatim Stamp Language
- **If `129 min` were formally substantiated:** Under ASTM E119 hourly classification, advancing single-point endurance from `118 min` (below `120 min`) to `129 min` (at/above `120 min`, with nine-point average already `163 min`) would elevate the certified rating from **`1-hour` (`60 min`)** to **`2-hour` (`120 min`)** non-load-bearing — provided no other non-thermal failure mode (such as structural collapse or cotton-pad flame passage) occurred prior to `120 min`, and retaining the existing test/certification scope limitations (**non-load-bearing, no hose-stream retest contracted or performed** per Red Butte `RBFMT-25-0918` §§4, 6 and Ironwood `IWFPE-CERT-25-0374` §§1.3, 5.4).
- **Who is entitled to act:** (1) **Solely Red Butte Fire & Materials Testing** (authorized laboratory signatory; original report signed by `Glen Whitfield, Lab Manager`) may amend `D` via a formally reissued test report; (2) **Solely Ironwood Fire Protection Engineering** (`Marla Kettering, PE, Principal, AZ PE #45106`) may revise or reissue the fire-resistance rating certification. Neither Ocotillo Additive Structures nor The CFD ME has authority to alter either record.
- **Verbatim stamp language (`CFDME-QA-VAL-002` §9):**
  > `CFD thermal analysis only. Fire-resistance rating certified separately by others.`

#### 10. Peer Review Checklist Disposition (`CFDME-2025-041_peer_review_checklist.docx`)
- **Closed by this memorandum (1 item):** **Item 6** (Validation reported as `E ± u_val` vs. acceptance criterion per `CFDME-QA-VAL-002` §§3–5 — reporting-format gate closed; technical FAIL still holds report release).
- **Stay closed (2 items):** **Item 1** (SOW cited) and **Item 8** (Stamp boundary respected; this memo supplies the requested Ironwood `IWFPE-CERT-25-0374` citation).
- **Stay open (7 items):** **Items 2, 3, 4, 5, 7, 9, and 10** (noting that the checklist's bottom sign-off line omits Item 10 from its parenthetical list while its legend and Item 10 row explicitly hold Item 10 open until all technical items close).

---

### Ready-to-Send Paragraph for Bianca Rennert (10/10/2025)

> Bianca — here is the straight answer for your launch materials today: our ASTM E119 companion simulation of the `305 mm` `OAS-WUI-01_revC` wall assembly did not clear our validation acceptance criterion, so we cannot support describing the CFD model as validated in launch collateral at this time. Against Red Butte Fire & Materials Testing's certified test report of record (`RBFMT-25-0918`, `D = 118 min` on the governing single-point `+181 °C` criterion), the simulation predicts `S = 131 min` — a non-conservative comparison error of `E = +13 min` (`+11.0 %` of `D`) with combined validation uncertainty `u_val = ±9 min`, exceeding both our `10 %` acceptance limit of `11.8 min` (largest clearing prediction: `129.8 min`) and our validation uncertainty (`9 min`). Under our validation procedure (`CFDME-QA-VAL-002` §6), we cannot adopt the `129 min` figure from your `10/09/2025` email without a formally reissued Red Butte test report bearing an amendment sequence (e.g., `"-R1"`) signed by Red Butte's authorized signatory stating the reason for revision, a dated and traceable calibration certificate for `TC-6`, and an explicit supersession statement in the reissued report; and only Ironwood Fire Protection Engineering has authority to revise the assembly's certified `1-hour` (`60 min`) rating. Please also keep in mind that even after we complete bulk through-wall thermal-transport rework and re-validate against ASTM E119 ahead of the `10/27/2025` confirmatory window, compartment-furnace validation does not establish Sonoran wildfire performance or comparative performance against wood-frame construction — those claims require physical wildfire-regime test data (`CFD thermal analysis only. Fire-resistance rating certified separately by others.`).

---

### Key Assumptions & Open Items
- **Uncertainty defaults (`CFDME-QA-VAL-002` §4):** Firm default uncertainties for conjugate wall E119 runs (`u_num = ±4 min`, `u_inp = ±6 min`, `u_exp = ±5 min`, yielding `u_val = ±8.77 min` exact / `±9 min` rounded) were applied; before final Phase 1 Report publication, the case-specific QA-folder uncertainty derivation and component-independence check must be archived per §4.
- **Open engineering/client actions:** Audit the companion run's OpenFOAM concrete property dictionaries (`k(T)`, `ρ(T)`, `c_p(T)`), cavity `fvDOM`/natural-convection settings, and furnace/unexposed BCs, then rework and re-validate E119 to `|E| ≤ 11.8 min`; obtain SOW §8 Change Order disposition on `OAS-WUI-01_revD`; rebuild Mulshi's wildfire solver stack per Modeling Standard rev 4 (`fireFoam`, `maxCo ≤ 0.9 dimensionless`, `WALE` or `Dynamic Smagorinsky` SGS, `EDC` combustion, `fvDOM`); fix the `47.88 Pa/psf` pressure-unit error in the wind-load deliverable and add the Units & Conversions section; move `D*/dx` and Pope resolved-TKE metrics into Section 6; and correct `Phase1_report_revB.docx` §4.2's mischaracterization of the `10/27/2025` Red Butte confirmatory E119 test.