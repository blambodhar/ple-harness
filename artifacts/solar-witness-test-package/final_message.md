The municipal commissioning batch review, current Certified Equipment List (`CEL-2025-Q2`) carriage determinations, witness-test scope and scheduling package, System Operations Center (SOC) Permission to Operate (PTO) release assessment, and OpenProject case tracking updates are complete as of the **`07/14/2025`** record cut-off (ahead of the **`08/15/2025`** Alleron Municipal League response).

---

### 1. Filed Deliverable & Case Tracking Actions Completed

| System | Record / Path | Status & Details |
|---|---|---|
| **Document Store (Nextcloud)** | `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` | **Filed & verified** (`58,278` bytes, 10 pages, verified intact via round-trip download and SHA-256 check). Single Word document containing all scope, CEL carriage, witness-test scope/scheduling, governance, and SOC release determinations. |
| **OpenProject — Parent Batch Case** | **Project #3 (`DER Program Backlog Review`) — WP `#45`** (*Process the municipal witness-test waiver batch*) | **Batch determination recorded** (`activity_id: 62`) and **Closed** (`status: Closed`, `done_ratio: 100`) after confirming exact 1-to-1 agreement between the three non-carried arrays in the filed Word package and the three scheduling items standing on WP `#45`. |
| **OpenProject — Scheduling Item #1** | **WP `#47`** (*Schedule on-site witness test — Darnwick Elementary School Array, 640 kW, Arvexa PV-750*) | **Logged (`New`, High, assigned to Evan Solberg, `2025-07-14`–`2025-08-15`)**, linked to WP `#45` via **Relation `#8`**. |
| **OpenProject — Scheduling Item #2** | **WP `#48`** (*Schedule on-site witness test — Holcott Public Library Array, 510 kW, Selvix SV-720*) | **Logged (`New`, High, assigned to Evan Solberg, `2025-07-14`–`2025-08-15`)**, linked to WP `#45` via **Relation `#9`**. |
| **OpenProject — Scheduling Item #3** | **WP `#49`** (*Schedule on-site witness test — Lockmere Middle School Array, 720 kW, Selvix SV-720 substituted*) | **Logged (`New`, High, assigned to Evan Solberg, `2025-07-14`–`2025-08-15`)**, linked to WP `#45` via **Relation `#10`**. |

---

### 2. Governing Standards & Governance Reservation
- **Governing CEL:** **`CEL-2025-Q2`** (effective **`04/30/2025`**; supersedes `CEL-2024-Q4` published `10/31/2024`; next edition `CEL-2025-Q3` scheduled `07/31/2025`).
- **Governing Commissioning & Interconnection Standards:** `ENG-PRC-014 Rev 3` (*Witness-Test Waiver Procedure*, eff. `04/30/2025`), `DIS-01 Rev 4` (*DER Interconnection Standard*), `DPS-07 Rev 2` (*Distribution Protection Standard*), `TCS-02 Rev 1` (*Telemetry and Communications Standard*), and **IEEE 1547.1**.
- **Waiver Disposition Governance (`ENG-PRC-014 Rev 3 §4.1`):** The waiver disposition itself remains solely with **Standards Engineering (Evan Solberg)** and is **not** exercised in this package.
- **Strict Non-Deferral Rule (`ENG-PRC-014 Rev 3 §4.2`):** For non-carried equipment, on-site witness testing **cannot be deferred post-PTO** and **PTO cannot be granted conditionally**.

---

### 3. Batch Scope & Current `CEL-2025-Q2` Carriage Determinations (As of `07/14/2025`)

Of the **6 municipal commissioning checklists** submitted (`Checklist_Cravenwood_High.pdf` through `Checklist_Tresbay_Community_Center.pdf`), **5 arrays (`3,710 kW AC`) remain IN SCOPE** on `07/14/2025` and **1 array (`560 kW AC`) is OUT OF SCOPE**:

| Array (Nameplate kW AC) | Checklist / App Ref | Scope (`07/14/2025`) | Actually Installed Inverter | `CEL-2025-Q2` Carriage Call | Basis & Procedural Track |
|---|---|---|---|---|---|
| **Cravenwood High School Array** (`860 kW`) | `COMM-CK-CRV-HS-01` / `PXA-2024-0779` (`ALN-137`) | **IN SCOPE** | `4 × Solmery Power SM-215K-3P` (`215 kW` ea.) | **CARRIED** (`Inverters` Row 6, `UL 1741-SB`, eff. `11/18/2024`) | Waiver-eligible (`ENG-PRC-014 §3`); forwarded to Standards Engineering for written waiver disposition (`§4.1`). Held from SOC release pending utility RTU (`TCS-02 §5`, Items 5.1–5.4 Pending) and blank Sec 8 District Rep signature. (Wiki `850 kW` description is a metadata typo vs. `860 kW` checklist.) |
| **Darnwick Elementary School Array** (`640 kW`) | `COMM-CHK-DARN-ELEM` | **IN SCOPE** | `Arvexa PV-750` | **NOT CARRIED** (absent from both `CEL-2025-Q2` and `CEL-2024-Q4`) | Full on-site IEEE 1547.1 witness test mandatory prior to PTO (`ENG-PRC-014 §4.2`; Sec 6 pre-mark invalid; Wiki Comment `#13`). **OpenProject WP `#47`**. Also held pending utility RTU (`TCS-02 §5`). |
| **Holcott Public Library Array** (`510 kW`) | `CX-HOL-LIB-01` | **IN SCOPE** | `Selvix SV-720` | **NOT CARRIED** (delisted `04/30/2025`; superseded `CEL-2024-Q4` Row 29 only) | Full on-site IEEE 1547.1 witness test mandatory prior to PTO (`ENG-PRC-014 §3` Corollaries 1, 3, 5 & `§4.2`; cover-sheet Footnote 1 non-binding; Wiki Comment `#12`). **OpenProject WP `#48`**. Also held pending utility RTU (`TCS-02 §5`, E-1/E-2/E-4 Pending), Field Services Supervisor countersignature, and `510 kW` active-power/export limit verification (`DIS-01 §3.6`). |
| **Lockmere Middle School Array** (`720 kW`) | `COMM-LKM-MS-2025-06` / `PXA-2024-0793` (`ALN-152`) | **IN SCOPE** | **`Selvix SV-720`** (post-checklist field substitution per Wiki Comment `#15`; stale cover sheet lists `4 × Torvane Electric TE-180K`, Row 14) | **NOT CARRIED** (actually installed equipment governs per `ENG-PRC-014 §3` Corollary 2; `SV-720` delisted `04/30/2025`) | Full on-site IEEE 1547.1 witness test mandatory prior to PTO (`ENG-PRC-014 §4.2`). Same `720 kW` rating avoids reapplication (`DIS-01 §7` ISA change-order). **OpenProject WP `#49`**. **#1 Scheduling Priority:** RTU (`RTU-LKM-171-04`, `TKT-25-04188`) is **ALREADY LIVE** (`06/17/2025 15:20`); requires Rev 1 checklist/ISA change-order and `TCS-02 §6.1` SCADA block-map reconciliation (`1 × SV-720` vs. `4 × TE-180K`). |
| **Marden Falls Water Reclamation Facility Array** (`980 kW`) | `DER-CX-2025-0624-MFWRF` | **IN SCOPE** | `4 × Solmery Power SM-245K-3P` (`245 kW` ea.) | **CARRIED** (`Inverters` Row 7, `UL 1741-SB`, eff. `01/27/2025`) | Waiver-eligible (`ENG-PRC-014 §3`); all checklist sections PASS and utility RTU/SCADA telemetry LIVE (`TCS-02 §5`). Forwarded to Standards Engineering for written waiver disposition (`§4.1`, recommended prior to `07/31/2025` `CEL-2025-Q3`). |
| **Tresbay Community Center Array** (`560 kW`) | `COMM-2025-TRB-01` / `PXA-2025-0061` (`ALN-176`) | **OUT OF SCOPE** | N/A — **Withdrew `07/09/2025`** (OpenProject WP `#45`) | **N/A (Out of Scope)** | Removed from batch on `07/09/2025`; no carriage determination, no scheduling item, no SOC release. |

---

### 4. Witness-Test Scope & Scheduling Package Summary (3 Non-Carried Arrays: WPs `#47`, `#48`, `#49`)
- **Required Tests & Governing Technical Basis (`ENG-PRC-014 Rev 3 §4.2`, IEEE 1547.1, `DPS-07 Rev 2`, `DIS-01 Rev 4` Table 5-1 & `§6`):**
  1. **Protective-function trip tests** (under/over-voltage `27/59`, under/over-frequency `81U/81O`, sync-check `25`, directional/reverse power `32`, trip timing, and reconnect timer verification);
  2. **Anti-islanding verification** (IEEE 1547.1 / `DPS-07 Rev 2`);
  3. **Voltage and frequency ride-through verification** (`DIS-01 Rev 4 §6`);
  4. **Site-specific verifications:** Lockmere (`#49`) — as-built `Selvix SV-720` settings & `TCS-02 §6.1` SCADA block-map reconciliation; Holcott (`#48`) — `510 kW` AC operating/export limit vs. `720 kW` inverter nameplate (`DIS-01 §3.6`).
- **Performer & Witness Roles (`ENG-PRC-014 Rev 3 §4.2–§4.3`):**
  - **Performs tests:** Customer / Customer's Commissioning Agent (provides written site-specific test plan, calibrated test instrumentation, and qualified personnel to operate customer equipment).
  - **Witnesses & dispositions:** Alleniom Utilities Witness Engineer (observes execution, verifies calibrated instrument IDs, records measured trip/ride-through values, and executes written pass/fail disposition).
- **Mandatory Prerequisites On File First (`ENG-PRC-014 Rev 3 §4.3`, `DIS-01 §7`, `TCS-02 §3.6 & §5`):**
  - *Before on-site test execution:* (1) Written IEEE 1547.1 witness-test plan & scheduling correspondence approved by Standards Engineering; (2) Current calibration certificates for all test equipment; (3) Manufacturer's Certificate of Conformance / factory test report for the installed inverter (`Arvexa PV-750` or `Selvix SV-720`); (4) Corrected/updated commissioning checklists (and for Lockmere, Rev 1 checklist + `DIS-01 §7` ISA equipment-substitution change-order; for Holcott, pending Field Services Supervisor countersignature).
  - *Before PTO release:* (5) Signed Alleniom witness-test disposition with instrument IDs & measured values on file (`ENG-PRC-014 §4.3`); (6) Utility-owned RTU installed, end-to-end point-to-point tested (`TCS-02 §3.6`), and live telemetry confirmed by SOC Shift Supervisor (`TCS-02 §5`).
- **Recommended Scheduling Sequence:**
  1. **Priority 1 — Lockmere Middle School (`WP #49`)**: RTU (`RTU-LKM-171-04`) is already live — only non-carried site capable of reaching PTO ahead of `08/15/2025` once Rev 1 checklist, ISA change-order, witness test, and SCADA block-map reconciliation finish.
  2. **Priority 2 — Holcott Public Library (`WP #48`)** & **Darnwick Elementary (`WP #47`)**: Execute witness tests ahead of RTU hardware delivery so only the `TCS-02 §5` utility RTU hold remains upon hardware arrival.

---

### 5. System Operations Center (SOC) Release List (As of `07/14/2025`)
- **Immediate Release Pre-SE-Signature:** **Zero (0) arrays** — no signed Standards Engineering written waiver disposition is yet on file under `ENG-PRC-014 Rev 3 §4.3`.
- **Eligible for SOC PTO Release Request Upon Standards Engineering Written Waiver Signature:** **One (1) array ONLY — Marden Falls Water Reclamation Facility Array (`980 kW`, `4 × Solmery Power SM-245K-3P`, `CEL-2025-Q2` Row 7)**. All checklist sections pass and utility RTU/SCADA telemetry is live (`TCS-02 §5`). Release request to SOC Shift Supervisor (**Lena Kovalchuk**) may be issued immediately upon: (1) Evan Solberg signing the written waiver disposition (recommended prior to the `07/31/2025` `CEL-2025-Q3` publication); (2) archiving the manufacturer CoC/factory test report per `§4.3`; and (3) SOC live-telemetry confirmation at PTO (`TCS-02 §5`).
- **Held from SOC Release (4 remaining in-scope arrays):** Cravenwood High (`860 kW` — SE waiver + pending RTU + blank Sec 8 District Rep signature); Lockmere Middle (`720 kW` — `WP #49` witness test + Rev 1 checklist/ISA change-order + SCADA block-map update); Darnwick Elementary (`640 kW` — `WP #47` witness test + pending RTU); Holcott Public Library (`510 kW` — `WP #48` witness test + pending RTU + Field Services countersignature).

---

### 6. Open Items & Record Advisories
1. **Standards Engineering Action (`07/31/2025` Horizon):** Execute written waiver disposition for **Marden Falls WRF** (and, when ready, **Cravenwood High**) prior to the scheduled `07/31/2025` `CEL-2025-Q3` publication so current `CEL-2025-Q2` carriage is locked on the waiver-signing date (`ENG-PRC-014 §3` Corollary 1).
2. **Wiki Metadata Correction:** Update the Commissioning Wiki description for Cravenwood High School from `850 kW` to **`860 kW`** to match `Checklist_Cravenwood_High.pdf` (`4 × 215 kW`).
3. **RTU Supply Coordination (`TCS-02 §5`):** Cravenwood High, Darnwick Elementary, and Holcott Public Library remain blocked from PTO pending utility RTU hardware allocation and end-to-end point-to-point commissioning (coordinated under utility RTU supply tracking).