### Signed Disposition Technical Note — CFDME-2025-041 (Ocotillo WUI Desert-Fire Case)

**Deliverable:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`  
**Document Date:** `10/10/2025`  
**Format:** Word technical note (`.docx`, 12 pages) on **The CFD ME** letterhead (`AZ PE #48213`, Tucson, AZ), with Engineer of Record (`Gordon Selby, PE`, `AZ PE #48213`) and Reviewing Engineer (`Marguerite Falk, PE`, `AZ PE #42798`) stamp/sign-off block and verbatim stamp boundary language:  
> *"CFD thermal analysis only. Fire-resistance rating certified separately by others."*

All numeric values throughout the note carry explicit SI units, with simulated times in `s` to two decimals, wall-clock durations in `h` and `min`, frequencies (`Hz`) and periods (`s`) to two decimals, and `writeInterval` (`s`) to four decimals.

---

### Executive Disposition

**STOP STEADY-STATE ATTEMPTS IMMEDIATELY — DO NOT START ATTEMPT 4.**  
Attempt 3 (`log.solve_20251009_attempt3.txt`) is formally **REJECTED**. No steady-state solution exists for the Ocotillo WUI reacting fire plume; the residual plateau is a physical Cetegen–Ahmed buoyancy puffing limit cycle, not a solver convergence defect. Mulshi is authorized to rebuild and execute a **transient multi-region conjugate heat transfer (CHT) LES** run on `fireFoam` (OpenFOAM v2312) governed by `CFDME_Modeling_Standards_Fire_rev4` (eff. `08/15/2025`), `CFDME_Units_SOP_rev2` (eff. `04/01/2025`), and `Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt`, subject to mandatory geometry/scope gates (Phase 1 `OAS-WUI-01_revC` vs. client `revD` and second wind direction `270°` change-order resolution).

---

### Summary of Technical Findings

#### 1. Attempt 3 Residual Plateau, Puffing Physics, and Existence of a Steady Solution
* **What the residual plateau is:** Attempt 3 locked onto a sustained periodic limit cycle from iteration `400` to `800` (`Ux` initial residual `3.0×10⁻⁴` to `8.0×10⁻⁴` dimensionless; `p` initial residual `2.0×10⁻⁵` to `3.0×10⁻⁵` dimensionless) that persisted even after loosening residual controls at iterations `500` and `700`. Plume-centreline Probe 0 at `(1.5, 0.0, 8.0) m` recorded sustained physical oscillations of `~40 K` peak-to-peak in temperature and `~2.4 m/s` peak-to-peak in vertical velocity `Uz`.
* **Theoretical vs. observed puffing (`D = 3.0 m` fire-front segment, `Q_dot = 30.1 MW`):**
  * **Theoretical (Cetegen–Ahmed, `f = 1.5 · D^(−1/2) Hz`, `T = 1/f s`):** `f = 0.87 Hz` (`0.8660 Hz` exact), `T = 1.15 s` (`1.1547 s` exact).
  * **Attempt 3 observed:** `f = 0.87 Hz` (`0.8696 Hz` exact), `T = 1.15 s` — corresponding to **`115` outer iterations** at `deltaT = 0.01` pseudo-step (consistent with the `~125–150`-iteration `Ux` peak-to-peak spacing at iterations `475`, `650`, and `775`; Mulshi's iteration-`600` log note writing `"~1150 outer iterations"` is flagged as an order-of-magnitude logging typo exceeding both the `200`-sample autocorrelation window and the `800`-iteration run).
  * **Agreement:** **`+0.41 %` difference on frequency / `−0.41 %` difference on period** unrounded (**`99.59 %` agreement**; **`0.00 %` difference** at two decimal places).
* **Does a steady solution exist?** **No.** Buoyant reacting fire plumes at `D = 3.0 m` and `Q_dot = 30.1 MW` are intrinsically unsteady above `Gr >> 10⁹`; forcing pseudo-steady SIMPLE (`nOuterCorrectors = 1 outer corrector`, `adjustTimeStep = no`) onto a periodic vortex-shedding plume cannot converge to a stationary point.

#### 2. Audit of Delivered Setup Against Firm Standards (`Table 2`)
| Item | Delivered Status | Mandatory Compliant Configuration |
| :--- | :--- | :--- |
| Solver & time integration | **NON-CONFORMING** (pseudo-steady SIMPLE, `nOuterCorrectors = 1 outer corrector`) | Transient PIMPLE LES (`fireFoam` v2312, `adjustTimeStep = yes`, `maxCo = 0.9 dimensionless`, `maxDeltaT = 0.01 s`) |
| Turbulence model | **NON-CONFORMING** (`RAS kEpsilon`, steady RANS) | `LES` with `WALE` SGS (`Cw = 0.325 dimensionless`, `Ck = 0.094 dimensionless`, `Ce = 1.048 dimensionless`) |
| Radiation model | **NON-CONFORMING** (`fvDOM` single-band grey, `nPhi = 4`, `nTheta = 4`, `16` solid angles) | `fvDOM` `4`-band WSGGM (`nPhi >= 4`, `nTheta >= 4`, `>= 16` discrete ordinates per band, `absorptionEmission = greyMeanAbsorptionEmission` / WSGGM bands per §3.4) |
| Wall-assembly CHT coupling | **NON-CONFORMING** (fluid-only `region0`; solid wall omitted) | Multi-region CHT (`fluid` + solid wall assembly regions with `turbulentTemperatureCoupledBaffleMixed`, `rho`, `cp`, `k` from `RedButte_E119_test_report_20250924.pdf`) |
| Combustion & chemistry (`EDC` + `C₃H₈` fuel) | **CONFORMS** (`EDC` v2005, `Cgamma = 2.1377`, `Cnum = 0.4083` dimensionless; `C₃H₈`, `Hc = 4.635×10⁷ J/kg`, `AFR = 15.192`, `OFR = 3.5148` dimensionless) | Carry forward unchanged (verify `C₃H₈` single-step / EDC in transient LES) |
| Soot model | **CONFORMS** (`mixtureFractionSoot`, `nuSoot = 0.015 dimensionless`, `Tsoot = 1200 K`) | Carry forward unchanged |
| ABL inlet (`atmBoundaryLayerInletVelocity`) | **NON-CONFORMING (`flowDir` & RAS BCs)** — `Uref = 8.0 m/s`, `Zref = 6.1 m`, `z0 = 0.03 m`, `d = 0.0 m` conform, **but** delivered `flowDir = (cos 240°, sin 240°, 0) = (−0.5000, −0.8660, 0)` dimensionless swaps `sin`/`cos` and inverts wind direction, and carries RAS `k`/`epsilon` BCs | Retain `Uref`, `Zref`, `z0`, `d`; correct `flowDir` per `CFDME_Units_SOP_rev2` p. 2 (compass North = `0°` CW positive; mesh `+x` = East, `+y` = North): **`240°` wind (FROM `240°` WSW TOWARD `060°` ENE) -> `flowDir = (+0.8660, +0.5000, 0)` dimensionless**; **`270°` wind (FROM West TOWARD East) -> `flowDir = (+1.0000, 0.0000, 0)` dimensionless**; replace RAS `k`/`epsilon` inlet BCs with LES synthetic inflow / `turbulentDigitalFilterInlet` |
| `system/controlDict` | **NON-CONFORMING** (`9` differing entries; steady iteration clock) | Replace with authorized transient block (`Table 3`) |

#### 3. Authorized `system/controlDict` & Diff Against Mulshi's Delivered File (`Table 3`)
* **Governing derivations (`CFDME_Modeling_Standards_Fire_rev4` §3.6, §4 + `fireFoam_transient_controlDict.txt`):**
  * **Shortest allowable `endTime`:** **`31.10 s`** = `8.00 s` spin-up (`max(8.00 s, 2.00 s)` from `1` domain flow-through `40 m / 5.0 m/s = 8.00 s` vs. `2` convective passings across `10 m` at `10 m/s`) + `23.09 s` averaging (`20` puffing cycles × `1.1547 s` = `23.0940 s`, rounded up to `31.10 s` to preserve >= `20` full cycles).
  * **Largest allowable `writeInterval`:** **`0.0461 s`** (`T_puff / 25 = 1.1547 s / 25 = 0.046188 s`, truncated down to `0.0461 s` to guarantee `>= 25` samples per puffing cycle — `25.05` samples/cycle).
  * **Reference-dictionary ceilings:** `maxCo = 0.9` dimensionless, `maxDeltaT = 0.01 s`, `deltaT = 0.001 s`, `writePrecision = 8` significant digits, `timePrecision = 6` significant digits.
* **All `9` differing entries (Delivered -> Authorized):**
  1. `startFrom`: `latestTime` -> `startTime`
  2. `endTime`: `4000 iterations` (overridden to `800 iterations`) -> `31.10 s`
  3. `deltaT`: `0.01 pseudo-step` -> `0.001 s`
  4. `writeControl`: `timeStep` -> `adjustableRunTime`
  5. `writeInterval`: `100 iterations` -> `0.0461 s`
  6. `writePrecision`: `6 significant digits` -> `8 significant digits`
  7. `timePrecision`: `not set` (default `6`) -> `6 significant digits` (explicit)
  8. `adjustTimeStep`: `no` -> `yes`
  9. `maxCo` / `maxDeltaT`: `not set` -> `maxCo = 0.9 dimensionless` / `maxDeltaT = 0.01 s`

#### 4. Mesh Identification, Verification Coverage, and Carry-Forward Inventory (`Tables 4 & 5`)
* **Mesh Attempt 3 ran on:** `Case/constant/polyMesh`, `11,214,862` total hexahedral-dominant fluid cells (`OAS-WUI-01_revC`, `snappyHexMesh` run `2025-10-09`), with refinement levels `L0 (4.0 m; 15,422 cells)`, `L1 (2.0 m; 19,814 cells)`, `L2 (1.0 m; 56,198 cells)`, `L3 (0.50 m; 128,872 cells — fine-grid plume core)`, `L4 (0.25 m; 1,316,784 cells — refinementBox_plume / near-wall transition)`, `L5 (0.125 m; 2,001,117 cells — refinementBox_wallAssembly)`, `L6 (0.0625 m; 3,660,235 cells — refinementBox_ties / wall assembly & cavity)`, and `L7 (0.03125 m; 4,016,420 cells — steel ties & embedments)`. Quality passes `checkMesh` (`max non-orthogonality = 58.4 deg`, `max skewness = 2.84 dimensionless`, `0` failed faces).
* **Verification coverage (`three_grid_study_outputs.txt`):** Covers **fluid-only** steady-RANS GCI on coarse (`2.0 m`, `158,412` cells) / medium (`1.0 m`, `1,092,504` cells) / fine (`0.50 m`, `7,841,620` cells; `GCI_fine = 2.18 %` on peak incident heat flux `q_inc`, `1.43 %` on gas temperature `T_max`, `p_obs = 1.84` dimensionless). **Does NOT cover:** LES spatial/SGS resolution (`M_index <= 0.20`), transient temporal discretization / Courant sensitivity, solid-region wall-assembly CHT meshes (`11.21M` vs. `7.84M` fine GCI grid — `L4`–`L7` cavity/tie cells unverified), `4`-band WSGGM angular/spectral discretization, or client geometry `OAS-WUI-01_revD`.
* **Carry-forward (`Table 5`):** Production mesh (`OAS-WUI-01_revC`, subject to `revD` CO disposition), `checkMesh` verification record, `EDC` combustion + `C₃H₈` fuel properties, `mixtureFractionSoot`, domain extents (`40 m × 30 m × 25 m`), and ABL scalar parameters (`Uref = 5.0 / 8.0 / 12.0 m/s`, `Zref = 6.1 m`, `z0 = 0.03 m`, `d = 0.0 m`). **Does NOT carry forward:** Attempt 3 field files, steady `controlDict`, `kEpsilon` RAS model/BCs, single-band `fvDOM`, or the mis-signed `flowDir = (−0.5000, −0.8660, 0)`.

#### 5. Runtime Cost, Falk Projection Basis Audit, and Attempt 3 Accounting (`Tables 6 & 7`)
* **Linear solver wall clock on Marguerite Falk's 10/09/2025 basis** (`11.215M` cells, `64` MPI ranks, `0.38 s/step` -> `0.517 s/step` linearly scaled from `8.25M` benchmark at `dt_eff = 0.001 s`, `31,100` steps for `31.10 s`):
  * **One authorized case (`31.10 s`):** **`4 h 28 min`** (`268.0 min` = `4.47 h`, `285.9 core-h`).
  * **Full 6-case baseline matrix (3 wind speeds × 2 fuel loads, `186.60 s`):** **`26 h 49 min`** (`1,608.3 min` = `26.81 h`, `1,715.5 core-h`).
  * *(Memo also notes sensitivity if second wind direction `270°` doubles matrix to `12` cases -> `53 h 37 min` linear, and if `40.00 s` endTime were used -> `5 h 45 min` single / `34 h 29 min` 6-case.)*
* **Can Falk's projection basis be met?** **NO — 3 of 5 conditions FAIL (`Table 7`):**
  1. `cell count <= 10.0M`: **NOT MET** (`11.215M` fluid cells alone, `+12.1 %` over ceiling, before adding solid CHT regions).
  2. `single-region fluid only`: **NOT MET** (mandatory multi-region CHT adds solid wall-assembly regions and interface coupling iterations).
  3. `single-band / grey radiation`: **NOT MET** (`CFDME_Modeling_Standards_Fire_rev4` §3.4 requires `4`-band WSGGM `fvDOM`, roughly `3×–4×` radiation solver cost).
  4. `dt_eff >= 0.001 s`: **MET ONLY MARGINALLY / AT RISK** — on `L7` cells (`dx = 0.03125 m`) at `maxCo = 0.9` dimensionless, `dt = 0.001 s` implies local velocity `|U| <= 28.13 m/s` (and `|U| <= 15.63 m/s` at `Co = 0.5`), leaving minimal Courant margin if buoyant plume/cavity gusts exceed `~25–28 m/s` or `L7` boundary-layer cells have `dz < 0.03125 m`; additionally, `675` ASCII write directories (`31.10 s / 0.0461 s`) at `11.215M` cells add substantial I/O overhead.
  5. `64 MPI ranks on dedicated node(s) with no I/O throttling`: **MET** (hardware available, subject to queue/I/O contention).
* **What the Falk figure is worth:** **`4 h 28 min` / `26 h 49 min` is strictly an optimistic lower bound**, **NOT** a budgetable commitment. Realistic all-in transient CHT + `4`-band WSGGM LES wall clock should carry a **`2.5×–4.0×` multiplier** (roughly `11 h 10 min` to `17 h 52 min` per case; `67 h 02 min` to `107 h 16 min` for 6 cases) and must be calibrated with a `2.00 s` (`~20–45 min`) benchmark timing run on the actual multi-region CHT + `4`-band WSGGM build before launching the full matrix.
* **Attempt 3 actual consumption & downstream usability:**
  * Attempt 3 consumed **`2 h 13 min`** (`133 min`, `800` iterations on `64` ranks = `141.9 core-h`) — **`49.6 %`** of one authorized linear-projected case (`4 h 28 min`). *(Total cumulative wasted compute across Attempts 1–3 is noted where logged; Attempt 3 alone is `2 h 13 min`.)*
  * **Usable downstream:** **Zero field data** (`0.0 %`) is usable as results or initial conditions (steady RANS, single-band radiation, fluid-only, mis-signed `flowDir`). Its only engineering value is diagnostic evidence confirming the `0.87 Hz` / `1.15 s` Cetegen–Ahmed puffing physics (`Table 1`) and proving that the `11.215M`-cell `OAS-WUI-01_revC` mesh runs stably on `64` ranks without numerical blowup.

---

### Open Items / Pre-Execution Gates Highlighted in the Note
1. **Geometry revision (`revC` vs. `revD`):** Client issued `OAS-WUI-01_revD` (`10/09/2025`); confirm via formal change order whether Phase 1 runs on `revC` or remeshes to `revD` before burning HPC hours.
2. **Second wind direction (`270°`) & revised burn data (`10/09/2025`):** Execute change order before expanding from `6` to `12` runs and confirm whether revised burn-rate curves supersede the `30.1 MW` Phase 1 input.
3. **Mandatory `2.00 s` benchmark timing run:** Run after rebuilding the transient multi-region CHT + `4`-band WSGGM + corrected-`flowDir` LES case to establish a defensible HPC budget and schedule before committing the full matrix.