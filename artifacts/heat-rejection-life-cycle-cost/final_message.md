The turn budget was exhausted during the final document-extraction phase before generating `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`. No deliverable files have been written to `output/submission.zip`.

### Status of Deliverables
- `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`: **Not created** (pending simulation, optimization, DXF/XLSX/CSV/MD generation, and zip packaging).

### Verified Project Criteria & Inputs Extracted Before Stopping

1. **Governing vs. Superseded Documents (`DC-02` Rev 3)**
   - **Adopted**: `DC-02` Rev 3, `EC-01` Rev 0, `UFC 3-410-01` (28 Jul 2025, Change 1), `GSA PBS-P100` (2024), `UFM 3-230-13` (5 Feb 2026), `10 CFR Part 431` Subpart B (2024), `10 CFR Part 436` Subpart A (2024), 2025 Annual Supplement to NIST Handbook 135 (`NISTIR85-3273-40 - V2.xlsx`), `M-401` Rev C, `S-401` Rev C, `E-501` Rev C, `E-601` Rev C (amended by `RFI-034`), `M-601` Rev C, `M-603`, `VD-01` through `VD-05`, `PW-LTR-014`, `PW-LTR-019` (Amendment 1), `UT-01` (Rate GS-L), `WT-01` (Rev 1), `RFI-031`, `RFI-034`, and the EnergyPlus reference source/datasets.
   - **Superseded / Cancelled / Non-adopted** (excluded as authority): `UFC 3-400-02` (2018 C2, cancelled), `UFC 3-230-13` (2023), `M-401` Rev B, `NIST IR 85-3273-39` (2024), Tucson weather file, `UT-01` TOU-2 rider.
   - **Three Documented Conflicts (`DC-02` Table 4)**:
     - `CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1`
     - `CONFLICT 2: ADOPTED UFM 3-230-13 5 February 2026 | SET ASIDE UFC 3-230-13 2023`
     - `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`

2. **Key Hard Constraints Verified**
   - **Materials (`GSA PBS-P100 §5.3.3.11`)**: Galvanized steel (`G-235`) is prohibited on water-contact surfaces; `SS-304`, `SS-316`, and `FRP-PV` (pultruded FRP with Type 304 SS basin) are compliant.
   - **Motor Efficiency (`10 CFR 431.25 Table 5`, 6-pole TEFC)**: Minimum nominal efficiencies are `91.7%` (15 & 20 hp), `93.6%` (30 hp), `94.1%` (40 hp), and `94.5%` (60 hp) — only the Premium motor offering in `VD-02` complies.
   - **Drift (`Section 23 65 00 §2.3`)**: Maximum `0.002%` (`DE-2` and `DE-3` comply; `DE-1` at `0.005%` is excluded).
   - **Sound (`Section 23 65 00 §2.6`)**: Maximum `102 dB` A-weighted sound power per cell (`CTX-1800-S` at `103 dBA` is excluded).
   - **Siting & Clearances (`M-401` Rev C, `S-401` Rev C, `GSA PBS-P100 §5.3.2.3 & §5.3.3.2`)**:
     - Minimum basin-to-roof clearance: `4.0 ft`.
     - Minimum OA intake separation: `25 ft`.
     - Roof equipment zones & structural allowable superimposed loads (no straddling zone boundaries):
       - **CUP**: Equipment zone `x ∈ [8, 82], y ∈ [8, 52]`; `S1` (`x ≤ 46`): `126 psf`, `S2` (`x ≥ 46`): `120 psf`; OA intakes at `(108, 10)` and `(108, 50)`.
       - **ANNEX**: Equipment zone `x ∈ [10, 84], y ∈ [210, 254]`; `S1` (`x ≤ 44`): `128 psf`, `S2` (`x ≥ 44`): `124 psf`; OA intakes at `(110, 212)` and `(110, 252)`.
       - **LAB**: Equipment zone `x ∈ [12, 86], y ∈ [412, 458]`; `S1` (`x ≤ 74`): `126 psf`, `S2` (`x ≥ 74`): `118 psf`; OA intakes at `(112, 414)` and `(112, 456)`.
   - **Electrical MCC Spare Capacities (`E-601` Rev C & `RFI-034`)**: CUP `528.0 kW`, ANNEX `590.0 kW`, LAB `641.14 kW` (`660 kW` minus three `7.5 hp` retained exhaust fans at `0.917` motor and `0.97` VFD efficiency).
   - **Reclaimed Water Allocations & Chemistry (`PW-LTR-014`, `PW-LTR-019`, `WT-01`, `WQP` 2022-07-26)**:
     - Annual allocations: CUP `10,300 kgal/yr`, ANNEX `12,600 kgal/yr` (per Amendment 1), LAB `17,400 kgal/yr`.
     - Makeup water analysis of record (`2022-07-26`): dissolved Ca `109 mg/L` (`272.17 mg/L` as CaCO3), dissolved TDS (ROE 180 °C) `1,720 mg/L`, dissolved silica `16.0 mg/L`, circulating M-alkalinity controlled to `120 ppm` as CaCO3, minimum `PSI = 2·pHs − pHeq ≥ 5.60` at design CWR.

### Remaining Work Not Completed
- Extraction of the exact `UFM 3-230-13` Appendix A PSI tables/equations, silica limit, and EnergyPlus `Psychrometrics.hh`/`.cc` inline formulas.
- Implementation of the full weather-binning, EnergyPlus chiller/tower simulation, water balance, and `EC-01` LCC optimization script across CUP, ANNEX, and LAB.
- Generation and independent verification of `CT_SCHEDULE_{CUP,ANNEX,LAB}.dxf`, `CT_CALC_{CUP,ANNEX,LAB}.xlsx`, `constraint_register.csv`, `design_basis.md`, and packaging into `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`.