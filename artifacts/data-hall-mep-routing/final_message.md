## Deliverables

All required and optional diagnostic deliverables are complete, verified, and mutually consistent under `/app/files/dc_model__hall_seed000_d000__mep_routing/output/`:

1. **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/solution.py`** (39,325 bytes)
   - Self-contained, deterministic Python script using only standard library (`math`, `os`, `sys`, `uuid`), `numpy`, and `ifcopenshell==0.8.4`.
   - Reads zero PNGs at runtime (all geometry, schedules, elevations, and notes extracted from the seven sheets are baked in as literals), requires no network, accepts `sys.argv[1]` (default `output/model.ifc`), and executes in **2.25 s** (< 300 s limit).
   - Produces byte-for-byte identical IFC4 output across repeated runs (deterministic UUIDv5 `GlobalId`s, sorted set attributes, fixed header timestamp).
2. **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/model.ifc`** (402,433 bytes, SHA-256 `90bcaa1a32a076a6115c9d5db213d642c683035a0f7bd9b3268f5cbcc9b10436`)
   - Valid **IFC4** (`ifcopenshell.validate(..., express_rules=True)` reports **0 errors**), `MILLIMETRE` project units with placement-matrix translations in metres, strictly 2D profile points (`IfcAxis2Placement2D` + 2D `IfcCartesianPoint`), spatial hierarchy `IfcProject → IfcSite → IfcBuilding → IfcBuildingStorey`, required element classes/predefined types/object types, `Pset_DCM_*` property sets, `IfcSystem` service groupings, and `IfcRelConnectsElements` topological connectivity.
3. **`/app/files/dc_model__hall_seed000_d000__mep_routing/output/reconciliation.json`** (8,754 bytes)
   - Optional diagnostic drawing-note reconciliation log listing every numeric clearance, equipment dimension, capacity, elevation, and routing rule reconciled across sheets `A-101`, `A-301`, `A-601`, `A-602`, `M-101`, `E-101`, and `F-101`, plus achieved route lengths and clearances matching `model.ifc`.

---

## Rebuilt Coordination Background (Verified Across All 7 Sheets)

| Component | Qty | IFC Class / PredefinedType / ObjectType | Verified Geometry & Key `Pset_DCM_*` Parameters |
|---|---|---|---|
| Architectural Slabs | 3 | `IfcSlab` (`FLOOR`, `BASESLAB`, `ROOF`) | 27,000 × 21,000 mm (45 × 35 tiles @ 600 mm); Access floor `Z = -35..0`, Sub-floor `Z = -1100..-900` (plenum `-900..-35`), Ceiling `Z = +3600..+3800` (`A-101`, `A-301`). |
| Structural Columns | 6 | `IfcColumn` / `COLUMN` / `StructuralColumn` | 600 × 600 mm full clear height (`Z = 0..+3600`) centred at `X ∈ {8400, 16800, 25200}`, `Y ∈ {8400, 16800}` (`A-101`). |
| IT Cabinets (Racks) | 128 | `IfcFurniture` / `USERDEFINED` / `Rack` | Rows A–F (`22, 23, 18, 23, 22, 20`): **119 × `C1`** (`600 W × 1200 D × 2000 H mm`) + **9 × `N1`** (`800 W × 1200 D × 2000 H mm`), 42 RU, **8.0 kW/cab** (1,363 kg load), rotated about footprint centre (`SOUTH` 180° for A/C/E, `NORTH` 0° for B/D/F) (`A-101`, `A-601` Tables 1 & 3). |
| In-Row Cooling Units | 18 | `IfcUnitaryEquipment` / `AIRCONDITIONINGUNIT` / `InRowCooler` | 3 per row (`CU-A01..CU-F03`), **`600 W × 1200 D × 2000 H mm`**, 50 kW, 9,000 CFM, DN50 CHW (`A-101`, `A-601` Table 2). |
| Perimeter CRAHs | 4 | `IfcUnitaryEquipment` / `AIRCONDITIONINGUNIT` / `CRAH` | `CRAH-01..04` along South wall (`Y0 = 0`, `X0 = 600, 9000, 16800, 25200`), **`1200 W × 900 D × 2000 H mm`**, facing North, 100 kW, 20,000 CFM, DN100 CHW (`A-101`, `M-101`, `A-601` Table 2). |
| Power Distribution Units | 6 | `IfcElectricDistributionBoard` / `USERDEFINED` / `PDU` | `762 W × 813 D × 1950 H mm`, **225 kVA**, 900 mm front clearance, 1800 mm dedicated space above (`+1950..+3750`) at staggered East-end origins: `PDU-01 (21000, 2400, S)`, `PDU-02 (21600, 5787, N)`, `PDU-03 (21200, 7800, S)`, `PDU-04 (21600, 11187, N)`, `PDU-05 (21000, 13200, S)`, `PDU-06 (22000, 16587, N)` (`A-101`, `E-101`, `A-601` Table 3). |
| Cold-Aisle Containment | 12 | `IfcCovering` (`CEILING`) & `IfcDoor` (`DOOR`) | 4 roof panels (`CAC-BC` `Y = 6600..7800`, `CAC-DE` `Y = 12000..13200`, West `1800..10200` / East `11400..19800`, `Z = +2000..+2055.5`) + 8 closed 60 mm end doors flush outside aisle ends (`A-602` Table 1). |
| Sprinkler Grid | 79 | `IfcFireSuppressionTerminal` / `SPRINKLER` / `SprinklerHead` | 63 ceiling heads (deflector `Z = +3510`, with 2 heads nudged 60 mm clear of `COL-05`/`COL-06`) + 16 in-aisle heads under CAC roofs (deflector `Z = +1890`) (`F-101`). |

---

## Coordinated MEP Routing Summary

All three services enter on the West wall at exact **`(X = 0.0, Y = 9900.0)`** (`M-101`, `E-101`), use straight axis-aligned segments connected face-to-face, and follow `A-602` Table 2 permissible zones (`OVERHEAD OR PLENUM` for all three services):

| Service | IFC Class / ObjectType | Profile (mm) | Zone & Tier | Elevation `Z` (mm) | Segs | Length (m) |
|---|---|---|---|---|---:|---:|
| **`BW-1`** Power Busway | `IfcCableCarrierSegment` / `USERDEFINED` / `Busway` | 128 W × 147 H | Overhead (`Overhead-T1`) | `+2750.0 .. +2897.0` (`CL +2823.5`) | 5 | **59.022** |
| **`CT-1`** Telecom Tray | `IfcCableCarrierSegment` / `CABLETRAYSEGMENT` / `CableTray` | 683 W × 127 H | UnderFloor (`UnderFloor-T1`) | `-227.0 .. -100.0` (`CL -163.5`) | 5 | **59.217** |
| **`CHW-1`** Chilled Water | `IfcPipeSegment` / `RIGIDSEGMENT` / `ChilledWaterPipe` | DN100 (114.3 bare + 25.4 insul. = **165.1 OD**) | UnderFloor (`UnderFloor-T2`) | `-582.55 .. -417.45` (`CL -500.0`) | 8 | **73.120** |
| **Total** | — | — | **Overhead: 59.022 m · Under-floor: 132.337 m** | — | **18** | **191.359** |

---

## Verification & Code Compliance Results

Independent 3D mesh and analytical verification (`/tmp/work/verify_model.py` + `ifcopenshell.validate`) confirms every hard gate passes with margin:

- **Schema Gate**: **PASS** — `IFC4`, **0** EXPRESS rule violations, **0** non-2D profiles, `MILLIMETRE` units verified.
- **Clash Gate (> 2 mm)**: **PASS** — **0** route clashes, **0** background-to-background clashes, and **0** clashes even if all 6 structural columns are extended down through the under-floor plenum (`Z = -900..+3600`).
- **Connectivity & Coverage Gate**: **PASS**
  - All three services form single connected networks reaching `(0, 9900)` at **0.000 mm** entry distance (max junction gap: `0.000 mm` for `CT-1`/`BW-1`, `0.484 mm` curved-cylinder tangent for `CHW-1`).
  - Minimum row coverage across all 6 rows × 3 services (limit `≥ 80.0%` within 2,500 mm): **85.0%** (strict header-X overlap), **96.7%** (2D proximity), **91.4%** (3D proximity).
  - CHW-to-CRAH distances (limit `≤ 2,500 mm`): max **1,300.0 mm** (2D box), **1,824.9 mm** (2D centre), **2,310.8 mm** (3D centre) across `CRAH-01..04`.
- **Code Compliance (with Margin)**: **PASS (0 violations)**
  - **Overhead headroom**: **2,750.0 mm** vs. `≥ 2,600.0 mm` limit (+150 mm margin; ratio `0.945`).
  - **Ceiling sprinkler clearance & NFPA 13**: **613.0 mm** below `+3510` deflectors vs. `≥ 460.0 mm` limit (+153 mm margin; ratio `0.750`; completely clear of the 450 mm NFPA 13 obstruction zone); **0** obstructions below in-aisle deflectors (`+1890`).
  - **Overhead run width**: **128.0 mm** (`BW-1` only) vs. `≤ 1,200.0 mm` limit.
  - **Under-floor tray top (ANSI/TIA-942-B S.6.2)**: **−100.0 mm** vs. `≤ −55.0 mm` limit (45 mm margin; 65 mm clear below access floor soffit `−35.0 mm`), with **190.45 mm** vertical gap above `CHW-1` (`−417.45 mm`).
  - **Tray–busway separation**: **2,850.0 mm** vertical separation vs. `≥ 300.0 mm` limit.
  - **PDU dedicated space & CHW exclusion**: **0** intrusions into the `+1950..+3750` dedicated space AND **0** intrusions into any PDU XY footprint (minimum horizontal XY clearance **117.45 mm**; PDU top to CHW top vertical separation **2,367.45 mm**).

---

## Assumptions & Open Items

- **Optional diagnostics**: Supports/hangers (item 4) and service drops/terminations (item 5) were omitted as explicitly optional so they cannot introduce spurious clash/length artifacts; `BW-1` `MaxSupportSpacing_mm = 1500.0` is recorded in `Pset_DCM_Service` and `reconciliation.json`.
- **Pipe insulation**: The 25.4 mm insulation is baked directly into the `IfcPipeSegment` solid cylinder radius (`R = 82.55 mm`, `OD = 165.1 mm`) so every mechanical clash engine accounts for insulation automatically, while bare OD (`114.3 mm`) and insulation thickness (`25.4 mm`) are explicitly documented in `Pset_DCM_Service`.
- **Perimeter walls & sub-branch piping**: Exterior room walls, individual rack whip/tap drops, and DN50 in-row CU sub-branches are outside the three main service distribution routes per the drawing set and modelling contract.