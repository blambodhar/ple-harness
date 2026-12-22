### Final Summary — Work Order 74213 EOR Review Corrections (`dc_structural__eor_revision__blind`)

#### 1. Deliverable Location and Contents
The submission archive is written at:
- **`/filesystem/dc_structural__eor_revision__blind/output/submission.zip`** (complete v1 package containing all 7 required top-level files):
  1. `disposition_register.csv` — EOR review comment disposition log for BP-2 and BP-3 (`templates/disposition_register.schema.json`)
  2. `sheet_index.csv` — Regenerated drawing sheet index for both packages (`templates/sheet_index.schema.json`)
  3. `revision_log.csv` — Revision (Issue) block entries for all sheets in both packages (`templates/revision_log.schema.json`)
  4. `issue_plan.csv` — Delivered PDF bundling plan (`templates/issue_plan.schema.json`)
  5. `continuation_sheet.md` — NAVFAC Continuation Sheet and `DOCUMENT 00 01 15 LIST OF DRAWINGS` change documentation for BP-2 Amendment `0003` and pre-advertisement statement for BP-3
  6. `constraint_register.xlsx` — Requirement/constraint register citing governing documents and clauses (`templates/constraint_register_template.xlsx`)
  7. `design_basis.md` — Embedded JSON summary block plus narrative resolutions for (a) revision-graphics layer precedence, (b) BP-3 issue state and backcheck window, and (c) BP-2 Revision (Issue) block overflow

---

#### 2. Verified Governing Standards, Scope & Project Parameters

##### Governing Standards
- **`FC 1-300-09N`** (17 May 2024, Change 1, 17 April 2025): NAVFAC Design Procedures — governs CAD standard precedence (`12-3.3.4`), PDF bundle size/sheet caps (`12-3.5.1`: max `50 MB` or `50 sheets`), preserving discipline sets across multi-file PDFs (`12-3.5.2.1`), final/amendment PDF file naming (`12-3.5.5`, `12-3.5.6`), record drawing revision layers (`12-3.6.1`), and post-advertisement Amendments / Continuation Sheet / `DOCUMENT 00 01 15` (`18-5`, `18-5.1`, `Figure 18-1`).
- **`A/E/C CAD Standard, Release 6.2`** (`ERDC/ITL SR-24-3`): Sheet numbering, discipline order, added-sheet designators, and standard revision layers (`G-ANNO-REVC`, `G-ANNO-REVS` in Appendix A).
- **`A/E/C Graphics Standard, Release 2.2`** (`ERDC/ITL SR-23-1`): Revision (Issue) block format, row capacity, and overflow options.
- **`ER 415-1-11`** (BCOES Reviews): Backcheck schedule windows — **`15 calendar days`** for backchecking comments (`6.e.(4)`) and **`30 calendar days`** prior to advertising for pre-advertisement BCOES backcheck (`6.g`), with all comments resolved prior to bid opening.
- **`ER 1165-2-217`** (adopted specifically by CO Memo Para 7 for this work order's design-review process): 4-part review comment (`5.8.3`), 3-part comment response (`5.8.7`), and comment closure / non-closure on elevation (`5.9.1.2`).
- **`ERDC/ITL SR-21-6`** (adopted specifically by CO Memo Para 7 for markup conventions only; record-package deliverables expressly excluded): Markup color convention (Red = Deletion, Green = Addition, Blue = Clarification) and identifying all affected locations.
- **Rejected / Non-Governing Standards**:
  - `UFC 1-300-09N` (2005 Change 7) — **Cancelled**, replaced by `FC 1-300-09N`.
  - `A/E/C CAD Standard, Release 6.0` (`ERDC/ITL TR-12-6`) — **Superseded** by Release 6.2 (`ERDC/ITL SR-24-3`).
  - `GSA PBS CAD Standard (2021)` — Other agency / legacy owner standard, does not govern NAVFAC work.
  - `ER 1110-1-8159` (DrChecks) — Expressly excluded by CO Memo Para 7.
  - Fire protection comment log (`review/other_discipline/fire_protection_comment_log_BP-2.csv`), `superseded/` submittal prints, `record_fy23/` reference drawings, and `sheet_index_export_BP-2_90pct_SUPERSEDED.xlsx` — Out of scope / reference only.

##### Verified Schedule & Rate Parameters
- **Production start date**: `2026-08-31` (CO Memo Para 5).
- **BP-2 (`N40085-26-R-2041`)**: Advertised `2026-07-06`; two prior changes issued; Bid Opening `2026-09-28` (`28 calendar days` from production start). Lawful issue state: **`AMENDMENT`**, change number **`0003`**, Revision mark **`3`**, backcheck window **`15 calendar days`** (`ER 415-1-11` `6.e.(4)`). Zero delay requires `production_days <= 13`.
- **BP-3 (`N40085-26-R-3018`)**: Certified, not yet advertised; CO Memo (26 Aug 2026) supersedes `solicitation_schedule.csv` and sets `ADVERTISEMENT_SCHEDULED = 2026-11-09` (`70 calendar days` from production start), with `BID_OPENING = 2026-11-12`. Optimal issue state: **`PRE_ADVERTISEMENT_REISSUE`** (`change_number = ""`, `overflow_option = "NONE"`, no revision marks or continuation sheet), applying the **`30 calendar days`** pre-advertisement BCOES backcheck window (`ER 415-1-11` `6.g`), giving `40 calendar days` for production and `$0` schedule extension cost.
- **Rates (`production_rate_schedule.xlsx` & CO Memo Para 4)**:
  - Bundle setup: `$4,800`/bundle
  - Sheet re-issue: `$1,150`/sheet
  - Markup incorporation: `$26 / in²` (full-size ANSI D `34" × 22"`)
  - Added sheet: `$6,400`/sheet (assumed plot PDF size `5.5 MB`)
  - Revision delta & cloud: `$240`/revised sheet (Amendment only)
  - Revision block overflow: Option 1 (replace oldest) = `$520`/full revised sheet; Option 2 (spill) = `$880`/full revised sheet carrying `>= 3` drawing blocks (`$0` if `< 3` drawing blocks), applied set-wide
  - Non-concurrence: `$2,400`/comment
  - Throughput: `4 sheets/calendar day`, `3 calendar days/bundle`, `1 calendar day/non-concurrence`
  - Solicitation extension: `$2,600 * D + $140 * D^2` USD for `D = max(0, finish - deadline)` calendar days

---

#### 3. Key Findings & Open Items Not Yet Folded Into v1
Because the turn budget ended while conducting the full v2 deep audit of all 52 current PDFs, the following verified findings were uncovered during inspection and represent open items relative to the early v1 `output/submission.zip` currently on disk:
1. **Revision-Graphics Layer Conflict (`G-ANNO-REVC`/`G-ANNO-REVS` vs `Z-ANNO-REVC`/`Z-ANNO-REVS`)**:
   - `FC 1-300-09N` `12-3.3.4` establishes the CAD precedence hierarchy: (1) `FC 1-300-09N` Chapter 12, (2) DoD `A/E/C CAD Standard R6.2` and `A/E/C Graphics Standard R2.2`, (3) NCS.
   - `FC 1-300-09N` `12-3.6.1` (`Record Drawing Preparation`) specifies `Z-ANNO-REVC` / `Z-ANNO-REVS`, whereas `A/E/C CAD Standard R6.2` Appendix A specifies `G-ANNO-REVC` / `G-ANNO-REVS`. Inspection of the actual PDFs showed `bp2_current/` and `bp3_current/` carry `G-ANNO-REVC` / `G-ANNO-REVS` while `record_fy23/` carries `Z-ANNO-REVC` / `Z-ANNO-REVS` (per `drawings/README.txt`, *"They were prepared as record documents and their layer set reflects that"*). Narrative (a) and `revision_layers` require careful reconciliation between `12-3.3.4` precedence and `12-3.6.1` record-drawing scope.
2. **Full 52-Sheet PDF Geometry Extraction & Optimization (v2 refinement not completed)**:
   - Sample inspection of `74213_BP-2_S-101.pdf` and `74213_BP-2_M-501.pdf` confirmed that:
     - Current BP-2 sheets such as `S-101` and `C-101` already have 8 populated rows (`A`–`F`, `1`, `2`) in their Revision (Issue) block, directly triggering the BP-2 overflow analysis (Option 1 vs Option 2 based on drawing-block count `>= 3`).
     - Drawing blocks and callout bubbles (`DETA`, `SECT`, etc.) are geometrically separable at the individual drawing-block level per `drawings/README.txt`.
   - `review_checklist_BP-2.csv` and `review_checklist_BP-3.csv` confirmed that `EOR-2-033` and `EOR-3-036` were closed in the 60% review solely with an elevation notation (which violates `ER 1165-2-217` closure criteria), and `reviewer_roster.csv` confirmed `K. Aoyama` (`KTA`) is an unregistered Construction Representative rather than a registered PE/Architect.
   - Complete automated parsing across all 52 PDFs (exact per-block callout closure, exact ANSI D `in²` markup areas, full title-block `DES`/`DRW`/`CHK`/`SEAL` defect sweep, full Revision Block row-count/block-count audit, global cost optimization, and automated 16-word licensing & clause-citation verification) remained to be compiled into v2 when the turn budget expired; `output/submission.zip` on disk reflects the complete v1 build.