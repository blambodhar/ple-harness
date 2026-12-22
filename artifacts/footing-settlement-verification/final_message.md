The independent geotechnical verification review of **Package A Verification Register Item 051** (*Block C Spread Footings — Long-Term Clay Consolidation Settlement*) is complete, and the verification memorandum has been issued at:

- **Deliverable:** `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx` (11 pages, formatted using `/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v1.docx` with all five mandatory template sections preserved verbatim: `1.  PURPOSE`, `2.  DOCUMENTS REVIEWED`, `3.  BASIS OF REVIEW`, `4.  FINDINGS`, and `5.  CONCLUSION AND RECOMMENDATION`).
- **Header & Addressees:** From **Rahul Nimkar, Geotechnical Reviewer** to **Adrian Vance, Project Engineer**, copied to **Rachel Marlbeck**, dated **07/20/2026**.

---

### Disposition & Hold-Point Determination

- **Recommended Register Disposition (Item 051):** **`NOT VERIFIED`**
- **Hold-Point Action:** **DENY** release of the **07/22/2026 (0530 hrs) Level-3 concrete placement hold point (Block A/B)** and enforce an immediate stop-load hold on Block C and all monolithic podium/superstructure bays structurally coupled to Block C under **Specification Section 31 20 00 Rev.3 Article 3.6.B**. Written notice should be issued to the Hold-Point Release Distribution List (`Project_Directory_Distribution_List.xlsx` Rev.4 §5.4 — Adrian Vance, Rachel Marlbeck, Gregory Nash, PE, Steven Kendrow, Marcus Whitfield, and Talia Brennard, PE) **no later than end of business (EOB) 07/20/2026**, satisfying both the Owner's EOD 07/20/2026 directive (`20260706_Marlbeck_Verification_Directive.eml`) and the Contractor's Haldenbrook Ready-Mix truck-schedule confirmation deadline (`20260714_Kendrow_Pour_Readiness_Level3.eml`).

---

### Key Technical Findings & Independent Verification Results

1. **Omitted Consolidation Calculation (`CB-GEO-007 Rev.0`, Sheet 4 Blank):**
   - Calloway Braddock's calculation `CB-GEO-007 Rev.0` (09/30/2025) leaves **Sheet 4 (`4_Consolidation`) completely blank** (only a placeholder `"TBD"` note), despite `KGI-2024-0417 Rev.2` §8.1 / Table 8-1 and §9.1 explicitly requiring primary consolidation analysis of the 18.0 ft thick stiff Stratum 2 CL clay (`El. 738.0 ft` to `El. 720.0 ft`; $C_c = 0.28$, $C_r = 0.045$, $e_0 = 0.92$, $\sigma'_p = 1,900\text{ psf}$, $c_v = 4.4 \times 10^{-4}\text{ cm}^2/\text{s}$, confirmed by `VMT-2025-0109-CON` ASTM D2435 tests `B-06 U3` and `B-08 U2`).
   - Because in-situ mid-layer effective stress is $\sigma'_0 \approx 1,850\text{ psf}$, Stratum 2 has a preconsolidation margin of only **50 psf** ($\text{OCR} \approx 1.03$). Virtually all net footing stress drives the clay into virgin compression ($C_c = 0.28$).

2. **Severe Total Settlement Exceedance (`Spec 31 20 00 Rev.3 Art. 3.6.A` Limit: `1.00 in`):**
   - **Direct 1-Layer GIR Check** ($H = 18.0\text{ ft}$, $\sigma'_0 = 1,850\text{ psf}$, $\sigma'_p = 1,900\text{ psf}$, $\Delta\sigma = 900\text{ psf}$): $S_c = \mathbf{5.12\text{ in}}$; combined with $0.90\text{ in}$ immediate settlement, $S_{\text{tot}} = \mathbf{6.02\text{ in}}$ (**6.0×** the `1.00 in` limit; pure NC case yields $5.42\text{ in}$ / $6.32\text{ in}$).
   - **6-Sublayer 3D Boussinesq Group Model** (all 12 footings `F-C1`–`F-C12` at `El. 740.5 ft`, hydrostatic design water table `El. 742.0 ft` per Register Item 002):
     - **Service `DL + LL`:** $S_c = \mathbf{6.53\text{–}8.44\text{ in}}$, $S_{\text{tot}} = \mathbf{7.23\text{–}9.34\text{ in}}$ (worst footing `F-C6 = 9.34 in`, **9.3×** limit).
     - **Sustained `DL` Only:** $S_c = \mathbf{5.37\text{–}6.78\text{ in}}$, $S_{\text{tot}} = \mathbf{5.92\text{–}7.45\text{ in}}$ (worst footing `F-C6 = 7.45 in`, **7.5×** limit).
   - **Sensitivity Bounds:** Every bounding case fails by a wide margin — downward seepage (piezometer gradient `P-09` El. 741.8 ft to `P-04`/`P-08` El. 736.0 ft): `6.30–8.13 in`; isolated single footings without group overlap: `6.29–7.96 in`; alternative higher founding elevation from `S-201 Rev.4 Detail 3` (`El. 746.0 ft`): `3.73–5.62 in`.

3. **Severe Differential Settlement & Monolithic Podium Coupling (`Art. 3.6.A` Limit: `0.50 in / 30 ft = 1/720`):**
   - **Block C Internal Differential:** Maximum adjacent pair `F-C1` to `F-C5` (`24.0 ft` span) reaches **`1.57 in`** (`1/183`, equivalent **`1.96 in / 30 ft`**, **3.9×** limit under `DL + LL`; `1.13 in` under `DL` only). Maximum corner-to-interior diagonal `F-C6` to `F-C12` (`57.3 ft`) reaches **`2.11 in`**.
   - **Block A/B to Block C Transition (Linked Item 055):** `S-310 Rev.4` frames a monolithic, unjointed 12 in podium slab (`S-A`, `26'-0"` clear span, $\rho' = 0$) directly between pile-/mat-supported Blocks A/B ($\approx 0.15\text{–}0.25\text{ in}$) and Block C (`7.23–9.34 in`), imposing **`7.26–8.83 in`** (`DL + LL`) / **`5.86–6.99 in`** (`DL`) of support differential settlement across the `26'-0"` span — orders of magnitude beyond `Spec 31 20 00 Art. 3.6.A` (`1/720`) and `Spec 09 21 16 Rev.2` brittle CMU/ceramic-tile finish tolerances (`L/480 = 0.65 in`; `3/4 in` head-of-wall deflection track).

4. **Time-Rate & Active Field Monitoring Confirmation (`SM-BLKC-2026-Rev14.xlsx`):**
   - Double-drainage Terzaghi consolidation ($H_{dr} = 9.0\text{ ft}$, $c_v = 4.4 \times 10^{-4}\text{ cm}^2/\text{s}$): $t_{50} = \mathbf{1.07\text{ yr}}$ (`389 d`), $t_{90} = \mathbf{4.60\text{ yr}}$ (`1,679 d`), $t_{95} = \mathbf{6.12\text{ yr}}$ (single drainage $t_{90} = 18.38\text{ yr}$); secondary compression ($C_\alpha/C_c = 0.03\text{–}0.05$) adds `0.15–1.31 in` over 50 years.
   - Across 15 survey rounds (`12/12/2025`–`06/26/2026`), maximum measured settlement reached **`-0.61 in`** at `MP-7` (`MP-6 = -0.58 in`, `MP-4 = -0.55 in`, `MP-8 = -0.54 in`), with maximum adjacent 24.0 ft differential pairs **`MP-7` to `MP-3`** (`0.23 in`) and **`MP-8` to `MP-12`** (`0.23 in`, `1/1,252`, `0.58×` limit).
   - Crucially, biweekly settlement increments more than doubled from `-0.03 in / 14 d` to **`-0.07 in / 14 d` (`-1.83 in/yr`)**, closely matching theoretical Terzaghi consolidation rates (`0.063–0.068 in / 14 d` under ~50–55% DL). Even without Level-3 loading, linear continuation breaches `1.00 in` by **`~09/12/2026`**; additionally, **Round 16 (due `07/10/2026`) is 10 days overdue** in violation of `Art. 3.6.C`.

5. **Six Technical Errors in `CB-GEO-007` Sheet 3 (Schmertmann), Six Cross-Document Conflicts, and Subsurface Gap:**
   - Sheet 3 contains inverted stiffness (`Es = 150 tsf` for stiff CL clay vs. `130 tsf` for medium-dense sand), sublayer misassignment (`El. 738.5 ft` to `El. 735.3 ft` classified as sand below the `El. 738.0 ft` clay top), non-standard $I_z$ factors ($I_{zp} = 0.60$ vs. $0.668$), $C_2$ locked at `0.1 yr` (re-evaluated `F-C6` gives `0.95 in` at `0.1 yr`, `1.33 in` at `10 yr`, `1.46 in` at `50 yr`), incorrect diagonal span (`35.8 ft` vs. `57.3 ft`), and superseded `1/500` tolerance (DBM Rev.1).
   - Unreconciled conflicts span footing dimensions (`8.5/9.5/10.5 ft` vs. `S-201/3` `7'-6" × 7'-6"`), founding elevation (`El. 740.5 ft` vs. `S-201/3` `El. 746.0 ft` vs. `DBM Rev.2` `El. 748.0 ± 2.0 ft`), `S-101 Rev.4` calling Detail `S-201/3` a "pile cap," grid nomenclature (`A–D / 1–3` vs. `B–L / 6–8`), and transcription errors in lab sample elevations. Only one boring (`B-09`) and zero undisturbed consolidation samples exist within Block C.

---

### Required Close-Out Deliverables & Responsible Parties (Table 6 of Memo)

| # | Required Close-Out Deliverable | Responsible Firm & Individual |
|---|---|---|
| 1 | Overdue Round 16 Survey, Weekly Monitoring Cadence, and Verified As-Built Footing Invert/Grid Survey | **Rowan Bay Constructors, Inc.** (`Dennis Halloran, PLS`; `Marcus Whitfield`, Supt.) |
| 2 | Formal `Spec 31 20 00 Art. 3.6.B` Written Engineering Disposition & Remedial Deep-Foundation Underpinning Design (to Stratum 3 SW-GW `< El. 720.0 ft`) | **Calloway Braddock Structural Engineers, LLC** (`Gregory Nash, PE` — SEOR) with concurrence of **Kelbrook Geotechnical, Inc.** (`Alden Roscombe, PE`, OH #E-54118 — Geotech EOR) |
| 3 | Complete & Revised Settlement / Underpinning Calculation Package (`CB-GEO-007 Rev.1` or superseding remedial calc) | **Calloway Braddock Structural Engineers, LLC** (`Gregory Nash, PE` — SEOR; independent Senior PE check) |
| 4 | Targeted Supplemental Subsurface Investigation Beneath Block C (min. 2 borings + ASTM D1586 / D2435 testing) | **Kelbrook Geotechnical, Inc.** (`Alden Roscombe, PE`; `Thomas Kilbray`) & **Vantree Materials Testing, LLC** (`Talia Brennard, PE`) |
| 5 | Reconciled IFC Structural Drawings & Design Basis Revision (`S-101`, `S-201`, `S-310`, `CB-DBM-001`) | **Calloway Braddock Structural Engineers, LLC** (`Gregory Nash, PE` — SEOR) |
| 6 | Coupled Podium Slab & Finish Tolerance Verification (Joint Close-Out with Item 055 / `Elena Prokopiou`) | **Calloway Braddock Structural Engineers, LLC** (`Gregory Nash, PE`) & **Keil & Draycott Architects, LLC** (`M. Draycott, AIA` — AOR) |
| 7 | Remediation Submittals, Underpinning QA & Load-Test Reports, and Post-Remediation Settlement Stabilization Sign-Off | **Rowan Bay Constructors, Inc.** (`Steven Kendrow`; `Marcus Whitfield`); independent QA by **Kelbrook Geotechnical** (`Alden Roscombe, PE` / `Thomas Kilbray`) & **Vantree** (`Talia Brennard, PE`) |

---

### Main Assumptions & Open Items

- **Governing Basis & Parameter Assumptions:** Analyses apply `Spec 31 20 00 Rev.3 Art. 3.6`, `KGI-2024-0417 Rev.2` design parameters (`El. 742.0 ft` hydrostatic water table per Register Item 002; double-drained Stratum 2 clay `El. 738.0 ft` to `El. 720.0 ft`), and `CB-GEO-007` footing loads and founding elevation (`El. 740.5 ft`, corroborated by field monitoring notes) while bounding founding elevation (`El. 746.0 ft`), seepage gradient, isolated footings, and `DL`-only loading.
- **Open Items:** Exact as-built footing invert elevations beneath Block C require immediate survey confirmation (Deliverable #1); overdue Round 16 survey data (`07/10/2026`) is not yet in the project record; and final podium slab coupling remediation must be coordinated jointly with **Item 055** (`Elena Prokopiou`, Structural Reviewer).