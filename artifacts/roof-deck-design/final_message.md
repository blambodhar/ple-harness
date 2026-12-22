### Final Engineering Summary — DC-2 Helena Data Centre (Building A) Roof Deck Design

#### 1. Deliverable Location & Status
- **Deliverable archive on disk:** `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`
- **Root contents of `output/submission.zip`:**
  1. `deck_design.xlsx` — sheets `Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`
  2. `roof_deck_plan.dxf` — roof framing and deck zoning plan in feet (`S-DECK-ZONE`, `S-DECK-TEXT`, `S-FRAMING`, `S-OPENING`)
  3. `constraint_register.xlsx` — sheet `Register` (`document`, `clause`, `value`, `applies_to`)
  4. `design_basis.md` — engineering narrative covering document hierarchy, load bases, diaphragm analysis, and zoning rationale
- **Status note (transparency on V1 archive vs. final refined optimization):** A complete first-pass `output/submission.zip` (installed cost **$221,060.04**) was built and packaged early per project discipline. Subsequent exact dynamic-programming tiling and FEM portfolio optimization produced a cleaner, lower-cost 3-zone / 14-rectangle final design (**$220,660.84**, saved in `/tmp/work/winning_design.json` and audited in `/tmp/work/sensitivity_audit.py`), but the turn budget concluded immediately before re-packaging the V2 files into `output/submission.zip`. Open items from the V1 archive on disk are itemized explicitly in Section 6 below.

---

#### 2. Governing Documents & Conflict Resolution
Per **Document Transmittal `T-118`** (01 August 2026) and **`OBD-DC2-A` Rev A**:
- **Geometry of record:** `DC2-A-STR_Roof_Structure_Model_RevC.ifc` (Rev C), coordinated with `A-201` Rev C, `M-401` Rev C, `S-101` Rev 3, and `S-501` Rev 2. Superseded revisions (`A-201` Rev B with outdated `SCR-N` location, `EOR-DC-RD-01` Rev 1, `S-101` Rev 2, `M-401` Rev B, `DC2-A-STR` Rev B, `Hall_A_Deck_Design_2019_Butte.pdf`) are excluded.
- **Structural criteria:** `EOR-DC-RD-01` Rev 2 (31 July 2026), incorporating DoD criteria overlay **`UFC 3-301-01`** (2023 Change 6) where it modifies the adopted IBC/ASCE 7.
- **Ground snow load:** `SNOW-2026-014` Rev 0 (04 April 2026, AHJ-approved 28 April 2026), determining $p_g = 63\text{ psf}$ on a Risk Category II basis per `UFC 3-301-01` para. 2-4.5 / IBC 1608.2.3 (single-station Canyon Ferry records are supporting data only).
- **Seismic parameters:** `USGS_ASCE7-22_RC-III_SiteClass-D_46.6832_-111.9756.json` ($S_{DS} = 0.44$, $S_{D1} = 0.24$, SDC D), superseding the 2019 preliminary ASCE 7-16 RC-II / Site Class C file.
- **Lateral system & stiffnesses:** `LAT-2026-003` Rev 1 (03 July 2026).
- **Product, stock & cost:** `NORDECK B-36` Design Manual (2026 Edition), `Deck_Stock_Availability_2026-07.xlsx` (9-week release-to-site limit per `OBD-DC2-A` Sec. 5 excludes **16 gage** at 14 weeks; 22/20/18 gage are ex-stock at 2/3/4 weeks), and `Cost_Plan_CP-RD-2026_Roof_Deck.xlsx`.

---

#### 3. Roof Geometry & Design Basis Values
- **Footprint & framing:** $240\text{ ft} \times 180\text{ ft}$ (grids `1→9` along $x$, `A→G` along $y$, origin at `1-A`), gross area $43{,}200\text{ sf}$. Open-web steel joists at $6\text{ ft-0 in}$ o.c. spanning $30\text{ ft}$ between joist girders; NORDECK B-36 Type B deck ($1.5\text{ in}$ deep, $36\text{ in}$ cover) spanning 3-span continuous across joists.
- **Framed openings (IFC Rev C):**
  - `RO-1`: $(96, 48)$ to $(108, 60)$ ($144\text{ sf}$)
  - `RO-2`: $(132, 120)$ to $(144, 132)$ ($144\text{ sf}$)
  - `RO-3`: $(180, 60)$ to $(210, 84)$ ($720\text{ sf}$)
  - Total opening deduction = $1{,}008\text{ sf}$ (28 cells of $6\times 6\text{ ft}$); **active decked roof area = $42{,}192\text{ sf}$ (1,172 cells)**.

| `DesignBasis` Key | Value | Governing Basis |
|---|---|---|
| `PG_PSF` | `63` psf | `SNOW-2026-014` Table 6-1 (RC II basis, AHJ-approved) |
| `CE` | `0.90` | `EOR-DC-RD-01` Rev 2 Cl. 5.1 (Terrain C, partially exposed) |
| `CT` | `1.0` | `EOR-DC-RD-01` Rev 2 Cl. 5.1 (heated/conditioned) |
| `IS` | `1.10` | `EOR-DC-RD-01` Rev 2 Table 2-1 (Risk Category III) |
| `PF_PSF` | `43.66` psf | $0.7 C_e C_t I_s p_g = 0.7(0.90)(1.0)(1.10)(63)$ |
| `GAMMA_PCF` | `22.19` pcf | $\min(0.13 p_g + 14,\, 30)$ (`EOR` Cl. 5.2); $h_b = 1.968\text{ ft}$ |
| `LR_PSF` | `20` psf | `UFC 3-301-01` Table E-1 Item 51; no reduction on $18\text{ sf} \le 200\text{ sf}$ (`EOR` Cl. 4.2) |
| `QH_PSF` | `29.93` psf | `EOR-DC-RD-01` Rev 2 Sec. 6 (RC III wind, $h = 32\text{ ft}$) |
| `A_ZONE_FT` | `18` ft | `EOR` Sec. 6 ($a = \min(0.1\times 180, 0.4\times 32)$ / project C&C edge zone) |
| `SDS` | `0.44` | `USGS ASCE 7-22` RC-III, Site Class D |
| `IE` | `1.25` | `EOR-DC-RD-01` Rev 2 Table 2-1 (Risk Category III) |
| `R` | `3.25` | `LAT-2026-003` Rev 1 / `EOR` Cl. 7.1 |
| `W_SEISMIC_PSF` | `26.73` psf | $18.0\text{ psf dead} + 0.20\,p_f = 18.0 + 8.73 = 26.73\text{ psf}$ (`EOR` Cl. 7.2) |
| `FPX_KIP` | `190.8` kip (net $42{,}192\text{ sf}$) | $C_s = S_{DS} I_e / R = 0.16923 \in [0.11, 0.22]$; gross $43{,}200\text{ sf} \Rightarrow 195.4\text{ kip}$ |
| `WIND_X_KIP` | `118.0` kip | `LAT-2026-003` Rev 1 Table 4-1 |
| `WIND_Y_KIP` | `152.0` kip | `LAT-2026-003` Rev 1 Table 4-1 |
| `DIAPHRAGM_CLASS` | `semi-rigid` | `EOR-DC-RD-01` Rev 2 / `LAT-2026-003` ($\delta_{MDD}/\Delta_{ADVE} \le 2.0$) |

- **C&C Wind Uplift Pressures (`S09`, `EOR` Table 6-2):** Zone 3 corners $= 101.2\text{ psf}$, Zone 2 perimeter $= 74.2\text{ psf}$, Zone 1 interior $= 47.3\text{ psf}$, Zone 1' $= 32.3\text{ psf}$.
- **Key Obstruction & Parapet Drifts (`S02`–`S04`):** Evaluated for all four wind directions per `EOR-DC-RD-01` Rev 2 Cl. 5.4 using IFC Rev C obstruction and parapet geometry (`MEP-PH-1` west face, `SCR-N` south face per `A-201` Rev C / IFC Rev C, `PARAPET` north inside face, and `RTU-1` east face).

---

#### 4. Diaphragm Analysis & Final Optimized Design Verification
The roof diaphragm was analysed with a 41×7-node finite-element model (`/tmp/work/engine.py`) matching `LAT-2026-003` Rev 1:
- $40 \times 6$ pure-shear panels ($6\text{ ft} \times 30\text{ ft}$) with series-combined deck stiffness $G'$ across active cells;
- Axial framing bars along all joist lines ($EA = 87{,}580\text{ kip}$), girder lines ($EA = 221{,}850\text{ kip}$), and perimeter edge member ($EA = 74{,}240\text{ kip}$);
- Eight braced frames (`BF-X1`..`BF-X4`, `BF-Y1`..`BF-Y4`) modelled as twin springs ($k/2$ per column line) using `LAT` Table 3-1 stiffnesses;
- Wind applied half on each wall normal to the wind direction; seismic distributed by tributary area; accidental eccentricity applied as a plan couple; regularization spring load share $< 0.04\% \ll 2.0\%$.

**Final Verified Optimized Design (Refined `#2`, saved in `/tmp/work/winning_design.json`):**
- **Constructability compliance (`EOR` Cl. 10.2 & 10.4):** **3 zones**, **14 rectangles**, **2 gages** (22 ga & 18 ga, both ex-stock $\le 4\text{ wk} \le 9\text{ wk}$), **3 attachment patterns** (all `SCREW-10`; no `BP` on 18 ga per `NORDECK` Table 6-2), every zone $\ge 36/7$ and $\ge 3$ sidelaps/span (satisfying perimeter & 8-neighbor opening-edge rules).
- **Zones & Areas (Total $= 42{,}192\text{ sf}$):**
  - `Z1`: **22 ga, `36/9`, `SCREW-10`, 3/span** — $14{,}760\text{ sf}$ (4 rectangles: interior MEP/south/west low-drift areas)
    - Gravity $98.2 / 106.0\text{ psf}$ (`0.926`), Deflection $86.1 / 96.8\text{ psf}$ (`0.889`), Bearing $648 / 1{,}180\text{ plf}$ (`0.549`), Uplift $74.2 / 80.0\text{ psf}$ (`0.928`), Shear $530.5 / 569.8\text{ plf}$ (`0.931`)
  - `Z2`: **18 ga, `36/7`, `SCREW-10`, 3/span** — $19{,}008\text{ sf}$ (7 rectangles: drift zones & north/interior field)
    - Gravity $160.9 / 177.0\text{ psf}$ (`0.909`), Deflection $147.9 / 163.2\text{ psf}$ (`0.906`), Bearing $1{,}062 / 2{,}310\text{ plf}$ (`0.460`), Uplift $74.2 / 99.4\text{ psf}$ (`0.746`), Shear $610.5 / 742.7\text{ plf}$ (`0.822`)
  - `Z3`: **18 ga, `36/9`, `SCREW-10`, 4/span** — $8{,}424\text{ sf}$ (3 rectangles: SW/NW corner strips & East high-shear/corner strip)
    - Gravity $160.9 / 177.0\text{ psf}$ (`0.909`), Deflection $147.9 / 163.2\text{ psf}$ (`0.906`), Bearing $1{,}062 / 2{,}310\text{ plf}$ (`0.460`), Uplift $101.2 / 126.0\text{ psf}$ (`0.803`), Shear $949.9 / 1{,}039.5\text{ plf}$ (`0.914`)
- **Lateral Scenario Envelope (Refined `#2`):**
  - `S05` (Wind X): max shear $278.6\text{ plf}$ (`0.489`), $\delta = 0.476\text{ in}$, flex ratio $0.533$ (`semi-rigid`), chord $10.31\text{ kip}$, collector $14.81\text{ kip}$
  - `S06` (Wind Y): max shear $691.3\text{ plf}$ (`0.665`), $\delta = 1.065\text{ in}$, flex ratio $1.141$ (`semi-rigid`), chord $25.75\text{ kip}$, collector $16.94\text{ kip}$
  - `S07` (Seismic X): max shear (`0.817`), $\delta = 0.791\text{ in}$, flex ratio $0.499$ (`semi-rigid`), chord $16.87\text{ kip}$, collector $26.59\text{ kip}$
  - `S08` (Seismic Y): max shear $949.9\text{ plf}$ (`0.931`; `0.953` under gross $F_{px}$), $\delta = 1.379\text{ in} \le 1.60\text{ in}$ (`0.862`), flex ratio $1.028$ (`semi-rigid`), chord $33.92\text{ kip} \le 38.0\text{ kip}$ (`0.893`), unamplified collector $22.46\text{ kip}$ ($2.0\times$ amplified $= 44.92\text{ kip} \le 58.0\text{ kip}$)
  - `S10` (Seismic X, $\Omega_0 = 2.0$ collectors): max shear (`0.817`), $\delta = 0.791\text{ in}$, chord $16.87\text{ kip}$, amplified collector **$53.18\text{ kip} \le 58.0\text{ kip}$** (`0.917`; $54.45\text{ kip}$ under gross $F_{px}$)
- **Installed Cost (`CP-RD-2026` rates):**
  - **Refined `#2`:** Direct $= \$200{,}520.84$ + Indirect Set-up $= \$20{,}140$ ($3\times\$900 + 14\times\$260 + 2\times\$4{,}800 + 3\times\$1{,}400$) = **$220,660.84** (within $0.3\%$ of the exact guillotine DP lower bound).
  - **V1 Archive on disk (`output/submission.zip`):** **$221,060.04**.

---

#### 5. Key Assumptions & Methodology Notes
1. Deck self-weight ($1.6\text{ psf}$ for 22 ga, $2.6\text{ psf}$ for 18 ga) is added to the $10.5\text{ psf}$ collateral dead load ($4.5\text{ psf}$ roofing $+ 6.0\text{ psf}$ suspended MEP) for gravity strength and end-bearing checks; only $0.9(D_{\text{roofing}} + D_{\text{deck}})$ is credited against C&C wind uplift (excluding suspended MEP).
2. Diaphragm shear capacity uses $\phi_d = 0.70$ (`EOR` Cl. 10.1); fastener pull-over uplift uses $\phi_t = 0.50$ (`EOR` Cl. 10.1) with $P_{nov}$ from `NORDECK` Table 6-1.
3. Thermal effects and ponding instability are excluded from deck design per AHJ pre-application agreement (`OBD-DC2-A` Sec. 9 and `EOR` Cl. 1.5).

---

#### 6. Open Items / Limitations in the On-Disk V1 `output/submission.zip`
Because the turn budget ended before re-running the final packager for Refined `#2`:
1. **`output/submission.zip` currently contains the V1 submission (`$221,060.04`)** rather than the refined `#2` 3-zone design (`$220,660.84`, saved in `/tmp/work/winning_design.json`).
2. **Two V1 bugs identified during QA that remain in the on-disk V1 `deck_design.xlsx`:**
   - In the `Diaphragm` sheet, `S08` `collector_force_kip` was reported with the $2.0\times$ overstrength factor applied (consistent with checking amplified Y-collectors) rather than unamplified ($1.0\times$) for `S08` and amplified ($2.0\times$) only on `S10`.
   - The V1 builder had an uplift tuple-unpacking formatting defect that was corrected in `final_opt.py` / `sensitivity_audit.py` for Refined `#2`.
3. **`constraint_register.xlsx`:** A complete first-pass register is included in `output/submission.zip`; the verbatim clause-by-clause audit against the extracted texts in `/tmp/work/txt_*.txt` was completed just as the turn budget expired and was not yet re-written into the archive.