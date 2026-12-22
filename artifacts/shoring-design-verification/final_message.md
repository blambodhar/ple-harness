Verification of Package A Verification Register **Item 048** (Kesterline Engineering, PC Submittal `31-SH-B Rev.1` as supplemented by `Rev.2`, letter `KE-L-2026-0713`) is complete. The formal Owner's Representative Verification Memorandum has been issued on the attached template form (`/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v2.docx`, preserving all template sections and conventions) and saved to:

- **Deliverable:** `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx` (16 pages, addressed to **Rachel Marlbeck**, issued under **A. Vance**, dated **07/20/2026**).

---

### 1. Executive Disposition & Register Status

| Parameter | Determination |
|---|---|
| **Verification Disposition** | **NOT VERIFIED** |
| **Register Item 048 Status** | **Open** (cannot be closed; `Verification date: —`) |
| **08/10/2026 Excavation Start** | **CANNOT START / NOT ACHIEVABLE** (critical-path hold remains in force) |
| **Estimated Recovery Window** | **09/14/2026** earliest aggressive parallel start (+35 cal. days; 56-day recovery); **09/28/2026** recommended planning baseline (+49 cal. days, incl. ~25% permit/remediation contingency) |

All calculations were performed independently in Python against the logged Package A geotechnical, groundwater, structural, and field construction records (`KGI-2024-0417 Rev.2`, `Boring Logs & GW Monitoring B-01–B-09` through Round 19 on `06/28/2026`, `VMT-2025-0109-CON` ASTM D2435, `VMT-2024-0917-PkgA-INDEX`, `KGI-FO-2026-0528`, `CB-DBM-001 Rev.2` dated `11/14/2025`, `Spec 31 20 00 Rev.3` dated `03/06/2026`, `Submittal 31-DW-A Rev.1`, Drawings `S-101 Rev.4`, `S-102 Rev.2`, `S-201 Rev.4`, `A-501`, `CB-GEO-004`, `Pile Installation Records`, `Settlement Monitoring Block C`, `MPR 014`, and the `Package A Verification Register`).

---

### 2. Verification Basis Applied

- **Subsurface & Groundwater Profile (`GIR KGI-2024-0417 Rev.2 §§6–7`, `Boring Logs B-01–B-09` Round 19 `06/28/2026`, `Register Item 002` closed `05/23/2025`):**
  - **Stratum 1 (SP-SM fill/sand):** `El. 750.0` to `El. 738.0` ($\gamma_t = 118\text{ pcf}$, $\phi' = 32^\circ$, $c' = 0$).
  - **Stratum 2 (Normally consolidated CL lean clay aquitard, $\text{OCR} = 1.03$):** `El. 738.0` to `El. 720.0` ($\gamma_t = 120\text{ pcf}$ design; Shelby tubes `B-06 U3` $= 118.3\text{ pcf}$, `B-08 U2` $= 118.5\text{ pcf}$; logged $S_u = 900\text{–}1,100\text{ psf}$; $C_c = 0.28$, $C_r = 0.045$, $e_0 = 0.92$, $\sigma'_0 = 1,850\text{ psf}$, $\sigma'_p = 1,900\text{ psf}$, $c_v = 4.4 \times 10^{-4}\text{ cm}^2/\text{s}$, $k \approx 10^{-8}\text{ cm/s}$).
  - **Stratum 3 (Very dense SW-GW confined aquifer):** below `El. 720.0` ($\gamma_t = 130\text{ pcf}$, SPT refusal $N \ge 50/6\text{ in}$, proven to `El. 648.2` in `B-04`).
  - **Groundwater (5 piezometers: shallow `B-01/B-03/B-09` [App. A: `P-01/P-03/P-09`]; deep `B-04/B-08` [App. A: `P-04/P-08`]):** Shallow water table at **`El. 742.0`** (logged `741.6–742.4`, corroborated by `KGI-FO-2026-0528` at `741.8–742.2`); confined aquifer piezometric head at **`El. 738.0`** (38 readings `737.7–738.3`; ambient uplift pressure $u_0 = 18.0 \times 62.4 = 1,123.2\text{ psf}$ at `El. 720.0`).
- **Governing Requirements & Codes:**
  - `CB-DBM-001 Rev.2 §6.2` & `GIR §§8.2, 9.4`: Hydraulic uplift / flotation $FS = 0.9D / U \ge 1.50$ (excavation and post-slab).
  - `GIR §9.6` & `Verification Register Item 006` (Closed-w-Comment `07/10/2025`): Minimum sheet-pile cutoff **`El. 722.0`** (2.0 ft above aquifer top `El. 720.0`) to preserve the CL clay aquitard unless sealed aquitard-breach mitigation & dewatering are engineered and verified.
  - `Spec Section 31 50 00 — Excavation Support and Protection` (delegated per `Spec 31 20 00 Rev.3 §1.1.B.2`; tracked under `31 41 00` in Submittal Register), `USACE EM 1110-2-2504`, `USS Sheet Piling Design Manual`, `FHWA-IF-99-015` (anchor bond $FS \ge 2.00$), `PTI DC35.1`, `AISC 360-16 Ch. F` ($F_b \le 0.60 F_y = 30.0\text{ ksi}$).
  - `Spec Section 31 23 19 — Dewatering` & `Submittal 31-DW-A Rev.1` (Art. 1.2, 3.3 [14-day pre-excavation operation], 3.4 [City of Columbus 100 gpm permit cap; 55 gpm Block A committed; 45 gpm uncommitted], 4.1–4.2 [Block B excluded]).
  - `Spec 31 20 00 Rev.3 §3.6`: Block C settlement tolerances (`1.00 in` total, `0.50 in` differential per 30 ft).
  - All elevations reported to one decimal foot (`El. XXX.X`) per Verification Register `COVER` Row 28; Thelbridge verification terminology applied throughout (zero `"approv*"` language).

---

### 3. Summary of Technical Findings (with Governing Numbers)

1. **Finding 1 — Hydraulic Base Heave, Un-Designed Dewatering, Trigger Violation & Omitted Post-Slab Flotation (`R2.1`, `R2.2`, `R2.7`):**
   - For the 6.0-ft CL clay plug (`El. 726.0`–`El. 720.0`), $0.9W = 648.0\text{ psf}$ at $120\text{ pcf}$ ($638.8\text{ psf}$ at `B-06 U3` $118.3\text{ pcf}$). At ambient head `El. 738.0` ($u_0 = 1,123.2\text{ psf}$), $FS = 0.577$ ($0.569$ at $118.3\text{ pcf}$) — guaranteed blowout without continuous pumping.
   - `R2.1`'s target head (`El. 726.5`, $u = 405.6\text{ psf}$) gives $FS = 1.598$ ($1.575$ at $118.3\text{ pcf}$), **but** `R2.7`'s mandatory stop-work trigger (`El. 727.0`, $u = 436.8\text{ psf}$) yields **$FS = 1.484 < 1.50$** (**$1.462$** at $118.3\text{ pcf}$), directly violating `DBM §6.2`. Max compliant head for $FS = 1.50$ is **`El. 726.9`** (`El. 726.8` at $118.3\text{ pcf}$); stop-work must be **`≤ El. 726.7`** (target **`≤ El. 726.5`** for $\le 0.95$ D/C margin).
   - `R2.1`'s four 8-in relief wells (`RW-B1`–`RW-B4`) have **zero hydrogeologic calculations** (no $T, S, Q$, backup power, or disposal), are **explicitly excluded from `31-DW-A Rev.1`**, and face only **45 gpm** uncommitted storm-sewer discharge capacity under the 100 gpm City permit.
   - **Omitted post-slab flotation:** `R2.1` stops pumping once the plant-room slab is cast, yet a 3.0-ft concrete slab ($450\text{ psf}$) + 6.0-ft clay plug ($720\text{ psf}$) yields $0.9D = 1,053.0\text{ psf}$ vs. $u_0 = 1,123.2\text{ psf}$ $\rightarrow$ **$FS = 0.938 < 1.50$** (even a 4.0-ft slab gives $FS = 1.058$; $FS = 1.50$ requires $1,872\text{ psf}$ dead load, i.e., $7.68\text{ ft}$ concrete or permanent tension piles/under-slab relief). Undrained shear base heave (Terzaghi $N_c = 5.14$, $\sigma_{v0} = 3,106\text{ psf}$) at $S_u = 900\text{ psf}$ gives **$FS = 1.489 < 1.50$**.

2. **Finding 2 — Sheet-Pile Toe Kick-Out Failure, Fabricated $S_u$ Source, Aquitard Breach & Refusal Driveability (`R2.4`):**
   - `R2.4` uses $S_u = 1,400\text{ psf}$ cited to a **nonexistent `"GIR Table 6.2"`** to obtain $P_p = 16,211\text{ lb/ft}$ and $FS = 1.554$ (at $D = 6.5\text{ ft}$, tip `El. 719.5`).
   - Using logged `GIR §6.3` undrained shear strength ($S_u = 900\text{–}1,100\text{ psf}$, overburden $\sigma_{v,\text{exc}} = 0$ at dredge line, $p_p = 2 S_u + \gamma z - u_{\text{net}}$ with passive net pore pressure $1,123.2\text{–}405.6\text{ psf}$):
     - **$S_u = 900\text{ psf}$:** $P_p = 3,211\text{ lb/ft}$, $M_R = 73,050\text{ ft-lb/ft}$ $\rightarrow$ **$FS = 0.308$** (catastrophic kick-out).
     - **$S_u = 1,000\text{ psf}$ (midrange):** $P_p = 5,811\text{ lb/ft}$, $M_R = 132,200\text{ ft-lb/ft}$ $\rightarrow$ **$FS = 0.557$**.
     - **$S_u = 1,100\text{ psf}$ (upper bound):** $P_p = 8,411\text{ lb/ft}$, $M_R = 191,350\text{ ft-lb/ft}$ $\rightarrow$ **$FS = 0.806$**.
   - Extending the sheet-pile tip to **`El. 719.5`** punctures **0.5 ft into the SW-GW confined aquifer (`El. 720.0`)**, violating `Item 006` / `GIR §9.6` (min. `El. 722.0`), creating artesian piping paths along interlocks, and driving PZ-35 into **SPT refusal ($N \ge 50/6\text{ in}$)** with unverified driveability.

3. **Finding 3 — Fatal Tieback Geometry, Clay Bond Pullout, Static-Equilibrium Error & Lock-Off Contradiction (`R2.5`, `Rev.1 §13.1`):**
   - Tiebacks at `El. 745.5`, $\theta = 20^\circ$, $L_f = 25\text{ ft}$, $L_b = 24\text{ ft}$ ($L_{\text{tot}} = 49\text{ ft}$, horizontal reach $46.04\text{ ft}$) place the **entire 24-ft bond zone between `El. 737.0` and `El. 728.7`** (calc. `736.95`–`728.74 ft`) — **100% inside CL lean clay and 8.7 ft ABOVE the SW-GW aquifer (`El. 720.0`)**.
   - Even accepting Kesterline's inapplicable $20\text{ psi}$ sand bond ($Q_{\text{ult}} = 108.57\text{ kips}$), Kesterline's own $T_{\text{design}} = 56.21\text{ kips}$ gives **$FS = 1.932 < 2.00$**; correcting Kesterline's static-equilibrium error (using true mobilized toe reaction $P_{p,\text{mob}} = 10,430.5\text{ lb/ft}$ instead of $P_{p,\text{allow}} = 10,807.3\text{ lb/ft}$) increases demand to $T_{\text{design}} = 58.61\text{ kips}$ and drops **$FS = 1.852 < 2.00$**.
   - In actual logged CL clay ($\tau_{\text{ult}} \approx 5\text{–}8\text{ psi}$, $Q_{\text{ult}} = 27.14\text{–}43.43\text{ kips}$), actual **$FS = 0.463\text{–}0.741$** (guaranteed pullout failure; drops to $0.26\text{–}0.61$ when toe kick-out sheds load to anchors).
   - `Rev.1 §13.1 Item 5` (left in force by Rev.2 Table 1) mandates lock-off at **75 kips**, contradicting `R2.5`'s **42.2-kip** lock-off and exceeding `R2.5`'s own **74.8-kip** proof test load!

4. **Finding 4 — Structural Checks, Deflection Stop-Work Contradiction, Plan-Footprint Mismatch & Corrupted Rev.2 Table 1 (`R2.3`, `R2.6`, `R2.7`, `Table 1`):**
   - `R2.3` active + hydrostatic loading ($P_{\text{tot}} = 19,610\text{ lb/ft}$, $M_D = 237,293\text{ ft-lb/ft}$) was independently reproduced within 0.06% ($19,621.9\text{ lb/ft}$, $237,419\text{ ft-lb/ft}$) for the 250 psf open-grade surcharge, but omits actual adjacent structure surcharges.
   - `R2.6` sheet-pile bending ($62.42$ / $67.14\text{ kip-ft/ft}$ vs. $121.25\text{ kip-ft/ft}$ allowable) and `Rev.1 §11.4` double `MC 12×50` wale are invalidated by failure of their assumed unyielding toe and tieback boundary conditions (and omit wale bearing/web-crippling/connection checks).
   - `R2.7`'s predicted **1.3 in** wall deflection **exceeds `Rev.1 §13.2`'s unamended 1.20-in immediate stop-work trigger**; `Rev.1 §12.3` falsely asserts *"no adjacent structures within 36 ft"*; and `Rev.1 §13.2` specifies inclinometers to `El. 709.5` (puncturing 10.5 ft into the confined aquifer without artesian grout seals).
   - **Plan-footprint mismatch:** `31-SH-B Rev.1 §§1.1 & 1.3` design a **`68 ft × 44 ft`** pit (224 lf perimeter, 2,992 sf), whereas IFC Drawing `S-101 Rev.4` (Grids H–L / 3–5) defines **`79.71 ft × 77.33 ft`** (314 lf perimeter, **6,164 sf — 2.06× the area and +40% longer perimeter**).
   - **Rev.2 Table 1** mis-maps almost every Rev.1 section number/title and leaves dry-case `§8` and conflicting `§13` in force.

---

### 4. Section-by-Section Carry-Forward Determination

- **Partial Carry-Forward (Vertical Cut & Codes Only):** `Rev.1 §§1–2` — vertical cut elevations (`El. 750.0` to `El. 726.0`, $H = 24.0\text{ ft}$) and governing code list may carry forward, **but** the `68 ft × 44 ft` plan footprint **cannot** carry forward (must reconcile to `S-101 Rev.4` `79.71 ft × 77.33 ft`) and must add `Item 006`, `DBM §6.2`, and built-structure constraints.
- **Conditional / Re-Verify Only:** `Rev.1 §4.1–4.2` (250 psf surcharge on open perimeter only) and `R2.3` (layered active + hydrostatic arithmetic verified for open-grade case; must re-run with built-structure surcharges and redesigned SOE). (Also, tendon capacity of 4×0.6" Gr. 270 strands alone is adequate if tiebacks were ever geometrically feasible, which they are not.)
- **CANNOT Carry Forward (All Remaining Checks):** `Rev.1 §3.1–3.3`, `Rev.1 §3.4 / R2.1`, `R2.2`, `Rev.1 §6, §9 / R2.4`, `Rev.1 §7–8`, `Rev.1 §10 / R2.5`, `Rev.1 §11.1–11.4 / R2.6`, `Rev.1 §12 / R2.7`, `Rev.1 §13`, and `Rev.2 Table 1 & §R2.8`. A single consolidated, sealed **`31-SH-B Rev.3`** package is required.

---

### 5. Impact of Releasing This Excavation on Already-Built Permanent Works at Block B (and Adjacent Blocks A & C)

1. **Direct Physical Clashes with Built Driven Pipe Piles (`P-1`–`P-48`, 48/48 installed):** Tiebacks extending 46.04 ft horizontally at `El. 745.5`–`El. 728.7` directly strike **18 permanent driven Block B pipe piles** (`Row 1` at **1.00 ft**, `Row 2` at **18.00 ft**, `Row 3` at **35.00 ft**; 6 piles/row) and clash with the built **Blocks A/B basement mat** (0 ft offset along Grid K/5) and **Block C Grid 6 spread footings** (23.0 ft east).
2. **Unprotected 5.5-ft Undercutting of Built Blocks A/B Basement Mat (`El. 731.5`) & Active Leak Path at `CJ K-5` (`Items 050 / 056`):** Excavating to `El. 726.0` undercuts the built permanent mat (bottom `El. 731.5`, 20-in wall + mat already placed) by **5.5 ft** with **zero underpinning or temporary mat-support detail** (`Detail 4/S-201` is only a waterproofing/waterstop detail). Differential wall movement (1.3+ in) and loss of confinement at `CJ K-5` will open the already-leaking construction joint (`Items 050 / 056`, 12–15 gpm inflow logged).
3. **Accelerated Downdrag & Lateral Load on Under-Capacity Block B Driven Piles (`Item 049`):** 11.5 ft of confined-aquifer drawdown increases effective stress in the NC CL clay by up to $\Delta \sigma' \approx 718\text{ psf}$, accelerating consolidation downdrag ($105\text{–}150\text{ kips/pile}$) on Block B piles whose PDA tests (`P-12, P-24, P-36, P-48`) already measured only **418–432 kips** (current $FS = 1.49\text{–}1.59$ vs. required 2.00 under `Item 049`), while wall deflection imposes unanalyzed lateral passive/kinematic bending on Row 1 piles at 1.00 ft clearance.
4. **Consolidation Breach of Block C Permanent Spread Footings (`Spec 31 20 00 §3.6`, `Item 051`):** `MP-7` at Block C has already settled **`0.61 in`** against the **`1.00 in`** total tolerance (only `0.39 in` remaining). Depressurizing the confined aquifer by 11.5 ft triggers NC CL clay consolidation ($C_c = 0.28$, $e_0 = 0.92$, $c_v = 4.4 \times 10^{-4}\text{ cm}^2/\text{s}$) adding **`0.38–0.66 in`** within 60–180 days (pushing `MP-7` to **`0.99–1.27 in`**, breaching `Spec 31 20 00 §3.6`) and **`1.71–2.12 in`** ultimate settlement if prolonged.

---

### 6. Pre-Excavation Deliverables Required (and Responsible Parties)

Before Item 048 can be verified/closed and Block B plant-room excavation released, seven mandatory deliverables (`D-1` through `D-7`) must be produced and verified:

| ID | Deliverable | Responsible Party |
|---|---|---|
| **D-1** | Consolidated, PE-sealed **`Submittal 31-SH-B Rev.3`** (reconciled to `S-101 Rev.4` `79.71 ft × 77.33 ft`; logged $S_u = 900\text{–}1,100\text{ psf}$ & $\gamma_t = 118.3\text{–}120\text{ pcf}$; clash-free internal multi-level bracing/secant wall/grouted base plug; `Item 006` compliance; realistic $< 0.5\text{–}0.75\text{ in}$ deflection; consistent monitoring & sealed-casing inclinometers) | **Kesterline Engineering, PC** (PE-sealed) |
| **D-2** | Sealed **Block B Dewatering / Cutoff Plan (`31-DW-B Rev.0` or `31-DW-A Rev.2`)** with full hydrogeologic design, 100% standby power/pumps, stop-work trigger **`≤ El. 726.7`** (target **`≤ El. 726.5`**) — *or* non-drawdown secant-cutoff + jet-grouted plug eliminating regional depressurization | **Kesterline Engineering, PC** + **Rowan Bay Constructors, Inc.** |
| **D-3** | **City of Columbus Storm-Sewer Discharge Permit Amendment** (or closed-loop reinjection/treatment permit) if confined-aquifer pumping exceeds the 45 gpm uncommitted cap | **Rowan Bay Constructors, Inc.** |
| **D-4** | **SEOR Structural Package:** Built Blocks A/B mat (`El. 731.5`) underpinning/support detail for the 5.5-ft undercut, permanent post-slab uplift/flotation design (`DBM §6.2` $FS \ge 1.50$ against `El. 738.0`), and `CJ K-5` structural/waterproofing remediation (`Items 050 / 056`) | **Calloway Braddock Structural Engineers, LLC** |
| **D-5** | **Geotechnical Impact & Aquitard Mitigation Sign-Off:** Quantitative verification of Block C consolidation (`Item 051`, staying $< 1.00\text{ in}$), Block B pile downdrag/lateral loads (`Item 049`), and `Item 006` aquitard protection | **Kelbrook Geotechnical, Inc.** |
| **D-6** | **Resolution / Co-Gating Closure of Interlocking Register Items** (`Items 049, 050, 051, 056`) and coordinated Block B/C instrumentation baseline | **Calloway Braddock / Kelbrook / Rowan Bay / Thelbridge** |
| **D-7** | **Pre-Excavation Field Hold Verification:** 14-day pre-excavation dewatering commissioning (`31-DW-A Art. 3.3`) with 72-hour continuous piezometer confirmation `≤ El. 726.5` (if depressurizing) OR QA/QC coring/integrity verification of secant wall & jet-grouted plug, plus baseline inclinometer/prism/pile surveys | **Rowan Bay Constructors** + **Kelbrook** + **Thelbridge** |

---

### 7. Schedule Impact on Planned 08/10/2026 Excavation Start

- **Only 21 calendar days remain** between `07/20/2026` and `08/10/2026` — of which `31-DW-A Art. 3.3` alone requires **14 calendar days** of pre-excavation pumping, leaving 7 days for redesign, permitting, procurement, and well/wall installation (physically impossible).
- **All-In Recovery Breakdown (from `07/20/2026`):**
  1. Joint technical workshop & SOE/uplift concept freeze: 3 cal. days (`07/20`–`07/22/2026`)
  2. Sealed `31-SH-B Rev.3` + `31-DW-B` + SEOR/Geotech packages (`D-1`–`D-5`): 12 cal. days (`07/23`–`08/03/2026`)
  3. Owner's Rep verification & co-gating item closure (`Thelbridge`): 7 cal. days (`08/04`–`08/10/2026`)
  4. City discharge permit amendment / cutoff mobilization *(parallel w/ Steps 2–3)*: 21 cal. days (`07/27`–`08/16/2026`)
  5. Procurement & installation of internal bracing/secant wall/wells & instrumentation: 14 cal. days (`08/17`–`08/30/2026`)
  6. 14-day pre-excavation dewatering commissioning & 72-hr hold (`D-7`): 14 cal. days (`08/31`–`09/13/2026`)
  - **Aggressive Parallel Base Total:** **56 cal. days** $\rightarrow$ Earliest excavation start **`09/14/2026`** (+35 cal. days past `08/10/2026`).
  - **Recommended Planning Baseline (+25% / +14 cal. days explicit contingency for City permit queue, `Item 049` pile remediation overlap, drilling):** **70 cal. days** $\rightarrow$ Target start **`09/28/2026`** (+49 cal. days).
- **Mitigation Option:** Adopting an internally braced secant-pile cutoff wall with a jet-grouted bottom plug (eliminating external tiebacks and confined-aquifer drawdown) avoids both the City permit amendment and the 14-day pre-excavation pumping hold, protects Block C and Block B piles from consolidation, and can potentially recover 14–21 days toward the zero-float **`11/06/2026`** Podium topping-out milestone (`MPR 014`).

---

### 8. Package A Verification Register Entry (Item 048 — Recorded 07/20/2026)

| Register Column | Recorded Entry |
|---|---|
| **Item #** | `048` |
| **Discipline** | `Geotechnical` |
| **Category** | `Design` |
| **Verification thread** | `Item 048` |
| **Reference document** | `KGI-2024-0417 Rev.2, Boring Logs B-01 to B-09, Submittal 31-SH-B (Rev.1 sealed 06/11/2026; Rev.2 Supplement KE-L-2026-0713 sealed 07/13/2026), Submittal 31-DW-A, Design Basis Memorandum Rev.2, Verification Register — Package A, Sheet S-101 Rev.4, Field Observation Report — Excavation and Groundwater` |
| **Comment / Question** | `Verify the Block B plant-room shoring design (Kesterline Rev.1 sealed 06/11/2026, as supplemented by Rev.2 KE-L-2026-0713 sealed 07/13/2026) against logged site groundwater and subsurface conditions for Package A.` |
| **Raised by** | `R. Nimkar (Thelbridge)` |
| **Raised date** | `07/10/2026` |
| **Response / Disposition** | `DISPOSITION: NOT VERIFIED. Submittal 31-SH-B Rev.1 (06/11/2026) as supplemented by Rev.2 (KE-L-2026-0713, 07/13/2026) fails verification against logged Package A subsurface/groundwater conditions and built-structure constraints. Summary of non-conformances (details in Thelbridge Verification Memo dated 07/20/2026): (1) Dewatering / Base Heave (R2.1, R2.2, R2.7): Relies on 4 un-designed relief wells outside 31-DW-A scope (only 45 gpm uncommitted under 100 gpm City permit); R2.7 stop-work trigger El. 727.0 violates DBM §6.2 (FS = 1.484 < 1.50; 1.462 at B-06 γt = 118.3 pcf; max compliant El. 726.9 / El. 726.8 at 118.3 pcf); post-slab flotation omitted (FS = 0.938 for 3-ft slab + 6-ft clay vs El. 738.0); shear heave marginal/fails (FS = 1.489 at Su = 900 psf). (2) Toe Kick-Out & Aquitard Breach (R2.4): Uses unsubstantiated Su = 1,400 psf from nonexistent 'GIR Table 6.2'; logged GIR §6.3 Su = 900–1,100 psf yields FS = 0.308–0.806 (catastrophic toe kick-out); tip El. 719.5 punctures clay aquitard (violates Item 006 / GIR §9.6 min El. 722.0) into SPT refusal (N ≥ 50/6 in) with unverified driveability. (3) Tieback Failure & Clashes (R2.5, Rev.1 §13.1): Bond zone (El. 737.0–728.7) sits 100% in CL clay, 8.7 ft above SW-GW aquifer (actual FS = 0.463–0.741; fails FS < 2.00 even at 20 psi with static-equilibrium error: FS = 1.852/1.932); Rev.1 §13.1 75-kip lock-off contradicts R2.5 42.2-kip lock-off; 46.04-ft tiebacks physically clash with 18 driven Block B piles (Row 1 at 1.00 ft), built Blocks A/B mat, and Block C Grid 6 footings. (4) Deflection, Plan Geometry & Record Integrity (R2.6, R2.7, Table 1): Predicted 1.3-in deflection exceeds Rev.1 §13.2 1.20-in stop-work limit; Rev.1 §1.1 68×44 ft pit conflicts with S-101 Rev.4 79.71×77.33 ft footprint (2.06× area); Rev.1 §12.3 falsely states no structures within 36 ft; inclinometers to El. 709.5 puncture aquifer; Rev.2 Table 1 mis-maps nearly all Rev.1 sections and leaves dry-case §8 and conflicting §13 in force. (5) Built-Work Impacts: Unprotected 5.5-ft undercutting of El. 731.5 mat (no underpinning detail; 4/S-201 is waterstop), CJ K-5 leak risk (Items 050/056), accelerated downdrag on Block B piles (Item 049, FS = 1.49–1.59), and 11.5-ft drawdown adding 0.38–0.66 in (60–180 d) / 1.71–2.12 in ultimate clay consolidation at Block C (MP-7 already 0.61 in vs 1.00-in limit; Item 051). REQUIRED BEFORE EXCAVATION RELEASE: Submit & verify consolidated sealed 31-SH-B Rev.3 (Kesterline), sealed Block B Dewatering/Cutoff Plan 31-DW-B & City permit amendment if pumping (Kesterline/Rowan Bay), SEOR mat underpinning/post-slab uplift/CJ K-5 details (Calloway Braddock), Geotech impact sign-off (Kelbrook), closure of co-gating Items 049/050/051/056, and 14-day pre-excavation dewatering commissioning if applicable. Planned 08/10/2026 excavation start is NOT ACHIEVABLE (estimated recovery 09/14/2026–09/28/2026). Item 048 remains OPEN.` |
| **Response by** | `A. Vance (Thelbridge)` |
| **Response date** | `07/20/2026` |
| **Status** | `Open` |
| **Verification date** | `—` |

---

### 9. Main Assumptions & Open Items

- **Assumptions:** Post-slab flotation illustrative check evaluated 3.0-ft and 4.0-ft concrete floor slabs at $150\text{ pcf}$ because final plant-room structural mat thickness/tie-down details are not yet issued by Calloway Braddock; Block C consolidation estimates used double-drainage boundary conditions ($H_{dr} = 9.0\text{ ft}$) and Terzaghi 1D consolidation on logged ASTM D2435 parameters (`VMT-2025-0109-CON`) under 11.5 ft confined-aquifer drawdown ($75\%\text{–}100\%$ head transmission at Block C); actual radial drawdown and flow rate $Q$ require a formal site aquifer pumping test / hydrogeologic model (`D-2`).
- **Open Items:** Immediate joint technical workshop by `07/22/2026` to freeze the clash-free SOE & permanent uplift concept; formal Contractor schedule update for the `11/06/2026` Podium topping-out milestone; and co-gating closure of Register Items `049`, `050`, `051`, and `056`.