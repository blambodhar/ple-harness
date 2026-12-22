### Determination Summary

**HOLD PERMISSION TO OPERATE — DO NOT ISSUE ON `08/04/2025`.**

Based on the project record as of **`07/14/2025`**, Permission to Operate (PTO) **cannot** be issued for **Corwyn Office Complex PV (`PXA-2023-0629`, 700 kW ac / 841.5 kW dc, Feeder `ALN-072`)** on Corwyn Realty Partners' requested date of **`08/04/2025`**. The System Operations Center (**Lena Kovalchuk**) must keep the POI recloser **OPEN** in accordance with `ISA §6.1` and log `PXA-2023-0629` on the SOC PTO Hold Log (`DER-EQP-SOC-PTOH`) on **`TCS-02 §5` telemetry grounds** until Hard Blockers **B-1** and **B-2** are resolved and live SCADA telemetry is re-confirmed with the POI recloser open. In parallel, DER Commissioning (**S. Rennick**) must close two conditional NEC field verifications (**S-1**, **S-2** — hard PTO gates if field conditions violate NEC) and two administrative/as-built items (**S-3**, **S-4**) before issuing final written PTO.

---

### Deliverables Completed

1. **Engineering Memorandum (Word Document):** `/filesystem/Corwyn_PTO_Memo.docx`
   - **Document ID:** `DER-PTO-0629-01`, Rev 0, dated **`07/14/2025`** (7 pages, Letter format, formatted for Reviewing Engineer, P.E. signature).
   - **Addressed To:** Lena Kovalchuk, SOC Shift Supervisor, System Operations Center, Alleniom Utilities (with CC to S. Rennick, M. Halbrook, P.E., Marcus Deele, N. Achterberg, P.E., Meera Vellanki, and Ivo Grantham).
   - **Contents:** Executive determination banner; Scope & Explicit Exclusions (excluding all four matters under separate review); Compliant Project Baseline & Record Audit; detailed engineering analyses with custom vector diagrams and calculations for Primary Hard Blockers **B-1** and **B-2**; Secondary Pre-PTO Verification & Administrative Items (**S-1** through **S-4**) with clear contractual/code gating distinctions; Consolidated Pre-PTO Action & Responsibility Matrix; Schedule Feasibility Analysis vs. `08/04/2025`; Recommendations, Open Items, P.E. Sign-Off Block, and Document Control table.
2. **OpenProject Work Package:** **WP `#47`** in project **`DER Program Backlog Review`** (`project_id = 3`)
   - **Subject:** `Corwyn Office Complex PV (PXA-2023-0629) — PTO Hold & Pre-PTO Remediation`
   - **Metadata:** Type `Task`, Priority `High`, Status `New`, Assignee `S. Rennick`, Watchers `Lena Kovalchuk`, `Marcus Deele`, `M. Halbrook`, Start Date `2025-07-14`, Due Date `2025-08-29`.
   - **Contents:** Mirrors the full determination, hard blockers (`B-1`, `B-2`), conditional NEC gates (`S-1`, `S-2`), administrative/as-built items (`S-3`, `S-4`), responsible parties (including Corwyn Realty Partners and Brantley Electric), schedule critical path, and the four parallel excluded reviews. Confirmed as the sole Corwyn work package in `DER Program Backlog Review`.

---

### Key Technical Findings & Basis

#### 1. Primary Hard Blockers (Unconditional PTO Gates)

- **B-1 — Utility RTU Station AC Power Wired Downstream of POI Recloser, `PSW-1`, `T-1`, and `SWBD-PV` 1,200 A Main:**
  - *Record Basis:* `E-101 Rev C` (`06/24/2025`, Rows 4–6) taps the utility RTU's dedicated 20 A, 120 V AC service inside `SWBD-PV` (`40 A breaker → TX-1 15 kVA → PP-1 Circuit 1, 20 A → 1.5 kVA UPS → Utility RTU`), downstream of the POI recloser, primary switch `PSW-1`, step-up transformer `T-1`, and `SWBD-PV` 1,200 A main breaker.
  - *Standards & Contract Violated:* `TCS-02 §3.1, §3.4, §4.3, §5(c)`; `ISA §5.2, §6.1–§6.2, §7.2, §8.3–§8.6`; `DPS-07 §4.2(4) / §6.3`. Whenever the POI recloser is open (including at all times before PTO per `ISA §6.1`, during curtailments, or after protective trips), the RTU loses AC supply, defeating outage visibility and remote reclose capability.
  - *Invalidated Sign-Off:* Invalidates the `07/08/2025` SOC live-telemetry sign-off on `CX-CW-01`, which occurred during witness testing (`WT-0629-01`) while the POI recloser was temporarily closed (`08:10–15:35`) under dispatch order `DO-2025-0677`.
  - *Remediation & Owners:* **Corwyn Realty Partners (Nadia Ferreira-Holt)** and **Brantley Electric (K. Osei, Lic. #EC-12306)** must re-feed the RTU's dedicated 20 A, 120 V circuit from an independent utility-side building source ahead of the POI recloser/`PSW-1`/`T-1`/`SWBD-PV` (e.g., existing office building panel `LP-2`, confirmed on `E-401 Rev C`), disconnect `PP-1` Circuit 1, issue `E-101 Rev D`, and obtain amended permit/re-inspection approval under `WEP-25-0317` from **City of Wrenford (Dolores Achebe)**, with **SCADA/EMS Engineering (Marcus Deele)** reviewing design and **SOC (Lena Kovalchuk)** re-confirming live telemetry **with the POI recloser OPEN** (`CX-CW-01 Rev 3` and closure of `DER-EQP-SOC-PTOH`).

- **B-2 — Unsubstantiated / Non-Compliant Customer-Furnished RTU UPS (`TCS-02 §3.4` ≥ 4.0 h Ride-Through & `-24 °C` Site Ambient):**
  - *Record Basis:* (a) `E-101 Rev C` Row 6 specifies only `"the 1.5 kVA online UPS in that enclosure (5.5 h at the RTU load)"` with no make, model, datasheet, or EOL/cold-derated calculation—providing no record proof of compliance with `TCS-02 §3.4` (`≥ 4.0 h`) or the site's `-24 °C` design low ambient (`E-301 Rev C`); and (b) Alleniom's standard-kit 1.5 kVA online UPS on file (**Corvane Power Systems `OL-1500R`**, `OL1500R-DS Rev 4`: `376 Wh` usable @ `25 °C` new, `88%` eff., `40 W` online standing loss, `-20 °C to +50 °C`, mandatory *"Derate 20 percent at end of battery life and below 10 degC"*) fails both criteria across every derated scenario (`t = 376 / (40 + P/0.88)`):
    - Back-solved 5.5 h load (`25.0 W`): `3.52 h` (0.64×) / `3.30 h` (0.60×) — **FAIL**
    - RTU only (`Kelvraith YOT-8963`, `38 W`): `4.52 h` new → `2.89 h` / `2.71 h` derated — **FAIL**
    - Standard RTU + cellular modem (`38 W + 12 W = 50 W` AC / `96.82 W` DC): **`3.88 h` even brand new at 25 °C (FAIL)** → `2.49 h` / `2.33 h` derated — **FAIL**
    - Including 60 W enclosure heater (`110 W` AC / `165.0 W` DC): `2.28 h` new → `1.46 h` / `1.37 h` derated — **SEVERE FAIL**
    - Ambient envelope: `-20 °C` minimum vs. `-24 °C` Corwyn site design low (`4 °C` deficit).
  - *Remediation & Owners:* **SCADA/EMS Engineering (Marcus Deele)** must confirm in writing Corwyn's exact POI-pole continuous RTU + modem (+ heater, if any) load and approved `≤ -24 °C` UPS or native `24 V DC` battery-backed PSU models. **Corwyn Realty Partners** and **Brantley Electric** must confirm the installed UPS model, submit datasheets and an EOL + cold-derated battery sizing calculation, replace the existing unit (whether `Corvane OL-1500R` or any other non-compliant unit) with a SCADA/EMS-approved `≤ -24 °C` system delivering `≥ 4.0 h` derated (`≥ 4.25 h` recommended for 5% margin: `≥ 645–680 Wh` AC online UPS, or preferred native `24 V DC` battery-backed PSU `≥ 370–400 Wh` / `~24 V, 18–20 Ah`, excluding any enclosure heater from UPS backup), update `E-101 Rev D`, and pass a documented AC-loss transfer test.

#### 2. Secondary Pre-PTO Verification & Administrative Items (Tracked by DER Commissioning)

- **S-1 [Conditional NEC Gate] — Canopy DC Column Riser Conduit Fill & NEC `690.8(B)` Ampacity (`E-301 Rev C`):** Per combiner (`Isc = 126 A`, `Imax = 157.5 A`, min. continuous ampacity `1.25 × Imax = 196.9 A`, `200 A` fuse), two dedicated `2 in. RMC` risers per canopy pass (`26.6–29.7%` fill, `236.6 A ≥ 196.9 A`). One shared `2 in. RMC` (`4 × 4/0 AWG` + `#4` EGC) **fails both** NEC Ch. 9 Table 1 conduit fill (`50.9–57.1% > 40%`) **and** NEC `690.8(B)` ampacity (`260 × 0.91 × 0.80 = 189.3 A < 196.9 A`). Upsizing conduit alone does not cure the 4-CCC ampacity violation. **Brantley Electric** must confirm two separate `2 in. RMC` risers per canopy on `E-301 Rev D` (with field photo), or if shared, either add a second dedicated `2 in. RMC` riser **or** upsize **both** conductors (`≥ 250 kcmil` Cu → `211.1 A ≥ 200 A`) **and** conduit (`≥ 3 in. RMC`, `26.9–30.7%` fill) and pass Wrenford re-inspection under `WEP-25-0317`.
- **S-2 [Conditional NEC Gate] — Unverified 10 AWG String Home-Run Ampacity (`E-301 Rev C`, blank `"—"`):** Passes NEC `690.8` / `310.15(C)(1)` with `25 A` fuses only if `≤ 9` CCC per bundle (`25.5–36.4 A`); fails at `10–20` CCC (`18.2 A` → max `20 A` fuse per NEC `240.4(B)`). **Brantley Electric** to submit bundling calculation on `E-301 Rev D` (or re-bundle & re-inspect if modified), verified by **M. Halbrook, P.E.**
- **S-3 [Administrative — `ISA §11.3` Request] — Certificate of Insurance (`≥ $2,000,000` CGL):** `ISA §11.3` requires Corwyn to maintain coverage and furnish a COI *"on the Company's request"* (not in `ISA §6.2`, no prior request on file as of `07/14/2025`). **DER Commissioning (S. Rennick)** should issue Alleniom's formal written `ISA §11.3` request with the PTO hold notice so **Corwyn Realty Partners** provides the COI for filing on `CX-CW-01 Rev 3` during the hold period.
- **S-4 [As-Built / Operability Check] — Rapid Shutdown Transmitter Coupling (`E-301 Rev C`):** Detached open-air canopies are not buildings under NEC `690.12` and Wrenford issued final approval on `WEP-25-0317` (`07/02/2025`), so this is not a statutory code blocker; however, **Brantley Electric** should document the as-built control link between the `SWBD-PV` initiator/transmitter and canopy inverters `INV-1`–`INV-5` on `E-301 Rev D` and confirm functional shutdown, logged by **DER Commissioning**.

#### 3. Schedule Feasibility vs. `08/04/2025`

- **Time Remaining (`07/14/2025` to `08/04/2025`):** Only **15 business days (21 calendar days)**.
- **All-In Remediation Critical Path (with `15–20%` contingency):** **18–30 business days (`08/18/2025–08/29/2025`)** realistic; even an optimistic best case with an in-stock `-24 °C` UPS/DC PSU lands **`~08/05/2025`**. Completing all required work before `08/04/2025` is **not realistically achievable**.

#### 4. Verified Compliant Baseline & Excluded Parallel Reviews

- **Verified Compliant on Record:** Executed ISA (`09/12/2024`), no unpaid WO / withdrawal notice / hold list entries; 5× `Vexlar VX-140C` certified inverters (`CEL-2025-Q2` Row 18, `VX-CC-25-0522`, FW `4.2 build 4.2.7`); `WT-0629-01` witness test (`07/08/2025`, `M. Halbrook, P.E.`) and revenue meter `RM-0629`; Wrenford Permit `WEP-25-0317` final approval (`07/02/2025`, `Dolores Achebe`); `T-1` (`750 kVA`, `5.75%`, `15.69 kA ≤ 35 kA`), `PSW-1` (`65E`), `SWBD-PV` (`1,165 A ≤ 1,200 A`), ground ring (`4.2 Ω`); `AC-C1..C5` feeders (`21.7–23.0%` fill, `230 A ≥ 225 A`, VD `1.16–1.93%`); `17×Ardenne AM-550` strings (`Voc @ -24 °C = 958.6 V ≤ 1,000 V`, `Imp = 237.6 A ≤ 260 A`, `Isc = 252 A ≤ 320 A`).
- **Four Matters Explicitly Excluded (Under Separate Review — Must Remain Clear Before Final PTO Release):** (1) Company RTU & POI recloser installation/configuration/commissioning tests (*SCADA/EMS & Distribution Protection*); (2) POI recloser settings & protection coordination study (*Distribution Protection*); (3) Site queue position (*Meera Vellanki*); and (4) System impact study & SIS conditions (*Ivo Grantham*).

---

### Main Assumptions & Open Items

- **UPS Model & Load Confirmation:** Because `E-101 Rev C` omits UPS make/model and Corwyn's POI-pole RTU configuration sheet is maintained by SCADA/EMS outside this record, the UPS calculation evaluates the reference Alleniom standard-kit unit (`Corvane OL-1500R`) across the full plausible load range (`25 W` to `110 W`); SCADA/EMS Engineering (`Marcus Deele`) must confirm the exact installed RTU/modem/heater load and Corwyn must confirm the installed UPS model.
- **Independent Station-Service Path:** Re-feeding from office building panel `LP-2` (`E-401 Rev C`) is identified as the most practical utility-side source on site; final circuit availability, breaker capacity, and trenching route must be confirmed by Brantley Electric on `E-101 Rev D` and inspected by City of Wrenford under an amended `WEP-25-0317`.