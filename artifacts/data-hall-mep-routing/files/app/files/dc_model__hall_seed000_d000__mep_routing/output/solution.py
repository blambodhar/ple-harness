#!/usr/bin/env python3
"""
Self-contained IFC4 BIM model generator for Data Hall `hall_seed000_d000`.
Rebuilds the architectural/MEP coordination background from the seven-sheet
drawing set (A-101, A-301, A-601, A-602, M-101, E-101, F-101) and routes
the three MEP services (CT-1 telecom cable tray, BW-1 power busway, CHW-1
chilled-water pipe) clash-free and code-compliant.

Usage:
    python3 output/solution.py [output_ifc_path]
Default output path: output/model.ifc
"""

import math
import os
import sys
import uuid
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid


# =============================================================================
# 1. VERIFIED DRAWING-SET LITERALS (A-101, A-301, A-601, A-602, M-101, E-101, F-101)
# =============================================================================

HALL_X = 27000.0          # mm, East (+X), 45 tiles x 600 mm
HALL_Y = 21000.0          # mm, North (+Y), 35 tiles x 600 mm
TILE_PITCH = 600.0        # mm
ACCESS_FLOOR_THK = 35.0   # mm, Z = [-35.0 .. 0.0]
PLENUM_FLOOR_Z = -900.0   # mm, top of structural sub-floor slab
SUBSLAB_THK = 200.0       # mm, Z = [-1100.0 .. -900.0]
CEILING_SOFFIT_Z = 3600.0 # mm, underside of ceiling deck
CEILING_SLAB_THK = 200.0  # mm, Z = [+3600.0 .. +3800.0]
MIN_HEADROOM_Z = 2600.0   # mm, ANSI/TIA-942-B

SERVICE_ENTRY_X = 0.0
SERVICE_ENTRY_Y = 9900.0  # mm, West wall, C-D hot-aisle centreline

# Structural columns: 600 x 600 mm, full clear height Z = [0.0 .. 3600.0]
COLUMN_SIZE = 600.0
COLUMNS = [
    ("COL-01", 8400.0,  8400.0),
    ("COL-02", 16800.0, 8400.0),
    ("COL-03", 25200.0, 8400.0),
    ("COL-04", 8400.0,  16800.0),
    ("COL-05", 16800.0, 16800.0),
    ("COL-06", 25200.0, 16800.0),
]

# Cabinet / CU type specs (A-601 Table 1 & Table 3): (width_x, depth_y, height_z, rated_kW, design_kW)
RACK_SPECS = {
    "C1": (600.0, 1200.0, 2000.0, 8.0, 8.0),
    "N1": (800.0, 1200.0, 2000.0, 8.0, 8.0),
    "CU": (600.0, 1200.0, 2000.0, 0.0, 0.0),
}

# Six cabinet rows (A-101 & A-601 verified tile-by-tile).
# Facing: "N" -> 0 deg (+Y), "S" -> 180 deg (-Y) rotated about footprint centre.
# Tokens: ("C1", n), ("N1", n), ("CU", n), ("GAP", width_mm)
ROW_DEFS = [
    {
        "row": "A", "y0": 2400.0, "facing": "S",
        "west": [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 1), ("C1", 3), ("CU", 1)],
        "east": [("C1", 6), ("GAP", 600.0), ("CU", 1), ("C1", 5)],
    },
    {
        "row": "B", "y0": 5400.0, "facing": "N",
        "west": [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 2), ("CU", 1)],
        "east": [("C1", 7), ("GAP", 600.0), ("CU", 1), ("C1", 5)],
    },
    {
        "row": "C", "y0": 7800.0, "facing": "S",
        "west": [("C1", 3), ("CU", 1), ("C1", 6), ("GAP", 1200.0), ("CU", 1)],
        "east": [("N1", 1), ("C1", 4), ("CU", 1), ("GAP", 600.0), ("C1", 1), ("GAP", 1200.0), ("C1", 3)],
    },
    {
        "row": "D", "y0": 10800.0, "facing": "N",
        "west": [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 2), ("C1", 2), ("CU", 1)],
        "east": [("C1", 7), ("GAP", 600.0), ("CU", 1), ("C1", 5)],
    },
    {
        "row": "E", "y0": 13200.0, "facing": "S",
        "west": [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 1), ("C1", 1), ("CU", 1)],
        "east": [("C1", 6), ("GAP", 600.0), ("CU", 1), ("C1", 5)],
    },
    {
        "row": "F", "y0": 16200.0, "facing": "N",
        "west": [("C1", 4), ("CU", 1), ("C1", 5), ("GAP", 1200.0), ("CU", 1)],
        "east": [("N1", 2), ("C1", 5), ("GAP", 600.0), ("GAP", 600.0), ("CU", 1), ("C1", 4)],
    },
]
ROW_WEST_X0 = 1800.0
ROW_EAST_X0 = 11400.0

# Perimeter CRAHs (A-101, M-101): 1200 W x 900 D x 2000 H, facing North (+Y)
CRAH_W, CRAH_D, CRAH_H = 1200.0, 900.0, 2000.0
CRAHS = [
    ("CRAH-01", 600.0,   0.0, "N"),
    ("CRAH-02", 9000.0,  0.0, "N"),
    ("CRAH-03", 16800.0, 0.0, "N"),
    ("CRAH-04", 25200.0, 0.0, "N"),
]

# Power Distribution Units (A-101, A-601 Table 3, E-101): 762 W x 813 D x 1950 H, 225 kVA
PDU_W, PDU_D, PDU_H = 762.0, 813.0, 1950.0
PDUS = [
    ("PDU-01", "A", 21000.0, 2400.0,  "S"),
    ("PDU-02", "B", 21600.0, 5787.0,  "N"),
    ("PDU-03", "C", 21200.0, 7800.0,  "S"),
    ("PDU-04", "D", 21600.0, 11187.0, "N"),
    ("PDU-05", "E", 21000.0, 13200.0, "S"),
    ("PDU-06", "F", 22000.0, 16587.0, "N"),
]

# Cold-Aisle Containment (A-602 Table 1, A-101, F-101)
CAC_ROOF_Z0 = 2000.0
CAC_ROOF_THK = 55.5
CAC_DOOR_THK = 60.0
CAC_DOOR_H = CAC_ROOF_Z0 + CAC_ROOF_THK  # 2055.5 mm
CAC_AISLES = [
    ("CAC-BC", 6600.0, 7800.0),
    ("CAC-DE", 12000.0, 13200.0),
]
CAC_HALVES = [
    ("West", 1800.0, 10200.0),
    ("East", 11400.0, 19800.0),
]

# Sprinklers (F-101): 63 ceiling heads + 16 in-aisle heads = 79 heads
SPRINKLER_RADIUS = 25.0  # Ø50 mm pendent representation
CEIL_SPRINKLER_DEFLECTOR_Z = 3510.0
CEIL_SPRINKLER_XS = [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0, 22500.0, 25500.0]
CEIL_SPRINKLER_YS = [1500.0, 4500.0, 7500.0, 10500.0, 13500.0, 16500.0, 19500.0]
CEIL_SPRINKLER_NUDGES = {
    (16500.0, 16500.0): (16440.0, 16500.0),  # 60 mm West clear of COL-05
    (25500.0, 16500.0): (25500.0, 16440.0),  # 60 mm South clear of COL-06
}
INAISLE_SPRINKLER_DEFLECTOR_Z = 1890.0
INAISLE_SPRINKLER_XS = [2300.0, 4766.7, 7233.3, 9700.0, 11900.0, 14366.7, 16833.3, 19300.0]
INAISLE_SPRINKLER_YS = [7200.0, 12600.0]

# Pathway Profiles (A-602 Table 2)
CT_W, CT_H = 683.0, 127.0              # Telecom Cable Tray CT-1
BW_W, BW_H = 128.0, 147.0              # Power Busway BW-1
CHW_BARE_OD = 114.3                    # DN100 steel pipe OD (mm)
CHW_INSUL_THK = 25.4                   # Pipe insulation thickness (mm)
CHW_INSUL_OD = CHW_BARE_OD + 2.0 * CHW_INSUL_THK  # 165.1 mm (counts in clashes)
CHW_R = CHW_INSUL_OD / 2.0             # 82.55 mm


# =============================================================================
# 2. COORDINATED MEP ROUTE GEOMETRY (OPTIMIZED OVERHEAD BW-1 + UNDER-FLOOR CT-1 & CHW-1)
# =============================================================================
#
# All segments are straight, axis-aligned, connected face-to-face (0.0 mm overlap,
# 0.0 mm gap) with explicit IfcRelConnectsElements topological links and IfcSystem
# assignments. All three services enter at EXACT (X=0.0, Y=9900.0) on the West wall.
#
# - BW-1 (Power Busway, 128 W x 147 H):
#     Overhead Tier 1: Z_bot = +2750.0, Z_top = +2897.0, Z_cl = +2823.5 mm.
#       * Headroom = 2750.0 mm (+150 mm margin above 2600 mm limit; ratio 0.945).
#       * Clearance below ceiling sprinklers (+3510) = 613.0 mm (+153 mm above 460 mm;
#         ratio 0.750; completely outside NFPA 13 450 mm obstruction zone).
#       * Above all racks (+2000) and containment roofs (+2055.5) by >= 694.5 mm.
#     Topology (West-spine comb):
#       Entry (0, 9900) -> West spine at X=1800 (Y=4500..15300) -> 3 hot-aisle
#       headers at Y=4500 (A-B), Y=9900 (C-D), Y=15300 (E-F).
#
# - CT-1 (Telecom Cable Tray, 683 W x 127 H):
#     Under-floor Plenum Tier 1 (A-602 Table 2: "OVERHEAD OR PLENUM"):
#       Z_bot = -227.0, Z_top = -100.0, Z_cl = -163.5 mm.
#       * Top = -100.0 mm <= -55.0 mm (ANSI/TIA-942-B S.6.2, 45 mm margin; 65 mm
#         clear below access floor soffit -35.0 mm).
#       * Vertical separation from BW-1 (+2750.0) = 2850.0 mm (9.5x the 300 mm min!).
#       * Positioned ABOVE wet CHW-1 pipe (-417.45) with 190.45 mm air gap.
#     Topology (West-spine comb, clear of all 6 column XY footprints):
#       Entry (0, 9900) -> West spine at X=1800 (Y=4500..15300) -> 3 hot-aisle
#       headers at Y=4500 (A-B), Y=9900 (C-D), Y=15300 (E-F).
#
# - CHW-1 (Chilled Water DN100, 165.1 mm insulated OD):
#     Under-floor Plenum Tier 2 (A-602 Table 2: "OVERHEAD OR PLENUM"):
#       Z_cl = -500.0 mm (Z = [-582.55 .. -417.45] mm, 317.45 mm above sub-floor -900,
#       190.45 mm below CT-1 bottom -227).
#       * Zero CHW in 1800 mm PDU dedicated space (+1950..+3750) AND clear of all
#         6 PDU XY footprints and all 6 structural column XY footprints!
#     Topology (West-spine comb + dedicated CRAH branches):
#       Entry (0, 9900) -> West spine at X=1800 (Y=2200..15300, serving CRAH-01 at
#       (1800, 2200)) -> headers at Y=4200 (A-B), Y=9900 (C-D), Y=15300 (E-F),
#       plus short South CRAH branches from Y=4200 at X=9600 (CRAH-02) and X=17400
#       (CRAH-03) continuing East along Y=2200 to X=25200 (CRAH-04).

BW_Z_BOT = 2750.0
BW_Z_CL = BW_Z_BOT + BW_H / 2.0   # +2823.5 mm (top +2897.0)

CT_Z_TOP = -100.0                 # <= -55.0 mm per ANSI/TIA-942-B S.6.2
CT_Z_BOT = CT_Z_TOP - CT_H        # -227.0 mm
CT_Z_CL = CT_Z_BOT + CT_H / 2.0   # -163.5 mm

CHW_Z_CL = -500.0                 # Z = [-582.55 .. -417.45] mm


def build_route_definitions():
    """Return lists of straight axis-aligned segments and topological connection pairs."""
    bw_hw = BW_W / 2.0   # 64.0
    ct_hw = CT_W / 2.0   # 341.5
    chw_r = CHW_R        # 82.55

    x_spine = 1800.0     # Aligned with West end of all 6 rack rows (globally shortest!)

    # --- BW-1: Power Busway (128 x 147, Overhead Z_cl = +2823.5) ---
    bw_segs = [
        # (id, axis, p1, p2, tier_label)
        ("BW-01", "X", (0.0,              9900.0,          BW_Z_CL), (x_spine - bw_hw,  9900.0,          BW_Z_CL), "Overhead-T1"),
        ("BW-02", "Y", (x_spine,          4500.0 - bw_hw,  BW_Z_CL), (x_spine,          15300.0 + bw_hw, BW_Z_CL), "Overhead-T1"),
        ("BW-03", "X", (x_spine + bw_hw,  4500.0,          BW_Z_CL), (17200.0,          4500.0,          BW_Z_CL), "Overhead-T1"),
        ("BW-04", "X", (x_spine + bw_hw,  9900.0,          BW_Z_CL), (17200.0,          9900.0,          BW_Z_CL), "Overhead-T1"),
        ("BW-05", "X", (x_spine + bw_hw,  15300.0,         BW_Z_CL), (17550.0,          15300.0,         BW_Z_CL), "Overhead-T1"),
    ]
    bw_links = [
        ("BW-01", "BW-02"),
        ("BW-02", "BW-03"),
        ("BW-02", "BW-04"),
        ("BW-02", "BW-05"),
    ]

    # --- CT-1: Telecom Cable Tray (683 x 127, UnderFloor Z_cl = -163.5) ---
    ct_segs = [
        ("CT-01", "X", (0.0,              9900.0,          CT_Z_CL), (x_spine - ct_hw,  9900.0,          CT_Z_CL), "UnderFloor-T1"),
        ("CT-02", "Y", (x_spine,          4500.0 - ct_hw,  CT_Z_CL), (x_spine,          15300.0 + ct_hw, CT_Z_CL), "UnderFloor-T1"),
        ("CT-03", "X", (x_spine + ct_hw,  4500.0,          CT_Z_CL), (17450.0,          4500.0,          CT_Z_CL), "UnderFloor-T1"),
        ("CT-04", "X", (x_spine + ct_hw,  9900.0,          CT_Z_CL), (17450.0,          9900.0,          CT_Z_CL), "UnderFloor-T1"),
        ("CT-05", "X", (x_spine + ct_hw,  15300.0,         CT_Z_CL), (17800.0,          15300.0,         CT_Z_CL), "UnderFloor-T1"),
    ]
    ct_links = [
        ("CT-01", "CT-02"),
        ("CT-02", "CT-03"),
        ("CT-02", "CT-04"),
        ("CT-02", "CT-05"),
    ]

    # --- CHW-1: Chilled Water Pipe DN100 (165.1 mm insulated OD, UnderFloor Z_cl = -500.0) ---
    chw_y_ab = 4200.0    # dy = 1200 to Row A CL, 1800 to Row B CL (<= 2400 far edge!)
    chw_y_crah = 2200.0  # dy = 1750 to CRAH CL (450); 117.45 mm South of PDU-01 (Y=2400)
    chw_segs = [
        ("CHW-01", "X", (0.0,              9900.0,           CHW_Z_CL), (x_spine - chw_r,  9900.0,           CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-02", "Y", (x_spine,          chw_y_crah,       CHW_Z_CL), (x_spine,          15300.0 + chw_r,  CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-03", "X", (x_spine + chw_r,  chw_y_ab,         CHW_Z_CL), (17400.0 + chw_r,  chw_y_ab,         CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-04", "Y", (9600.0,           chw_y_crah,       CHW_Z_CL), (9600.0,           chw_y_ab - chw_r, CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-05", "Y", (17400.0,          chw_y_crah - chw_r, CHW_Z_CL), (17400.0,        chw_y_ab - chw_r, CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-06", "X", (17400.0 + chw_r,  chw_y_crah,       CHW_Z_CL), (25200.0,          chw_y_crah,       CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-07", "X", (x_spine + chw_r,  9900.0,           CHW_Z_CL), (17200.0,          9900.0,           CHW_Z_CL), "UnderFloor-T2"),
        ("CHW-08", "X", (x_spine + chw_r,  15300.0,          CHW_Z_CL), (17550.0,          15300.0,          CHW_Z_CL), "UnderFloor-T2"),
    ]
    chw_links = [
        ("CHW-01", "CHW-02"),
        ("CHW-02", "CHW-03"),
        ("CHW-03", "CHW-04"),
        ("CHW-03", "CHW-05"),
        ("CHW-05", "CHW-06"),
        ("CHW-02", "CHW-07"),
        ("CHW-02", "CHW-08"),
    ]

    return (ct_segs, ct_links), (bw_segs, bw_links), (chw_segs, chw_links)


# =============================================================================
# 3. IFC4 GEOMETRY & PLACEMENT HELPERS (STRICTLY 2D PROFILES, METRE MATRICES)
# =============================================================================

def placement_matrix(x_mm, y_mm, z_mm, rot_z_rad=0.0):
    """4x4 homogeneous placement matrix with translations in METRES (ifcopenshell convention)."""
    c = math.cos(rot_z_rad)
    s = math.sin(rot_z_rad)
    M = np.eye(4, dtype=float)
    M[0, 0], M[0, 1] = c, -s
    M[1, 0], M[1, 1] = s, c
    M[0, 3] = x_mm / 1000.0
    M[1, 3] = y_mm / 1000.0
    M[2, 3] = z_mm / 1000.0
    return M


def basis_placement_matrix(x_mm, y_mm, z_mm, x_ax, y_ax, z_ax):
    """4x4 placement matrix with orthonormal basis columns and translations in METRES."""
    M = np.eye(4, dtype=float)
    M[0:3, 0] = x_ax
    M[0:3, 1] = y_ax
    M[0:3, 2] = z_ax
    M[0, 3] = x_mm / 1000.0
    M[1, 3] = y_mm / 1000.0
    M[2, 3] = z_mm / 1000.0
    return M


def make_rect_extrusion(model, body_ctx, x_dim, y_dim, depth):
    """IfcShapeRepresentation with a centred 2D IfcRectangleProfileDef extruded +Z by depth (mm)."""
    pos_2d = model.create_entity(
        "IfcAxis2Placement2D",
        Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0)),
    )
    profile = model.create_entity(
        "IfcRectangleProfileDef",
        ProfileType="AREA",
        Position=pos_2d,
        XDim=float(x_dim),
        YDim=float(y_dim),
    )
    solid_pos = model.create_entity(
        "IfcAxis2Placement3D",
        Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0)),
    )
    direction = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        Position=solid_pos,
        ExtrudedDirection=direction,
        Depth=float(depth),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def make_circle_extrusion(model, body_ctx, radius, depth):
    """IfcShapeRepresentation with a centred 2D IfcCircleProfileDef extruded +Z by depth (mm)."""
    pos_2d = model.create_entity(
        "IfcAxis2Placement2D",
        Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0)),
    )
    profile = model.create_entity(
        "IfcCircleProfileDef",
        ProfileType="AREA",
        Position=pos_2d,
        Radius=float(radius),
    )
    solid_pos = model.create_entity(
        "IfcAxis2Placement3D",
        Location=model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0)),
    )
    direction = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        Position=solid_pos,
        ExtrudedDirection=direction,
        Depth=float(depth),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def add_box_element(model, storey, body_ctx, ifc_class, predefined_type, name,
                    cx, cy, z0, wx, dy, hz, rot_z=0.0, object_type=None, pset_name=None, pset_props=None):
    """Create an IFC element with centred 2D rectangle extrusion placed at (cx, cy, z0)."""
    el = ifcopenshell.api.run(
        "root.create_entity", model,
        ifc_class=ifc_class,
        predefined_type=predefined_type,
        name=name,
    )
    if object_type is not None:
        el.ObjectType = object_type
    ifcopenshell.api.run("spatial.assign_container", model, products=[el], relating_structure=storey)
    ifcopenshell.api.run(
        "geometry.edit_object_placement", model,
        product=el,
        matrix=placement_matrix(cx, cy, z0, rot_z),
    )
    rep = make_rect_extrusion(model, body_ctx, wx, dy, hz)
    ifcopenshell.api.run("geometry.assign_representation", model, product=el, representation=rep)
    if pset_name and pset_props:
        pset = ifcopenshell.api.run("pset.add_pset", model, product=el, name=pset_name)
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=pset_props)
    return el


def add_cylinder_element(model, storey, body_ctx, ifc_class, predefined_type, name,
                         cx, cy, z0, radius, hz, object_type=None, pset_name=None, pset_props=None):
    """Create a vertical cylindrical IFC element placed at (cx, cy, z0)."""
    el = ifcopenshell.api.run(
        "root.create_entity", model,
        ifc_class=ifc_class,
        predefined_type=predefined_type,
        name=name,
    )
    if object_type is not None:
        el.ObjectType = object_type
    ifcopenshell.api.run("spatial.assign_container", model, products=[el], relating_structure=storey)
    ifcopenshell.api.run(
        "geometry.edit_object_placement", model,
        product=el,
        matrix=placement_matrix(cx, cy, z0, 0.0),
    )
    rep = make_circle_extrusion(model, body_ctx, radius, hz)
    ifcopenshell.api.run("geometry.assign_representation", model, product=el, representation=rep)
    if pset_name and pset_props:
        pset = ifcopenshell.api.run("pset.add_pset", model, product=el, name=pset_name)
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=pset_props)
    return el


def add_route_segment(model, storey, body_ctx, ifc_class, predefined_type, object_type,
                      seg_id, axis, p1, p2, shape, dims, pset_props):
    """Create an axis-aligned straight MEP route segment extruded from p1 to p2 (mm)."""
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    if axis == "X":
        if x2 < x1:
            x1, x2 = x2, x1
        length = x2 - x1
        # Local X -> +Y (horizontal width), Local Y -> +Z (vertical height), Local Z -> +X (run)
        M = basis_placement_matrix(x1, y1, z1, (0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0))
    elif axis == "Y":
        if y2 < y1:
            y1, y2 = y2, y1
        length = y2 - y1
        # Local X -> -X (horizontal width), Local Y -> +Z (vertical height), Local Z -> +Y (run)
        M = basis_placement_matrix(x1, y1, z1, (-1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 0.0))
    elif axis == "Z":
        if z2 < z1:
            z1, z2 = z2, z1
        length = z2 - z1
        M = basis_placement_matrix(x1, y1, z1, (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    else:
        raise ValueError(f"Unsupported axis: {axis}")

    assert length > 0.0, f"Zero/negative segment length for {seg_id}"

    el = ifcopenshell.api.run(
        "root.create_entity", model,
        ifc_class=ifc_class,
        predefined_type=predefined_type,
        name=seg_id,
    )
    el.ObjectType = object_type
    ifcopenshell.api.run("spatial.assign_container", model, products=[el], relating_structure=storey)
    ifcopenshell.api.run("geometry.edit_object_placement", model, product=el, matrix=M)

    if shape == "RECT":
        w, h = dims
        rep = make_rect_extrusion(model, body_ctx, w, h, length)
    elif shape == "CIRCLE":
        (radius,) = dims
        rep = make_circle_extrusion(model, body_ctx, radius, length)
    else:
        raise ValueError(f"Unsupported shape: {shape}")

    ifcopenshell.api.run("geometry.assign_representation", model, product=el, representation=rep)

    props = dict(pset_props)
    props["SegmentLength_mm"] = round(float(length), 3)
    props["Axis"] = axis
    pset = ifcopenshell.api.run("pset.add_pset", model, product=el, name="Pset_DCM_Service")
    ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=props)
    return el


def connect_segments(model, seg_map, links):
    """Create IfcRelConnectsElements links between connected route segments."""
    for a_id, b_id in links:
        model.create_entity(
            "IfcRelConnectsElements",
            GlobalId=ifcopenshell.guid.new(),
            Name=f"Conn_{a_id}_{b_id}",
            RelatingElement=seg_map[a_id],
            RelatedElement=seg_map[b_id],
        )


# =============================================================================
# 4. MAIN MODEL BUILDER
# =============================================================================

def build_model(output_path):
    model = ifcopenshell.api.run("project.create_file", version="IFC4")

    # Project, units (MILLIMETRE), and geometry contexts
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="DC_Hall_seed000_d000")
    ifcopenshell.api.run("unit.assign_unit", model, length={"is_metric": True, "raw": "MILLIMETRE"})

    model_ctx = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body_ctx = ifcopenshell.api.run(
        "context.add_context", model,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=model_ctx,
    )

    # Spatial structure: IfcProject -> IfcSite -> IfcBuilding -> IfcBuildingStorey
    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="DataCenterSite")
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="DataHallBuilding")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Data Hall")
    storey.Elevation = 0.0

    ifcopenshell.api.run("aggregate.assign_object", model, products=[site], relating_object=project)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[building], relating_object=site)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[storey], relating_object=building)

    # Hall-level metadata
    hall_pset = ifcopenshell.api.run("pset.add_pset", model, product=storey, name="Pset_DCM_Hall")
    ifcopenshell.api.run("pset.edit_pset", model, pset=hall_pset, properties={
        "HallLength_mm": HALL_X,
        "HallWidth_mm": HALL_Y,
        "ClearHeight_mm": CEILING_SOFFIT_Z,
        "MinHeadroom_mm": MIN_HEADROOM_Z,
        "PlenumDepth_mm": abs(PLENUM_FLOOR_Z),
        "AccessFloorThickness_mm": ACCESS_FLOOR_THK,
        "TilePitch_mm": TILE_PITCH,
        "ServiceEntryX_mm": SERVICE_ENTRY_X,
        "ServiceEntryY_mm": SERVICE_ENTRY_Y,
    })

    # -------------------------------------------------------------------------
    # A. Architectural / Structural Shell (Slabs & Columns)
    # -------------------------------------------------------------------------
    add_box_element(
        model, storey, body_ctx,
        ifc_class="IfcSlab", predefined_type="FLOOR", name="AccessFloor",
        cx=HALL_X / 2.0, cy=HALL_Y / 2.0, z0=-ACCESS_FLOOR_THK,
        wx=HALL_X, dy=HALL_Y, hz=ACCESS_FLOOR_THK,
        object_type="AccessFloor",
        pset_name="Pset_DCM_Construction",
        pset_props={"Component": "AccessFloor", "Thickness_mm": ACCESS_FLOOR_THK, "TilePitch_mm": TILE_PITCH},
    )
    add_box_element(
        model, storey, body_ctx,
        ifc_class="IfcSlab", predefined_type="BASESLAB", name="SubFloorSlab",
        cx=HALL_X / 2.0, cy=HALL_Y / 2.0, z0=PLENUM_FLOOR_Z - SUBSLAB_THK,
        wx=HALL_X, dy=HALL_Y, hz=SUBSLAB_THK,
        object_type="StructuralSlab",
        pset_name="Pset_DCM_Construction",
        pset_props={"Component": "StructuralSubFloor", "TopElevation_mm": PLENUM_FLOOR_Z},
    )
    add_box_element(
        model, storey, body_ctx,
        ifc_class="IfcSlab", predefined_type="ROOF", name="CeilingSlab",
        cx=HALL_X / 2.0, cy=HALL_Y / 2.0, z0=CEILING_SOFFIT_Z,
        wx=HALL_X, dy=HALL_Y, hz=CEILING_SLAB_THK,
        object_type="CeilingSlab",
        pset_name="Pset_DCM_Construction",
        pset_props={"Component": "CeilingSlab", "SoffitElevation_mm": CEILING_SOFFIT_Z},
    )

    for col_name, cx, cy in COLUMNS:
        add_box_element(
            model, storey, body_ctx,
            ifc_class="IfcColumn", predefined_type="COLUMN", name=col_name,
            cx=cx, cy=cy, z0=0.0,
            wx=COLUMN_SIZE, dy=COLUMN_SIZE, hz=CEILING_SOFFIT_Z,
            object_type="StructuralColumn",
            pset_name="Pset_DCM_Structure",
            pset_props={"Width_mm": COLUMN_SIZE, "Depth_mm": COLUMN_SIZE, "Height_mm": CEILING_SOFFIT_Z},
        )

    # -------------------------------------------------------------------------
    # B. IT Racks (128: 119 C1 + 9 N1) & In-Row Cooling Units (18 CU)
    # -------------------------------------------------------------------------
    for rdef in ROW_DEFS:
        row_id = rdef["row"]
        y0 = rdef["y0"]
        facing = rdef["facing"]
        rot_z = 0.0 if facing == "N" else math.pi
        rack_idx = 0
        cu_idx = 0

        for half_name, x_start, tokens in [
            ("West", ROW_WEST_X0, rdef["west"]),
            ("East", ROW_EAST_X0, rdef["east"]),
        ]:
            x_cur = x_start
            for kind, count_or_w in tokens:
                if kind == "GAP":
                    x_cur += float(count_or_w)
                    continue
                wx, dy, hz, rated_kw, design_kw = RACK_SPECS[kind]
                for _ in range(int(count_or_w)):
                    cx = x_cur + wx / 2.0
                    cy = y0 + dy / 2.0
                    if kind in ("C1", "N1"):
                        rack_idx += 1
                        name = f"RACK-{row_id}{rack_idx:02d}"
                        add_box_element(
                            model, storey, body_ctx,
                            ifc_class="IfcFurniture", predefined_type="USERDEFINED", name=name,
                            cx=cx, cy=cy, z0=0.0, wx=wx, dy=dy, hz=hz, rot_z=rot_z,
                            object_type="Rack",
                            pset_name="Pset_DCM_Rack",
                            pset_props={
                                "Row": row_id,
                                "Half": half_name,
                                "PositionInRow": rack_idx,
                                "RackType": kind,
                                "Facing": facing,
                                "Width_mm": wx,
                                "Depth_mm": dy,
                                "Height_mm": hz,
                                "RatedPower_kW": rated_kw,
                                "DesignLoad_kW": design_kw,
                                "UHeight": 42,
                            },
                        )
                    elif kind == "CU":
                        cu_idx += 1
                        name = f"CU-{row_id}{cu_idx:02d}"
                        add_box_element(
                            model, storey, body_ctx,
                            ifc_class="IfcUnitaryEquipment", predefined_type="AIRCONDITIONINGUNIT", name=name,
                            cx=cx, cy=cy, z0=0.0, wx=wx, dy=dy, hz=hz, rot_z=rot_z,
                            object_type="InRowCooler",
                            pset_name="Pset_DCM_Cooling",
                            pset_props={
                                "EquipmentType": "InRowCU",
                                "Row": row_id,
                                "Half": half_name,
                                "Facing": facing,
                                "Width_mm": wx,
                                "Depth_mm": dy,
                                "Height_mm": hz,
                                "PipeSize": "DN50",
                            },
                        )
                    x_cur += wx

    # -------------------------------------------------------------------------
    # C. Perimeter CRAHs (4) & PDUs (6)
    # -------------------------------------------------------------------------
    for crah_name, x0, y0, facing in CRAHS:
        rot_z = 0.0 if facing == "N" else math.pi
        add_box_element(
            model, storey, body_ctx,
            ifc_class="IfcUnitaryEquipment", predefined_type="AIRCONDITIONINGUNIT", name=crah_name,
            cx=x0 + CRAH_W / 2.0, cy=y0 + CRAH_D / 2.0, z0=0.0,
            wx=CRAH_W, dy=CRAH_D, hz=CRAH_H, rot_z=rot_z,
            object_type="CRAH",
            pset_name="Pset_DCM_Cooling",
            pset_props={
                "EquipmentType": "CRAH",
                "Location": "SouthPerimeter",
                "Facing": facing,
                "Width_mm": CRAH_W,
                "Depth_mm": CRAH_D,
                "Height_mm": CRAH_H,
                "PipeSize": "DN100",
            },
        )

    for pdu_name, row_id, x0, y0, facing in PDUS:
        rot_z = 0.0 if facing == "N" else math.pi
        add_box_element(
            model, storey, body_ctx,
            ifc_class="IfcElectricDistributionBoard", predefined_type="USERDEFINED", name=pdu_name,
            cx=x0 + PDU_W / 2.0, cy=y0 + PDU_D / 2.0, z0=0.0,
            wx=PDU_W, dy=PDU_D, hz=PDU_H, rot_z=rot_z,
            object_type="PDU",
            pset_name="Pset_DCM_PDU",
            pset_props={
                "Row": row_id,
                "Facing": facing,
                "RatedCapacity_kVA": 225.0,
                "Width_mm": PDU_W,
                "Depth_mm": PDU_D,
                "Height_mm": PDU_H,
                "DedicatedSpaceHeight_mm": 1800.0,
                "WorkingClearance_mm": 900.0,
            },
        )

    # -------------------------------------------------------------------------
    # D. Cold-Aisle Containment (4 Roof Panels + 8 Closed End Doors)
    # -------------------------------------------------------------------------
    for cac_id, y0, y1 in CAC_AISLES:
        aisle_w = y1 - y0
        cy = (y0 + y1) / 2.0
        for half_name, x0, x1 in CAC_HALVES:
            panel_l = x1 - x0
            cx = (x0 + x1) / 2.0
            add_box_element(
                model, storey, body_ctx,
                ifc_class="IfcCovering", predefined_type="CEILING",
                name=f"{cac_id}-Roof-{half_name}",
                cx=cx, cy=cy, z0=CAC_ROOF_Z0,
                wx=panel_l, dy=aisle_w, hz=CAC_ROOF_THK,
                object_type="ContainmentRoof",
                pset_name="Pset_DCM_Containment",
                pset_props={
                    "ContainmentID": cac_id,
                    "HalfAisle": half_name,
                    "ComponentType": "RoofPanel",
                    "SoffitElevation_mm": CAC_ROOF_Z0,
                    "PanelThickness_mm": CAC_ROOF_THK,
                },
            )
            # Closed doors flush outside West and East ends of each roof panel (0.0 mm overlap)
            for end_label, dx_center in [
                ("W", x0 - CAC_DOOR_THK / 2.0),
                ("E", x1 + CAC_DOOR_THK / 2.0),
            ]:
                add_box_element(
                    model, storey, body_ctx,
                    ifc_class="IfcDoor", predefined_type="DOOR",
                    name=f"{cac_id}-Door-{half_name}-{end_label}",
                    cx=dx_center, cy=cy, z0=0.0,
                    wx=CAC_DOOR_THK, dy=aisle_w, hz=CAC_DOOR_H,
                    object_type="ContainmentDoor",
                    pset_name="Pset_DCM_Containment",
                    pset_props={
                        "ContainmentID": cac_id,
                        "HalfAisle": half_name,
                        "ComponentType": "Door",
                        "DoorState": "Closed",
                        "DoorThickness_mm": CAC_DOOR_THK,
                    },
                )

    # -------------------------------------------------------------------------
    # E. Sprinkler Grid (63 Ceiling Heads + 16 In-Aisle Heads = 79 Heads)
    # -------------------------------------------------------------------------
    spr_idx = 0
    for iy, gy in enumerate(CEIL_SPRINKLER_YS, start=1):
        for ix, gx in enumerate(CEIL_SPRINKLER_XS, start=1):
            spr_idx += 1
            nudged = (gx, gy) in CEIL_SPRINKLER_NUDGES
            sx, sy = CEIL_SPRINKLER_NUDGES.get((gx, gy), (gx, gy))
            add_cylinder_element(
                model, storey, body_ctx,
                ifc_class="IfcFireSuppressionTerminal", predefined_type="SPRINKLER",
                name=f"SPR-C{spr_idx:02d}",
                cx=sx, cy=sy, z0=CEIL_SPRINKLER_DEFLECTOR_Z,
                radius=SPRINKLER_RADIUS,
                hz=CEILING_SOFFIT_Z - CEIL_SPRINKLER_DEFLECTOR_Z,
                object_type="SprinklerHead",
                pset_name="Pset_DCM_Sprinkler",
                pset_props={
                    "Zone": "Ceiling",
                    "DeflectorElevation_mm": CEIL_SPRINKLER_DEFLECTOR_Z,
                    "StandOffClearance_mm": 460.0,
                    "MaxProtectedArea_m2": 9.0,
                    "MaxSpacing_mm": 4600.0,
                    "NudgedForColumn": nudged,
                },
            )

    in_idx = 0
    for sy, cac_id in zip(INAISLE_SPRINKLER_YS, ["CAC-BC", "CAC-DE"]):
        for sx in INAISLE_SPRINKLER_XS:
            in_idx += 1
            add_cylinder_element(
                model, storey, body_ctx,
                ifc_class="IfcFireSuppressionTerminal", predefined_type="SPRINKLER",
                name=f"SPR-A{in_idx:02d}",
                cx=sx, cy=sy, z0=INAISLE_SPRINKLER_DEFLECTOR_Z,
                radius=SPRINKLER_RADIUS,
                hz=CAC_ROOF_Z0 - INAISLE_SPRINKLER_DEFLECTOR_Z,
                object_type="SprinklerHead",
                pset_name="Pset_DCM_Sprinkler",
                pset_props={
                    "Zone": "InAisle",
                    "ContainmentID": cac_id,
                    "DeflectorElevation_mm": INAISLE_SPRINKLER_DEFLECTOR_Z,
                    "StandOffClearance_mm": 460.0,
                    "MaxProtectedArea_m2": 9.0,
                    "MaxSpacing_mm": 4600.0,
                    "NudgedForColumn": False,
                },
            )

    # -------------------------------------------------------------------------
    # F. Three Coordinated MEP Services (CT-1, BW-1, CHW-1)
    # -------------------------------------------------------------------------
    (ct_segs, ct_links), (bw_segs, bw_links), (chw_segs, chw_links) = build_route_definitions()

    ct_map = {}
    for seg_id, axis, p1, p2, tier in ct_segs:
        ct_map[seg_id] = add_route_segment(
            model, storey, body_ctx,
            ifc_class="IfcCableCarrierSegment", predefined_type="CABLETRAYSEGMENT",
            object_type="CableTray", seg_id=seg_id, axis=axis, p1=p1, p2=p2,
            shape="RECT", dims=(CT_W, CT_H),
            pset_props={
                "ServiceType": "CableTray",
                "Mark": "CT-1",
                "Zone": "UnderFloor",
                "Tier": tier,
                "CenterlineElevation_mm": CT_Z_CL,
                "BottomElevation_mm": CT_Z_BOT,
                "TopElevation_mm": CT_Z_TOP,
                "Width_mm": CT_W,
                "Height_mm": CT_H,
            },
        )
    connect_segments(model, ct_map, ct_links)
    ct_sys = ifcopenshell.api.run("system.add_system", model, ifc_class="IfcSystem")
    ct_sys.Name = "CT-1"
    ct_sys.ObjectType = "CableTray"
    ifcopenshell.api.run("system.assign_system", model, products=list(ct_map.values()), system=ct_sys)

    bw_map = {}
    for seg_id, axis, p1, p2, tier in bw_segs:
        bw_map[seg_id] = add_route_segment(
            model, storey, body_ctx,
            ifc_class="IfcCableCarrierSegment", predefined_type="USERDEFINED",
            object_type="Busway", seg_id=seg_id, axis=axis, p1=p1, p2=p2,
            shape="RECT", dims=(BW_W, BW_H),
            pset_props={
                "ServiceType": "Busway",
                "Mark": "BW-1",
                "Zone": "Overhead",
                "Tier": tier,
                "CenterlineElevation_mm": BW_Z_CL,
                "BottomElevation_mm": BW_Z_BOT,
                "TopElevation_mm": BW_Z_BOT + BW_H,
                "Width_mm": BW_W,
                "Height_mm": BW_H,
                "MaxSupportSpacing_mm": 1500.0,
            },
        )
    connect_segments(model, bw_map, bw_links)
    bw_sys = ifcopenshell.api.run("system.add_system", model, ifc_class="IfcSystem")
    bw_sys.Name = "BW-1"
    bw_sys.ObjectType = "Busway"
    ifcopenshell.api.run("system.assign_system", model, products=list(bw_map.values()), system=bw_sys)

    chw_map = {}
    for seg_id, axis, p1, p2, tier in chw_segs:
        chw_map[seg_id] = add_route_segment(
            model, storey, body_ctx,
            ifc_class="IfcPipeSegment", predefined_type="RIGIDSEGMENT",
            object_type="ChilledWaterPipe", seg_id=seg_id, axis=axis, p1=p1, p2=p2,
            shape="CIRCLE", dims=(CHW_R,),
            pset_props={
                "ServiceType": "ChilledWater",
                "Mark": "CHW-1",
                "Zone": "UnderFloor",
                "Tier": tier,
                "CenterlineElevation_mm": CHW_Z_CL,
                "BottomElevation_mm": CHW_Z_CL - CHW_R,
                "TopElevation_mm": CHW_Z_CL + CHW_R,
                "NominalDiameter_mm": 100.0,
                "BareOuterDiameter_mm": CHW_BARE_OD,
                "InsulationThickness_mm": CHW_INSUL_THK,
                "InsulatedOuterDiameter_mm": CHW_INSUL_OD,
            },
        )
    connect_segments(model, chw_map, chw_links)
    chw_sys = ifcopenshell.api.run("system.add_system", model, ifc_class="IfcSystem")
    chw_sys.Name = "CHW-1"
    chw_sys.ObjectType = "ChilledWater"
    ifcopenshell.api.run("system.assign_system", model, products=list(chw_map.values()), system=chw_sys)

    # Enforce deterministic GlobalIds, set-attribute ordering, and file header
    ns = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")
    for idx, ent in enumerate(model.by_type("IfcRoot")):
        ent.GlobalId = ifcopenshell.guid.compress(
            uuid.uuid5(ns, f"dc_model.hall_seed000_d000.{idx}.{ent.is_a()}").hex
        )
    for ua in model.by_type("IfcUnitAssignment"):
        ua.Units = tuple(sorted(ua.Units, key=lambda e: e.id()))
    for rel in model.by_type("IfcRelContainedInSpatialStructure"):
        rel.RelatedElements = tuple(sorted(rel.RelatedElements, key=lambda e: e.id()))
    for rel in model.by_type("IfcRelAssignsToGroup"):
        rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))
    model.header.file_name.name = os.path.basename(output_path)
    model.header.file_name.time_stamp = "2026-01-01T00:00:00+00:00"

    # Write output IFC4 file
    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    model.write(output_path)
    return output_path


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")
    build_model(out_path)


if __name__ == "__main__":
    main()
