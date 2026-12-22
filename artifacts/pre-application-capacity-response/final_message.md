The DER Program Office's formal written response to Northline Renewables LLC's pre-application request dated **07/02/2025** on **Feeder ALN-108** (*Elderpine Solar I*, 3.00 MW-AC pure generation) has been completed as of the **07/14/2025** record cutoff, filed in both the local workspace and the Program Office's document store correspondence folder, and fully recorded in OpenProject case tracking prior to the **08/15/2025** Alleron Municipal League response.

---

### 1. Deliverables & Filing Locations

| Artifact | Location / Identifier | Status & Verification |
|---|---|---|
| **Local Deliverable (Word Document)** | `/filesystem/ALN-108_PreApplication_Response.docx` | Complete (`25,787` bytes, 12 Letter pages, 12 structured data tables + native OOXML vector waterfall chart, SHA-256 `278cd448cd6dbbd458a833f73f9e3ef9d53f853125dbd5ab78a41f4d1686dda0`) |
| **Document Store Filing (Nextcloud)** | `/DER_Program/Correspondence/ALN-108_PreApplication_Response.docx` | Uploaded & verified via download-back (`25,787` bytes, exact SHA-256 byte match) |
| **OpenProject — Pre-Application Case** | **Project 3** (*DER Program Backlog Review*), **WP #44** (*Respond to the Feeder ALN-108 pre-application request*) | Disposition and addendum recorded; **Status: Closed (`100%`)**, Assignee: `June Halloway` |
| **OpenProject — Follow-Up #1 (HCM Refresh)** | **Project 3**, **WP #47** (*Priority Hosting Capacity Map Refresh — Feeder ALN-108 & Overdue HCM-2024-Q2 Quarterly Update*) | Logged (`New`, Priority: `High`, Assignee: `June Halloway`, Due: `2025-08-08`, Version 5 *League Response*) |
| **OpenProject — Follow-Up #2 (Pre-App Dialogue)** | **Project 3**, **WP #48** (*Schedule Pre-Application Dialogue — Northline Renewables LLC (Feeder ALN-108 / Elderpine Solar I)*) | Logged (`New`, Priority: `Normal`, Assignee: `June Halloway`, Due: `2025-07-25`, Version 5 *League Response*) |

---

### 2. The Call & Key Engineering Determinations (as of 07/14/2025)

1. **Formal Disposition (The Call): CANNOT CONFIRM / DENY Written Confirmation of 3.00 MW-AC Available Capacity on Feeder ALN-108.**
   - Northline Renewables LLC's request for written confirmation that **3.00 MW-AC** of pure-generation capacity is currently available on Feeder ALN-108 (Elderpine Substation, 13.2 kV) is **declined** on two independent grounds:
     1. **Capacity Deficit:** Netted unencumbered hosting capacity on Feeder ALN-108 as of **07/14/2025** is **0.80 MW (800 kW)**—a **2.20 MW shortfall** (`73.3%` of published baseline consumed) relative to the 3.00 MW-AC request.
     2. **Non-Binding Regulatory Status:** Under **Alleron Energy Tariff Vol. III §12**, **HCM-2024-Q2** (Title Block R8–R11), and **PLN-ALN-108-2024-10 §5**, neither the Hosting Capacity Map nor a pre-application planning estimate constitutes a binding capacity reservation, interconnection commitment, or waiver of formal interconnection studies. Binding capacity and upgrade requirements are established only through a completed formal application, technical screening / Supplemental Review (`SRP-3 Rev 3`) / System Impact Study (`Tariff §12.1`, `DIS-01 Rev 4`), and an executed Interconnection Service Agreement (ISA).

2. **Feeder ALN-108 Netting Waterfall (Point-in-Time Planning Estimate = `0.80 MW`):**

   | Step / Project ID | Applicant | Queue Date | Status (`07/14/2025`) | MW-AC | Adjustment | Running Net (MW) | Basis |
   |---|---|---|---:|---:|---:|---:|---|
   | Published HCM Baseline (`HCM-2024-Q2`) | — | `05/15/2024` | Published (`425` days stale) | `3.00` | — | **`3.00`** | Pure Generation (`13.2 kV` Elderpine Sub); `04/2024` model |
   | `PXA-2023-0894` | Meadowlark Solar LLC | `11/20/2023` | System Impact Study | `1.10` | `0.00` | **`3.00`** | Pre-publication; already embedded in `HCM-2024-Q2` baseline (`PLN-ALN-108-2024-10 §3`) |
   | `PXA-2024-0091` | Thornridge Agro Energy LLC | `04/03/2024` | ISA Executed | `0.69` | `0.00` | **`3.00`** | Pre-publication; already embedded in `HCM-2024-Q2` baseline (`PLN-ALN-108-2024-10 §3`) |
   | `PXA-2024-0231` | Grantwyck Solar LLC | `09/18/2024` | System Impact Study | `1.20` | `−1.20` | **`1.80`** | Post-publication; captured in `PLN-ALN-108-2024-10` interim `1.80 MW` |
   | `PXA-2025-0044` | Cindermere Renewables LLC | `02/06/2025` | Technical Screening | `1.00` | `−1.00` | **`0.80`** | Post-study addition; supersedes `PLN-ALN-108-2024-10` per §5 |
   | **Netted Available Capacity (`07/14/2025`)** | — | — | **Non-Binding Estimate** | — | **`−2.20`** | **`0.80 MW`** | **`800 kW` available; `2.20 MW` shortfall vs. `3.00 MW` request** |

   - **No double-deduction:** `PXA-2023-0894` (`1.10 MW`) and `PXA-2024-0091` (`0.69 MW`) were explicitly confirmed in `PLN-ALN-108-2024-10 §3` as already modeled in the April 2024 HCM baseline and are therefore not deducted a second time.
   - **Interim study superseded:** `2024-10-15_ALN-108_Planning_Study.docx` (`PLN-ALN-108-2024-10`) reported `1.80 MW` after accounting for `PXA-2024-0231`, but its own §5 states that any subsequent queue addition supersedes that figure—which occurred when `PXA-2025-0044` (`1.00 MW`) entered on `02/06/2025`.

3. **Standards Conflict & Protection Advisory for Category 2 (`500 kW – 1 MW`) — Option A (`≤ 0.80 MW-AC`):**
   - If Northline downsizes or limits export to `≤ 0.80 MW-AC` on Feeder ALN-108, the project falls in **Category 2 (`500 kW – 1 MW`)**, where an active standards conflict exists between **`DIS-01 Rev 4` Table 5-1** (*"POI recloser: not required"*) and **`DPS-07 Rev 2 §4.2`** (utility-owned POI recloser required for every export-capable in-scope site `≥ 500 kW`, with no exceptions).
   - Per **`ERP-9 Rev 2 §3`** and Engineering Bulletin **`EB-2025-03`**, every Category 2 pure-export application must be routed immediately via **Form ER-11** to Distribution Protection Engineering (`10–30` business day SLA per `ERP-9 §4`; no screening hold permitted). Both resolved Category 2 pure-export precedents in `ERP-9` Attachment 3 (`ER-11-2025-004` and `ER-11-2025-009`) **required a utility-owned POI recloser** (`~8-month` procurement lead time per `2025-06_Supplier_Lead_Time_Report.xlsx`). Northline is explicitly advised **not** to assume Category 2 avoids a POI recloser.
   - **Controlled-Capacity Export Limiting (`DIS-01 Rev 4 §3.6`):** Northline may evaluate a higher AC nameplate paired with a recognized export limit `≤ 0.80 MW-AC` using UL 1741 / UL 3141 Power Control System (PCS) certification and a Control Narrative, enforced via mandatory live SCADA/RTU telemetry (`TCS-02 §5`) and—where a utility POI recloser is specified—its ANSI 32 directional-power element.

4. **Pathway Options, Backlog Context & Standing Compliance Requirements:**
   - **Option A (`≤ 0.80 MW-AC` on ALN-108):** Category 2; subject to `Form ER-11` referral, potential utility POI recloser (`~8-month` lead time), mandatory RTU/SCADA (`TCS-02 §5`), and `§3.6` PCS option.
   - **Option B (`3.00 MW-AC` on ALN-108):** Category 3 (`1 MW – 5 MW`); full System Impact Study (`Tariff Vol. III §12.1`, `DIS-01 Rev 4`, `SRP-3 Rev 3`), anticipated distribution upgrades for the `2.20 MW` shortfall, mandatory utility POI recloser + RTU/SCADA, and substantial schedule risk to Northline's Q4 2026 commercial operation target given `~8-month` RTU/recloser procurement lead times (`SCADA-EQP-2025-06`), **`62` applications past study timelines** program-wide (`2025-07-14_Active_Queue_Report.xlsx`, `Totals` tab: `380` active, `140` on hold), and **`44` tracked SIS studies** (`19` in progress, **`12` past target completion**, `13` complete per `SIS_Backlog_Status_2025-07.xlsx` / `DPG-SIS-BL-2025-07`).
   - **Option C (Alternative Elderpine Substation `13.2 kV` Pure-Generation Feeders):** **`ALN-097`** (`6.10 MW` published) and **`ALN-103`** (`5.50 MW` published) both show **`0` active queue entries** (`2025-07-14_Active_Queue_Report.xlsx`) and **`0` hits** in feeder-indexed companion registers (`Standards_Conflict_Hold_List.xlsx`, `SIS_Backlog_Status_2025-07.xlsx`) as of `07/14/2025`, subject to parcel proximity and Distribution Planning's unmapped-register verification (`WP #47`).
   - **Standing Compliance Advisories:** Certified equipment listed on **`CEL-2025-Q2`** (not superseded `CEL-2024-Q4`), live verified SCADA/RTU telemetry prior to PTO (`TCS-02 §5`), and strict **post-ISA capacity/POI lock-in** (`Tariff Vol. III §12.6`, `DIS-01 Rev 4 §7`; note `Tariff §12.4` governs Deemed Withdrawal).

5. **Portfolio-Wide Hosting Capacity Map Audit (`HCM-2024-Q2`, 34 Feeders `ALN-014`–`ALN-280`):**
   - `HCM-2024-Q2` (`05/15/2024`) is **`425` calendar days old** (**4 missed quarterly updates**: Q3 2024 through Q2 2025), triggering all three priority refresh criteria in `HCM-2024-Q2` Title Block R11.
   - Programmatic reconciliation across all **34** published feeders identified **5 materially eroded feeders**, including **2 net oversubscribed feeders**, all logged in **WP #47** for `HCM-2025-Q3` refresh by **08/08/2025**:
     1. **`ALN-014`** (Ashborne `12.47 kV`, Net Metering): `4.60 − 5.39 MW` (`8` post-pub entries) = **`−0.79 MW`** (`117.2%` consumed — *oversubscribed*)
     2. **`ALN-205`** (Larkspur Ridge `12.47 kV`, Net Metering): `3.70 − 4.05 MW` (`4` post-pub entries) = **`−0.35 MW`** (`109.5%` consumed — *oversubscribed*)
     3. **`ALN-042`** (Brackenmoor `13.2 kV`, Pure Generation): `2.70 − 2.20 MW` (`1` post-pub entry) = **`0.50 MW`** (`81.5%` consumed)
     4. **`ALN-108`** (Elderpine `13.2 kV`, Pure Generation): `3.00 − 2.20 MW` (`2` post-pub entries) = **`0.80 MW`** (`73.3%` consumed — *subject request*)
     5. **`ALN-198`** (Kettlebrook `13.2 kV`, Mixed): `2.80 − 1.89 MW` (`3` post-pub entries) = **`0.91 MW`** (`67.5%` consumed)

---

### 3. Assumptions, Data Qualifications & Open Follow-Up Items

- **Companion Register Qualification (`9` Registers Checked):** The `2` feeder-indexed companion registers (`Standards_Conflict_Hold_List.xlsx` and `SIS_Backlog_Status_2025-07.xlsx`) returned `0` entries on `ALN-108`, `ALN-097`, and `ALN-103`. The remaining `7` companion registers (`2025-07-14_On_Hold_Queue_Report.xlsx`, `Existing_DER_Register_Extract.xlsx`, `Withdrawal_Notice_Log.xlsx`, `Construction_WO_Payment_Ledger.xlsx`, `Abnormality_Hold_List.xlsx`, `Completed_Sites_Awaiting_Equipment.xlsx`, and `SOC_PTO_Hold_Log.xlsx`) do not contain a `Feeder` column; `0` Project-ID matches were found for the 4 active ALN-108 projects, and a GIS/ICQ feeder cross-check for any unindexed on-hold, post-`05/15/2024` PTO, or equipment-awaiting projects on `ALN-108`, `ALN-097`, and `ALN-103` is explicitly assigned to Distribution Planning in **WP #47**.
- **Linear Netting Caveat:** The `0.80 MW` figure is an arithmetic netting estimate from the `04/2024` `HCM-2024-Q2` baseline; actual steady-state thermal, voltage, reverse-power-flow, and fault-current limits require the full ALN-108 power-flow re-study scheduled under **WP #47** (`due 2025-08-08`).
- **Pending Actions Tracked in OpenProject:** Distribution Planning's ALN-108 re-study and `HCM-2025-Q3` 34-feeder refresh (**WP #47**, due `08/08/2025` ahead of the `08/15/2025` Alleron Municipal League submission) and the joint pre-application dialogue with Peter Ashford of Northline Renewables LLC (**WP #48**, due `07/25/2025`).