#!/usr/bin/env python3
"""
Coordinated IFC4 3D BIM model generator for Data Hall hall_seed005_d100.

Rebuilds the architectural/structural/MEP coordination background reconciled
from the seven issued drawing sheets (A-101, A-301, A-601, A-602, M-101,
E-101, F-101) and routes Telecom Cable Tray (CT-1), Power Busway (BW-1),
and Chilled Water Pipe (CHW-1) clash-free and code-compliant inside the
565 mm under-floor pathway plenum (A-301 / A-602: no overhead pathway zone
exists because 3025 - 460 = 2565 mm < 2600 mm minimum clear height).

Usage:
    python3 output/solution.py [output_ifc_path]
    (default output path: output/model.ifc)

Dependencies: ifcopenshell==0.8.4, numpy, standard library only.
Deterministic, headless, no network, no runtime reading of input PNGs.
"""

from __future__ import annotations

import math
import os
import sys
import uuid
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid


# =============================================================================
# DETERMINISTIC IFC GUID GENERATOR
# =============================================================================
_GUID_NAMESPACE = uuid.UUID("5d005d10-0a11-4dc0-9a00-000000005100")


def det_guid(key: str) -> str:
    """Return a deterministic 22-char IFC GlobalId from a unique string key."""
    return ifcopenshell.guid.compress(uuid.uuid5(_GUID_NAMESPACE, key).hex)


# =============================================================================
# VERIFIED DRAWING DATA (ALL DIMENSIONS IN MILLIMETRES)
# =============================================================================

# Room interior boundary polygon (L-shaped, CCW, A-101)
ROOM_POLY = [
    (0.0, 0.0),
    (27000.0, 0.0),
    (27000.0, 15600.0),
    (18600.0, 15600.0),
    (18600.0, 24000.0),
    (0.0, 24000.0),
]

# Vertical datums relative to Finished Floor Level Z = 0.0 (A-301, A-602)
Z_STRUCT_BOT = -800.0
Z_STRUCT_TOP = -600.0       # Structural slab top (600 mm under-floor plenum)
Z_ACCESS_BOT = -35.0        # Raised access-floor panel underside (35 mm panel)
Z_FFL = 0.0                 # Finished Floor Level
Z_CLEAR_MIN = 2600.0        # ANSI/TIA-942-B minimum clear headroom
Z_CEIL_DEFLECTOR = 3025.0   # Ceiling sprinkler deflector (25 mm below soffit)
Z_CEIL_SOFFIT = 3050.0      # Ceiling slab soffit
Z_CEIL_TOP = 3250.0         # Ceiling slab top (200 mm thick)
WALL_THK = 200.0

# Structural columns: 600 x 600 mm full clear height Z = [-600, +3050]
# 7200 x 7200 mm structural grid offset 150 mm from 600 mm access-floor tiles
COL_SIZE = 600.0
COLUMN_CENTRES = [
    (7050.0, 7050.0),
    (14250.0, 7050.0),
    (21450.0, 7050.0),
    (7050.0, 14250.0),
    (14250.0, 14250.0),
    (21450.0, 14250.0),
    (7050.0, 21450.0),
    (14250.0, 21450.0),
]

# Exterior perimeter walls (200 mm thick, strictly outside room polygon, 0 mm corner overlap)
EXTERIOR_WALLS = [
    ("Wall-South",      -200.0,   -200.0, 27400.0,   200.0),
    ("Wall-West",       -200.0,      0.0,   200.0, 24200.0),
    ("Wall-North",         0.0,  24000.0, 18800.0,   200.0),
    ("Wall-East-Upper", 18600.0, 15800.0,   200.0,  8200.0),
    ("Wall-Step-North", 18600.0, 15600.0,  8600.0,   200.0),
    ("Wall-East-Lower", 27000.0,     0.0,   200.0, 15600.0),
]

# Cabinet & In-Row Cooling Unit dimensions (Width_X, Depth_Y, Height_Z) from A-601
CAB_TYPES = {
    "C1":  (600.0, 1200.0, 2000.0),
    "N1":  (800.0, 1200.0, 2000.0),
    "CU1": (600.0, 1200.0, 2000.0),
    "C2":  (600.0, 1070.0, 2000.0),
    "N2":  (800.0, 1070.0, 2000.0),
    "CU2": (600.0, 1070.0, 2000.0),
}

# Exact row layouts reconciled from A-101 & A-601 (94 racks + 12 in-row CRAHs)
# Cross-aisle X = [11400, 12600] re-registers East half at X = 12600.
ROW_SPECS = [
    {
        "row": "A", "y0": 2400.0, "facing": "SOUTH",
        "halves": [
            (1800.0,  [("C1", 4), ("CU1", 1), ("C1", 4), ("N1", 1), ("C1", 4), ("CU1", 1)]),
            (12600.0, [("C1", 7), ("GAP", 600.0), ("CU1", 1), ("C1", 6)]),
        ],
    },
    {
        "row": "B", "y0": 5400.0, "facing": "NORTH",
        "halves": [
            (1800.0,  [("C2", 4), ("CU2", 1), ("C2", 3), ("GAP", 1200.0), ("C2", 2), ("N2", 2), ("CU2", 1)]),
            (12600.0, [("C2", 2), ("GAP", 1200.0), ("C2", 3), ("CU2", 1), ("GAP", 600.0), ("C2", 5)]),
        ],
    },
    {
        "row": "C", "y0": 7800.0, "facing": "SOUTH",
        "halves": [
            (1800.0,  [("C1", 4), ("CU1", 1), ("C1", 3), ("GAP", 1200.0), ("C1", 2), ("CU1", 1), ("C1", 2)]),
            (12600.0, [("N1", 1), ("GAP", 1200.0), ("C1", 4), ("GAP", 600.0), ("CU1", 1), ("C1", 4)]),
        ],
    },
    {
        "row": "D", "y0": 10800.0, "facing": "NORTH",
        "halves": [
            (1800.0,  [("C2", 5), ("CU2", 1), ("C2", 3), ("N2", 2), ("C2", 3), ("CU2", 1)]),
            (12600.0, [("C2", 8), ("GAP", 600.0), ("CU2", 1), ("C2", 6)]),
        ],
    },
]

# 4 Perimeter CRAH units (1200 x 900 x 2000, facing NORTH) from A-101 / M-101
PERIM_CRAHS = [
    ("CRAH-P-01",   600.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH"),
    ("CRAH-P-02",  9000.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH"),
    ("CRAH-P-03", 16800.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH"),
    ("CRAH-P-04", 25200.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH"),
]

# 4 Power Distribution Units (762 x 813 x 1959) from A-101 / E-101
PDUS = [
    ("PDU-01", 23400.0,  2400.0, 762.0, 813.0, 1959.0, "SOUTH"),
    ("PDU-02", 22800.0,  5657.0, 762.0, 813.0, 1959.0, "NORTH"),
    ("PDU-03", 22400.0,  7800.0, 762.0, 813.0, 1959.0, "SOUTH"),
    ("PDU-04", 24000.0, 11057.0, 762.0, 813.0, 1959.0, "NORTH"),
]

# Cold-Aisle Containment CAC-BC (A-101 detail, A-602, F-101)
# Roof panels: 1530 mm wide (Y = [6370, 7900], 100 mm bearing on Row B & C tops),
# 55.5 mm thick (Z = [2000.0, 2055.5]), flush around 600x600 columns at X=7050 & 14250.
CAC_ROOF_PANELS = [
    ("CAC-BC-Roof-W1",  1800.0,  6750.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-Roof-W2",  7350.0, 11400.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-Roof-E1", 12600.0, 13950.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-Roof-E2", 14550.0, 21000.0, 6370.0, 7900.0, 2000.0, 2055.5),
]

# End doors: 60 mm thick x 1330 mm aisle width (Y = [6470, 7800]) x 2055.5 mm high,
# placed flush outside each half-aisle end for 0.0 mm overlap with roof panels and racks.
CAC_END_DOORS = [
    ("CAC-BC-Door-W1",  1740.0,  1800.0, 6470.0, 7800.0, 0.0, 2055.5),
    ("CAC-BC-Door-W2", 11400.0, 11460.0, 6470.0, 7800.0, 0.0, 2055.5),
    ("CAC-BC-Door-E1", 12540.0, 12600.0, 6470.0, 7800.0, 0.0, 2055.5),
    ("CAC-BC-Door-E2", 21000.0, 21060.0, 6470.0, 7800.0, 0.0, 2055.5),
]

# In-aisle sprinkler X positions under CAC-BC roof (Y = 7135, Z_deflector = 1975) from F-101
IN_AISLE_SPRINKLER_XS = [
    2300.0, 4275.0, 6250.0, 7850.0, 10900.0,
    13275.0, 15050.0, 16867.0, 18683.0, 20500.0,
]
IN_AISLE_SPRINKLER_Y = 7135.0
Z_INAISLE_DEFLECTOR = 1975.0

# Pathway section dimensions (A-602, M-101, E-101)
CT_W, CT_H = 603.0, 127.0             # Telecom cable tray
BW_W, BW_H = 120.0, 147.0             # Power busway
CHW_STEEL_OD = 114.3                  # DN100 steel pipe OD
CHW_INSUL = 25.4                      # Minimum pipe insulation
CHW_OD = CHW_STEEL_OD + 2.0 * CHW_INSUL  # 165.1 mm insulated OD
CHW_R = CHW_OD / 2.0                  # 82.55 mm

# Service elevation tiers inside under-floor clear plenum Z in [-600, -35]
# Upper under-floor tier: CT-1 & BW-1 (top at -76.5 mm, 41.5 mm below access floor)
# Lower under-floor tier: CHW-1 (center -480.0, [-562.55, -397.45], >173 mm below BW/CT)
Z_CT = -140.0
Z_BW = -150.0
Z_CHW = -480.0

# Optimized clash-free, face-to-face connected MEP routes (total = 158.44 m)
# Entry point on West wall: (X = 0, Y = 12500)
_ct_hw = CT_W / 2.0   # 301.5 mm
_bw_hw = BW_W / 2.0   # 60.0 mm

# CT-1: West comb entering at (0, 12150), trunk at X=1950, branches at Y=9300 (CD) & Y=4350 (AB)
CT_SEGMENTS = [
    ("CT-1-01", (0.0,           12150.0,          Z_CT), (1950.0 + _ct_hw, 12150.0,          Z_CT)),
    ("CT-1-02", (1950.0,        12150.0 - _ct_hw, Z_CT), (1950.0,           4350.0 - _ct_hw, Z_CT)),
    ("CT-1-03", (1950.0 + _ct_hw, 9300.0,         Z_CT), (19600.0,          9300.0,          Z_CT)),
    ("CT-1-04", (1950.0 + _ct_hw, 4350.0,         Z_CT), (19600.0,          4350.0,          Z_CT)),
]

# BW-1: North-East C-wrap entering at (0, 12850), drop at X=2670, CD at Y=10050,
#       East wrap at X=20010, AB at Y=5100 returning to X=2670.
#       Min clear separation to CT-1 on at least one axis = 338.5 mm (> 300 mm).
BW_SEGMENTS = [
    ("BW-1-01", (0.0,             12850.0,          Z_BW), (2670.0 + _bw_hw,  12850.0,          Z_BW)),
    ("BW-1-02", (2670.0,          12850.0 - _bw_hw, Z_BW), (2670.0,           10050.0 - _bw_hw, Z_BW)),
    ("BW-1-03", (2670.0 + _bw_hw, 10050.0,          Z_BW), (20010.0 + _bw_hw, 10050.0,          Z_BW)),
    ("BW-1-04", (20010.0,         10050.0 - _bw_hw, Z_BW), (20010.0,           5100.0 - _bw_hw, Z_BW)),
    ("BW-1-05", (20010.0 - _bw_hw, 5100.0,          Z_BW), (2670.0,            5100.0,          Z_BW)),
]

# CHW-1: 3-branch comb entering at (0, 12500), trunk at X=2420 (strictly clear of
#        all BW-1 slab-bearing pedestals at X=2670 & X=20010), CD at Y=9800,
#        AB at Y=4850, South perimeter at Y=2100 to X=24200.
#        Completely outside all 4 PDU plan footprints & > 173 mm below CT/BW.
CHW_SEGMENTS = [
    ("CHW-1-01", (0.0,            12500.0,         Z_CHW), (2420.0 + CHW_R, 12500.0,         Z_CHW)),
    ("CHW-1-02", (2420.0,         12500.0 - CHW_R, Z_CHW), (2420.0,          2100.0 - CHW_R, Z_CHW)),
    ("CHW-1-03", (2420.0 + CHW_R,  9800.0,         Z_CHW), (19600.0,         9800.0,         Z_CHW)),
    ("CHW-1-04", (2420.0 + CHW_R,  4850.0,         Z_CHW), (19900.0,         4850.0,         Z_CHW)),
    ("CHW-1-05", (2420.0 + CHW_R,  2100.0,         Z_CHW), (24200.0,         2100.0,         Z_CHW)),
]

BW_MAX_SUPPORT_SPACING = 1500.0  # E-101 callout
BW_DESIGN_SUPPORT_SPACING = 1400.0


# =============================================================================
# GEOMETRY & CLEARANCE HELPERS
# =============================================================================

def generate_sprinklers() -> list[tuple[str, float, float, float, str]]:
    """Return exact 104 sprinklers (94 ceiling + 10 in-aisle) verified from F-101."""
    sprinklers: list[tuple[str, float, float, float, str]] = []
    idx = 1
    for y_raw in range(1250, 24000, 2500):
        for x_raw in range(1250, 27000, 2500):
            if x_raw > 18600 and y_raw > 15600:
                continue
            x = float(x_raw)
            y = float(y_raw)
            # Wall-proximity half-pitch shifts verified pixel-by-pixel against F-101
            if y_raw == 13750 and x_raw in (18750, 23750, 26250):
                y = 14350.0  # 1250 mm from Y=15600 wall (21250 stays at 13750 to clear column)
            if y_raw > 15600 and x_raw == 16250:
                x = 17350.0  # 1250 mm from X=18600 wall
            sprinklers.append((f"SPR-C-{idx:03d}", x, y, Z_CEIL_DEFLECTOR, "Ceiling"))
            idx += 1
    for i, x in enumerate(IN_AISLE_SPRINKLER_XS, start=1):
        sprinklers.append((f"SPR-A-{i:02d}", x, IN_AISLE_SPRINKLER_Y, Z_INAISLE_DEFLECTOR, "InAisle"))
    return sprinklers


def seg_aabb(p0: tuple[float, float, float], p1: tuple[float, float, float], w: float, h: float):
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    if abs(x1 - x0) >= abs(y1 - y0):
        return (min(x0, x1), max(x0, x1), y0 - w / 2.0, y0 + w / 2.0, z0 - h / 2.0, z0 + h / 2.0)
    return (x0 - w / 2.0, x0 + w / 2.0, min(y0, y1), max(y0, y1), z0 - h / 2.0, z0 + h / 2.0)


def aabb_sep_axis(a, b) -> float:
    dx = max(b[0] - a[1], a[0] - b[1])
    dy = max(b[2] - a[3], a[2] - b[3])
    dz = max(b[4] - a[5], a[4] - b[5])
    return max(dx, dy, dz)


def dist_pt_to_seg_2d(px: float, py: float, p0, p1) -> float:
    x0, y0 = p0[0], p0[1]
    x1, y1 = p1[0], p1[1]
    dx, dy = x1 - x0, y1 - y0
    l2 = dx * dx + dy * dy
    if l2 < 1e-9:
        return math.hypot(px - x0, py - y0)
    t = max(0.0, min(1.0, ((px - x0) * dx + (py - y0) * dy) / l2))
    return math.hypot(px - (x0 + t * dx), py - (y0 + t * dy))


def seg_length(p0, p1) -> float:
    return math.sqrt((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2 + (p1[2] - p0[2]) ** 2)


def placement_matrix(x_mm: float, y_mm: float, z_mm: float, yaw_deg: float = 0.0) -> np.ndarray:
    """4x4 placement matrix with translations in METRES as required by ifcopenshell.api."""
    rad = math.radians(yaw_deg)
    c, s = math.cos(rad), math.sin(rad)
    m = np.eye(4, dtype=float)
    m[0, 0] = c
    m[0, 1] = -s
    m[1, 0] = s
    m[1, 1] = c
    m[0, 3] = x_mm / 1000.0
    m[1, 3] = y_mm / 1000.0
    m[2, 3] = z_mm / 1000.0
    return m


def facing_to_yaw(facing: str) -> float:
    """Local +Y aligned with facing direction, rotated about footprint centre."""
    return {"NORTH": 0.0, "SOUTH": 180.0, "WEST": 90.0, "EAST": -90.0}[facing]


# =============================================================================
# IFC4 SHAPE BUILDERS (STRICTLY 2D PROFILE POINTS, MILLIMETRE GEOMETRY)
# =============================================================================

def make_rect_extrusion(model, body_ctx, w_mm: float, d_mm: float, h_mm: float):
    """Centered rectangle in XY extruded along +Z by h_mm (millimetres)."""
    profile = model.create_entity(
        "IfcRectangleProfileDef",
        ProfileType="AREA",
        XDim=float(w_mm),
        YDim=float(d_mm),
    )
    z_dir = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        ExtrudedDirection=z_dir,
        Depth=float(h_mm),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def make_circle_extrusion(model, body_ctx, radius_mm: float, h_mm: float):
    """Centered circle in XY extruded along +Z by h_mm (millimetres)."""
    profile = model.create_entity(
        "IfcCircleProfileDef",
        ProfileType="AREA",
        Radius=float(radius_mm),
    )
    z_dir = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        ExtrudedDirection=z_dir,
        Depth=float(h_mm),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def make_poly_extrusion(model, body_ctx, outer_pts, h_mm: float, inner_loops=None):
    """2D polygon extrusion along +Z with optional 2D inner void loops."""
    outer_curve = model.create_entity(
        "IfcPolyline",
        Points=[
            model.create_entity("IfcCartesianPoint", Coordinates=(float(x), float(y)))
            for x, y in (list(outer_pts) + [outer_pts[0]])
        ],
    )
    if inner_loops:
        voids = []
        for loop in inner_loops:
            voids.append(
                model.create_entity(
                    "IfcPolyline",
                    Points=[
                        model.create_entity("IfcCartesianPoint", Coordinates=(float(x), float(y)))
                        for x, y in (list(loop) + [loop[0]])
                    ],
                )
            )
        profile = model.create_entity(
            "IfcArbitraryProfileDefWithVoids",
            ProfileType="AREA",
            OuterCurve=outer_curve,
            InnerCurves=voids,
        )
    else:
        profile = model.create_entity(
            "IfcArbitraryClosedProfileDef",
            ProfileType="AREA",
            OuterCurve=outer_curve,
        )
    z_dir = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        ExtrudedDirection=z_dir,
        Depth=float(h_mm),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def make_horiz_segment_rep(model, body_ctx, shape_kind: str, w_mm: float, h_mm: float, length_mm: float):
    """
    Create a straight segment extruded along local +Z of length_mm so that
    a 4x4 placement matrix can align local +Z with any world axis (+X, -X, +Y, -Y, +Z).
    For horizontal segments, local X is horizontal transverse width, local Y is world +Z height.
    """
    if shape_kind == "rect":
        profile = model.create_entity(
            "IfcRectangleProfileDef",
            ProfileType="AREA",
            XDim=float(w_mm),
            YDim=float(h_mm),
        )
    else:
        profile = model.create_entity(
            "IfcCircleProfileDef",
            ProfileType="AREA",
            Radius=float(w_mm / 2.0),
        )
    z_dir = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        SweptArea=profile,
        ExtrudedDirection=z_dir,
        Depth=float(length_mm),
    )
    return model.create_entity(
        "IfcShapeRepresentation",
        ContextOfItems=body_ctx,
        RepresentationIdentifier="Body",
        RepresentationType="SweptSolid",
        Items=[solid],
    )


def segment_matrix(p0, p1) -> np.ndarray:
    """
    Return 4x4 placement matrix (translations in METRES) placing local origin at p0
    and aligning local +Z along (p1 - p0), local +Y along world +Z (for horizontal runs).
    """
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    ez = np.array([dx / L, dy / L, dz / L], dtype=float)
    if abs(ez[2]) < 0.9:
        ey = np.array([0.0, 0.0, 1.0], dtype=float)
        ex = np.cross(ey, ez)
        ex /= np.linalg.norm(ex)
    else:
        ex = np.array([1.0, 0.0, 0.0], dtype=float)
        ey = np.cross(ez, ex)
        ey /= np.linalg.norm(ey)
    m = np.eye(4, dtype=float)
    m[0:3, 0] = ex
    m[0:3, 1] = ey
    m[0:3, 2] = ez
    m[0, 3] = p0[0] / 1000.0
    m[1, 3] = p0[1] / 1000.0
    m[2, 3] = p0[2] / 1000.0
    return m


def add_pset(model, element, pset_name: str, props: dict):
    pset = ifcopenshell.api.run("pset.add_pset", model, product=element, name=pset_name)
    pset.GlobalId = det_guid(f"pset:{element.GlobalId}:{pset_name}")
    ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=props)
    return pset


def assign_element(model, storey, ifc_class: str, name: str, predefined: str | None,
                   obj_type: str, rep, matrix: np.ndarray, key: str):
    kwargs = {"ifc_class": ifc_class, "name": name}
    if predefined is not None:
        kwargs["predefined_type"] = predefined
    elem = ifcopenshell.api.run("root.create_entity", model, **kwargs)
    elem.GlobalId = det_guid(key)
    elem.ObjectType = obj_type
    ifcopenshell.api.run("spatial.assign_container", model, products=[elem], relating_structure=storey)
    ifcopenshell.api.run("geometry.assign_representation", model, product=elem, representation=rep)
    ifcopenshell.api.run("geometry.edit_object_placement", model, product=elem, matrix=matrix)
    return elem


# =============================================================================
# MAIN MODEL BUILDER
# =============================================================================

def build_model(output_path: str) -> None:
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    # Deterministic header metadata
    model.header.file_name.name = "model.ifc"
    model.header.file_name.time_stamp = "2025-01-01T00:00:00"
    model.header.file_name.author = ("MEP Coordinator",)
    model.header.file_name.organization = ("Data Center Coordination",)

    # Project units: MILLIMETRES
    project = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcProject", name="hall_seed005_d100")
    project.GlobalId = det_guid("project:hall_seed005_d100")
    length_unit = ifcopenshell.api.run("unit.add_si_unit", model, unit_type="LENGTHUNIT", prefix="MILLI")
    area_unit = ifcopenshell.api.run("unit.add_si_unit", model, unit_type="AREAUNIT")
    vol_unit = ifcopenshell.api.run("unit.add_si_unit", model, unit_type="VOLUMEUNIT")
    ifcopenshell.api.run("unit.assign_unit", model, units=[length_unit, area_unit, vol_unit])

    # Geometric representation contexts (3D Body + 2D Plan/FootPrint)
    ctx = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body_ctx = ifcopenshell.api.run(
        "context.add_context",
        model,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=ctx,
    )
    plan_ctx = ifcopenshell.api.run(
        "context.add_context",
        model,
        context_type="Plan",
        context_identifier="FootPrint",
        target_view="PLAN_VIEW",
        parent=ctx,
    )

    # Spatial hierarchy: Project -> Site -> Building -> BuildingStorey (Z = 0.0) -> Space (Data Hall)
    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="DataCenterSite")
    site.GlobalId = det_guid("site:DataCenterSite")
    building = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="DataHallBuilding")
    building.GlobalId = det_guid("building:DataHallBuilding")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Level 01 - Data Hall")
    storey.GlobalId = det_guid("storey:Level01")
    storey.Elevation = 0.0

    space = ifcopenshell.api.run(
        "root.create_entity", model, ifc_class="IfcSpace", name="Data Hall", predefined_type="INTERNAL"
    )
    space.GlobalId = det_guid("space:DataHall")
    space.LongName = "Data Hall - hall_seed005_d100"
    space.CompositionType = "ELEMENT"

    ifcopenshell.api.run("aggregate.assign_object", model, products=[site], relating_object=project)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[building], relating_object=site)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[storey], relating_object=building)
    ifcopenshell.api.run("aggregate.assign_object", model, products=[space], relating_object=storey)

    rep_space_fp = make_footprint_rep(model, plan_ctx, ROOM_POLY)
    ifcopenshell.api.run("geometry.assign_representation", model, product=space, representation=rep_space_fp)
    ifcopenshell.api.run("geometry.edit_object_placement", model, product=space, matrix=placement_matrix(0.0, 0.0, 0.0))
    add_pset(model, space, "Pset_SpaceCommon", {
        "IsExternal": False,
        "NetPlannedArea": 577.44,
    })
    add_pset(model, space, "Pset_DCM_Space", {
        "HallID": "hall_seed005_d100",
        "NetFloorArea_m2": 577.44,
        "Perimeter_mm": 102000.0,
        "ClearCeilingHeight_mm": 3050.0,
        "MinHeadroom_mm": 2600.0,
        "UnderFloorPlenumDepth_mm": 600.0,
    })

    # -------------------------------------------------------------------------
    # 1. STRUCTURAL ENVELOPE: SLABS, ACCESS FLOOR, WALLS, COLUMNS
    # -------------------------------------------------------------------------
    # Structural slab Z = [-800, -600] (200 mm thick, includes outer wall perimeter)
    outer_env = [
        (-200.0, -200.0), (27200.0, -200.0), (27200.0, 15800.0),
        (18800.0, 15800.0), (18800.0, 24200.0), (-200.0, 24200.0),
    ]
    rep_struct_slab = make_poly_extrusion(model, body_ctx, outer_env, Z_STRUCT_TOP - Z_STRUCT_BOT)
    elem_struct = assign_element(
        model, storey, "IfcSlab", "StructuralSlab", "BASESLAB", "StructuralSlab",
        rep_struct_slab, placement_matrix(0.0, 0.0, Z_STRUCT_BOT), "slab:StructuralSlab",
    )
    add_pset(model, elem_struct, "Pset_DCM_Structure", {
        "BottomElevation_mm": Z_STRUCT_BOT, "TopElevation_mm": Z_STRUCT_TOP, "Thickness_mm": 200.0,
    })

    # Ceiling slab Z = [3050, 3250] (200 mm thick)
    rep_ceil_slab = make_poly_extrusion(model, body_ctx, outer_env, Z_CEIL_TOP - Z_CEIL_SOFFIT)
    elem_ceil = assign_element(
        model, storey, "IfcSlab", "CeilingSlab", "ROOF", "CeilingSlab",
        rep_ceil_slab, placement_matrix(0.0, 0.0, Z_CEIL_SOFFIT), "slab:CeilingSlab",
    )
    add_pset(model, elem_ceil, "Pset_DCM_Structure", {
        "BottomElevation_mm": Z_CEIL_SOFFIT, "TopElevation_mm": Z_CEIL_TOP, "Thickness_mm": 200.0,
    })

    # Raised access floor Z = [-35, 0] with 602 x 602 mm column cutouts (0 mm clash)
    col_voids = []
    vh = (COL_SIZE + 2.0) / 2.0  # 301.0 mm
    for cx, cy in COLUMN_CENTRES:
        col_voids.append([
            (cx - vh, cy - vh), (cx + vh, cy - vh),
            (cx + vh, cy + vh), (cx - vh, cy + vh),
        ])
    rep_access = make_poly_extrusion(model, body_ctx, ROOM_POLY, Z_FFL - Z_ACCESS_BOT, inner_loops=col_voids)
    elem_access = assign_element(
        model, storey, "IfcSlab", "AccessFloor", "FLOOR", "AccessFloor",
        rep_access, placement_matrix(0.0, 0.0, Z_ACCESS_BOT), "slab:AccessFloor",
    )
    add_pset(model, elem_access, "Pset_DCM_AccessFloor", {
        "TilePitch_mm": 600.0, "PanelThickness_mm": 35.0,
        "PlenumDepth_mm": 600.0, "ClearPlenumHeight_mm": 565.0,
        "FinishedFloorElevation_mm": 0.0,
    })

    # 6 Perimeter walls Z = [-600, 3050]
    wall_h = Z_CEIL_SOFFIT - Z_STRUCT_TOP
    for wname, x0, y0, wx, wy in EXTERIOR_WALLS:
        rep_w = make_rect_extrusion(model, body_ctx, wx, wy, wall_h)
        assign_element(
            model, storey, "IfcWall", wname, "SOLIDWALL", "Wall",
            rep_w, placement_matrix(x0 + wx / 2.0, y0 + wy / 2.0, Z_STRUCT_TOP), f"wall:{wname}",
        )

    # 8 Structural columns 600 x 600 mm, Z = [-600, 3050]
    for i, (cx, cy) in enumerate(COLUMN_CENTRES, start=1):
        cname = f"COL-{i:02d}"
        el_c = assign_element(
            model, storey, "IfcColumn", cname, "COLUMN", "Column",
            make_rect_extrusion(model, body_ctx, COL_SIZE, COL_SIZE, wall_h),
            placement_matrix(cx, cy, Z_STRUCT_TOP), f"col:{cname}",
        )
        add_pset(model, el_c, "Pset_DCM_Structure", {
            "Width_mm": COL_SIZE, "Depth_mm": COL_SIZE,
            "CenterX_mm": cx, "CenterY_mm": cy,
            "BottomElevation_mm": Z_STRUCT_TOP, "TopElevation_mm": Z_CEIL_SOFFIT,
            "GridPitch_mm": 7200.0, "TileGridOffset_mm": 150.0,
        })

    # -------------------------------------------------------------------------
    # 2. CABINETS (94 RACKS) & IN-ROW CRAHs (12) + PERIMETER CRAHs (4)
    # -------------------------------------------------------------------------
    inrow_crahs_meta = []
    for rs in ROW_SPECS:
        row_id = rs["row"]
        y0 = rs["y0"]
        facing = rs["facing"]
        yaw = facing_to_yaw(facing)
        rack_idx = 1
        cu_idx = 1
        for x_start, items in rs["halves"]:
            xc = x_start
            for kind, val in items:
                if kind == "GAP":
                    xc += float(val)
                    continue
                w, d, h = CAB_TYPES[kind]
                for _ in range(int(val)):
                    cx = xc + w / 2.0
                    cy = y0 + d / 2.0
                    rep_cab = make_rect_extrusion(model, body_ctx, w, d, h)
                    if kind.startswith("CU"):
                        uname = f"CRAH-{row_id}-{cu_idx:02d}"
                        el_cu = assign_element(
                            model, space, "IfcUnitaryEquipment", uname,
                            "AIRCONDITIONINGUNIT", "CRAH",
                            rep_cab, placement_matrix(cx, cy, 0.0, yaw),
                            f"crah:{uname}",
                        )
                        d_chw = min(dist_pt_to_seg_2d(cx, cy, p0, p1) for _, p0, p1 in CHW_SEGMENTS)
                        add_pset(model, el_cu, "Pset_DCM_CRAH", {
                            "CRAHType": "InRow", "CabinetType": kind, "Row": row_id,
                            "Facing": facing, "Width_mm": w, "Depth_mm": d, "Height_mm": h,
                            "CenterX_mm": cx, "CenterY_mm": cy,
                            "NearestCHWDistance2D_mm": round(d_chw, 2),
                            "NearestCHWDistance3D_mm": round(math.hypot(d_chw, abs(Z_CHW)), 2),
                        })
                        inrow_crahs_meta.append((uname, row_id, cx, cy))
                        cu_idx += 1
                    else:
                        rname = f"RACK-{row_id}-{rack_idx:02d}"
                        el_r = assign_element(
                            model, space, "IfcFurniture", rname,
                            "USERDEFINED", "Rack",
                            rep_cab, placement_matrix(cx, cy, 0.0, yaw),
                            f"rack:{rname}",
                        )
                        add_pset(model, el_r, "Pset_DCM_Rack", {
                            "Row": row_id, "CabinetType": kind, "Facing": facing,
                            "Width_mm": w, "Depth_mm": d, "Height_mm": h,
                            "CenterX_mm": cx, "CenterY_mm": cy, "BaseElevation_mm": 0.0,
                        })
                        rack_idx += 1
                    xc += w

    # 4 Perimeter CRAHs
    perim_crahs_meta = []
    for pname, x0, y0, w, d, h, facing in PERIM_CRAHS:
        cx, cy = x0 + w / 2.0, y0 + d / 2.0
        el_p = assign_element(
            model, space, "IfcUnitaryEquipment", pname,
            "AIRCONDITIONINGUNIT", "CRAH",
            make_rect_extrusion(model, body_ctx, w, d, h),
            placement_matrix(cx, cy, 0.0, facing_to_yaw(facing)),
            f"crah:{pname}",
        )
        d_chw = min(dist_pt_to_seg_2d(cx, cy, p0, p1) for _, p0, p1 in CHW_SEGMENTS)
        add_pset(model, el_p, "Pset_DCM_CRAH", {
            "CRAHType": "Perimeter", "Row": "PERIMETER", "Facing": facing,
            "Width_mm": w, "Depth_mm": d, "Height_mm": h,
            "CenterX_mm": cx, "CenterY_mm": cy,
            "NearestCHWDistance2D_mm": round(d_chw, 2),
            "NearestCHWDistance3D_mm": round(math.hypot(d_chw, abs(Z_CHW)), 2),
        })
        perim_crahs_meta.append((pname, "PERIMETER", cx, cy))

    # -------------------------------------------------------------------------
    # 3. POWER DISTRIBUTION UNITS (4 PDUs) + DIAGNOSTIC CLEARANCES
    # -------------------------------------------------------------------------
    chw_top_z = Z_CHW + CHW_R
    for pname, x0, y0, w, d, h, facing in PDUS:
        cx, cy = x0 + w / 2.0, y0 + d / 2.0
        el_pdu = assign_element(
            model, space, "IfcElectricDistributionBoard", pname,
            "DISTRIBUTIONBOARD", "PDU",
            make_rect_extrusion(model, body_ctx, w, d, h),
            placement_matrix(cx, cy, 0.0, facing_to_yaw(facing)),
            f"pdu:{pname}",
        )
        d2_chw = min(dist_pt_to_seg_2d(cx, cy, p0, p1) for _, p0, p1 in CHW_SEGMENTS)
        v_clr = h - chw_top_z  # Vertical distance from PDU top (+1959) to CHW pipe top (-397.45)
        add_pset(model, el_pdu, "Pset_DCM_PDU", {
            "Facing": facing, "Width_mm": w, "Depth_mm": d, "Height_mm": h,
            "CenterX_mm": cx, "CenterY_mm": cy,
            "DedicatedSpaceHeight_mm": 1800.0,
            "CHWInDedicatedSpace": False,
            "VerticalClearanceTopToCHW_mm": round(v_clr, 2),
            "MinHorizontalDistanceToCHW_mm": round(d2_chw, 2),
            "Min3DDistanceToCHW_mm": round(math.hypot(d2_chw, abs(Z_CHW)), 2),
        })

    # -------------------------------------------------------------------------
    # 4. COLD-AISLE CONTAINMENT CAC-BC (4 ROOF PANELS + 4 END DOORS)
    # -------------------------------------------------------------------------
    for rname, x0, x1, y0, y1, z0, z1 in CAC_ROOF_PANELS:
        rep_r = make_rect_extrusion(model, body_ctx, x1 - x0, y1 - y0, z1 - z0)
        el_r = assign_element(
            model, storey, "IfcCovering", rname, "CEILING", "ContainmentRoof",
            rep_r, placement_matrix((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0),
            f"cac:{rname}",
        )
        add_pset(model, el_r, "Pset_DCM_Containment", {
            "ContainmentID": "CAC-BC", "Component": "RoofPanel",
            "Width_mm": y1 - y0, "Thickness_mm": z1 - z0,
            "BottomElevation_mm": z0, "TopElevation_mm": z1,
        })

    for dname, x0, x1, y0, y1, z0, z1 in CAC_END_DOORS:
        rep_d = make_rect_extrusion(model, body_ctx, x1 - x0, y1 - y0, z1 - z0)
        el_d = assign_element(
            model, storey, "IfcDoor", dname, "DOOR", "ContainmentDoor",
            rep_d, placement_matrix((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0),
            f"cac:{dname}",
        )
        add_pset(model, el_d, "Pset_DCM_Containment", {
            "ContainmentID": "CAC-BC", "Component": "EndDoor",
            "Thickness_mm": x1 - x0, "AisleWidth_mm": y1 - y0, "Height_mm": z1 - z0,
        })

    # -------------------------------------------------------------------------
    # 5. SPRINKLERS (104 HEADS: 94 CEILING + 10 IN-AISLE) + ACHIEVED CLEARANCES
    # -------------------------------------------------------------------------
    sprinklers = generate_sprinklers()

    ct_bbs = [seg_aabb(p0, p1, CT_W, CT_H) for _, p0, p1 in CT_SEGMENTS]
    bw_bbs = [seg_aabb(p0, p1, BW_W, BW_H) for _, p0, p1 in BW_SEGMENTS]
    chw_bbs = [seg_aabb(p0, p1, CHW_OD, CHW_OD) for _, p0, p1 in CHW_SEGMENTS]

    ct_top_z = Z_CT + CT_H / 2.0
    bw_top_z = Z_BW + BW_H / 2.0
    min_spr_clr = 1e9

    for sname, sx, sy, sz_def, mtype in sprinklers:
        el_s = assign_element(
            model, storey, "IfcFireSuppressionTerminal", sname,
            "SPRINKLER", "Sprinkler",
            make_circle_extrusion(model, body_ctx, 25.0, 25.0),
            placement_matrix(sx, sy, sz_def),
            f"spr:{sname}",
        )
        under_ct = any(b[0] - 25.0 <= sx <= b[1] + 25.0 and b[2] - 25.0 <= sy <= b[3] + 25.0 for b in ct_bbs)
        under_bw = any(b[0] - 25.0 <= sx <= b[1] + 25.0 and b[2] - 25.0 <= sy <= b[3] + 25.0 for b in bw_bbs)
        under_chw = any(b[0] - 25.0 <= sx <= b[1] + 25.0 and b[2] - 25.0 <= sy <= b[3] + 25.0 for b in chw_bbs)

        clr_ct = round(sz_def - ct_top_z, 2)
        clr_bw = round(sz_def - bw_top_z, 2)
        clr_chw = round(sz_def - chw_top_z, 2)
        min_spr_clr = min(min_spr_clr, clr_ct, clr_bw, clr_chw)

        add_pset(model, el_s, "Pset_DCM_Sprinkler", {
            "MountType": mtype,
            "CenterX_mm": sx, "CenterY_mm": sy,
            "DeflectorElevation_mm": sz_def,
            "RequiredStandoff_mm": 460.0,
            "TrayPassesUnder": under_ct,
            "BuswayPassesUnder": under_bw,
            "CHWPassesUnder": under_chw,
            "VerticalClearanceToTray_mm": clr_ct,
            "VerticalClearanceToBusway_mm": clr_bw,
            "VerticalClearanceToCHW_mm": clr_chw,
        })

    # -------------------------------------------------------------------------
    # 6. OVERHEAD / UNDER-FLOOR MEP ROUTES (CT-1, BW-1, CHW-1)
    # -------------------------------------------------------------------------
    # Precompute exact minimum CT-BW separation per segment for Diagnostic Item 1
    ct_min_seps = [
        min(aabb_sep_axis(cb, bb) for bb in bw_bbs) for cb in ct_bbs
    ]
    bw_min_seps = [
        min(aabb_sep_axis(bb, cb) for cb in ct_bbs) for bb in bw_bbs
    ]
    global_min_ct_bw_sep = min(ct_min_seps)

    # 6a. Telecom Cable Tray CT-1
    ct_total_len = 0.0
    for idx, (sname, p0, p1) in enumerate(CT_SEGMENTS):
        L = seg_length(p0, p1)
        ct_total_len += L
        rep = make_horiz_segment_rep(model, body_ctx, "rect", CT_W, CT_H, L)
        el = assign_element(
            model, storey, "IfcCableCarrierSegment", sname,
            "CABLETRAYSEGMENT", "CableTray",
            rep, segment_matrix(p0, p1), f"mep:{sname}",
        )
        add_pset(model, el, "Pset_DCM_Pathway", {
            "Service": "CT-1", "System": "TelecomCableTray",
            "Zone": "UnderFloorPlenum", "ElevationBand": "BelowFinishedFloor",
            "Tier": "UpperUnderFloor",
            "Width_mm": CT_W, "Height_mm": CT_H, "Length_mm": round(L, 2),
            "CenterElevation_mm": Z_CT,
            "BottomElevation_mm": round(Z_CT - CT_H / 2.0, 2),
            "TopElevation_mm": round(Z_CT + CT_H / 2.0, 2),
            "MinSeparationToBusway_mm": round(ct_min_seps[idx], 2),
        })

    # 6b. Power Busway BW-1 + Diagnostic Item 4 Supports (<= 1400 mm spacing < 1500 mm max)
    bw_total_len = 0.0
    support_positions: list[tuple[str, float, float]] = []
    actual_max_span = 0.0
    sup_idx = 1

    for idx, (sname, p0, p1) in enumerate(BW_SEGMENTS):
        L = seg_length(p0, p1)
        bw_total_len += L
        rep = make_horiz_segment_rep(model, body_ctx, "rect", BW_W, BW_H, L)
        el = assign_element(
            model, storey, "IfcCableCarrierSegment", sname,
            "USERDEFINED", "Busway",
            rep, segment_matrix(p0, p1), f"mep:{sname}",
        )
        # Place supports along segment with <= 1400 mm spans (keeping 120 mm from ends)
        usable = max(0.0, L - 240.0)
        n_spans = max(1, math.ceil(usable / BW_DESIGN_SUPPORT_SPACING))
        span = usable / n_spans if n_spans > 0 else L
        actual_max_span = max(actual_max_span, span)
        ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
        for k in range(n_spans + 1):
            t = 120.0 + k * span
            support_positions.append((f"BW-SUP-{sup_idx:03d}", p0[0] + ux * t, p0[1] + uy * t))
            sup_idx += 1

        add_pset(model, el, "Pset_DCM_Pathway", {
            "Service": "BW-1", "System": "PowerBusway",
            "Zone": "UnderFloorPlenum", "ElevationBand": "BelowFinishedFloor",
            "Tier": "UpperUnderFloor",
            "Width_mm": BW_W, "Height_mm": BW_H, "Length_mm": round(L, 2),
            "CenterElevation_mm": Z_BW,
            "BottomElevation_mm": round(Z_BW - BW_H / 2.0, 2),
            "TopElevation_mm": round(Z_BW + BW_H / 2.0, 2),
            "MinSeparationToTray_mm": round(bw_min_seps[idx], 2),
            "MaxSupportSpacing_mm": BW_MAX_SUPPORT_SPACING,
            "ActualMaxSpan_mm": round(span, 2),
        })

    # Structural steel support pedestals bearing on StructuralSlab (Z=-600.0) up to BW-1 underside (-223.5)
    bw_bot_z = Z_BW - BW_H / 2.0  # -223.5 mm
    sup_h = bw_bot_z - Z_STRUCT_TOP  # 376.5 mm, 0.0 mm overlap with StructuralSlab, BW-1, and CHW-1
    for sup_name, sx, sy in support_positions:
        el_sup = assign_element(
            model, storey, "IfcBuildingElementProxy", sup_name,
            "USERDEFINED", "BuswaySupport",
            make_rect_extrusion(model, body_ctx, 40.0, 40.0, sup_h),
            placement_matrix(sx, sy, Z_STRUCT_TOP), f"sup:{sup_name}",
        )
        add_pset(model, el_sup, "Pset_DCM_Support", {
            "Service": "BW-1", "SupportType": "StructuralSlabPedestal",
            "MaxAllowedSpacing_mm": BW_MAX_SUPPORT_SPACING,
            "DesignSpacing_mm": BW_DESIGN_SUPPORT_SPACING,
            "CenterX_mm": round(sx, 2), "CenterY_mm": round(sy, 2),
            "BottomElevation_mm": Z_STRUCT_TOP, "TopElevation_mm": round(bw_bot_z, 2),
            "Height_mm": round(sup_h, 2),
        })

    # 6c. Chilled Water Pipe CHW-1 (DN100 + 25.4 mm insulation = 165.1 mm OD)
    chw_total_len = 0.0
    for sname, p0, p1 in CHW_SEGMENTS:
        L = seg_length(p0, p1)
        chw_total_len += L
        rep = make_horiz_segment_rep(model, body_ctx, "circle", CHW_OD, CHW_OD, L)
        el = assign_element(
            model, storey, "IfcPipeSegment", sname,
            "RIGIDSEGMENT", "ChilledWaterPipe",
            rep, segment_matrix(p0, p1), f"mep:{sname}",
        )
        add_pset(model, el, "Pset_DCM_Pathway", {
            "Service": "CHW-1", "System": "ChilledWater",
            "Zone": "UnderFloorPlenum", "ElevationBand": "BelowFinishedFloor",
            "Tier": "LowerUnderFloor",
            "NominalDiameter_mm": 100.0, "SteelOD_mm": CHW_STEEL_OD,
            "InsulationThickness_mm": CHW_INSUL, "InsulatedOD_mm": CHW_OD,
            "Length_mm": round(L, 2),
            "CenterElevation_mm": Z_CHW,
            "BottomElevation_mm": round(Z_CHW - CHW_R, 2),
            "TopElevation_mm": round(Z_CHW + CHW_R, 2),
        })

    # -------------------------------------------------------------------------
    # 7. DIAGNOSTIC ITEM 5: EXPLICIT SERVICE DROPS / TAPS / TERMINATIONS
    #    (All strictly clash-free in Z in [service_top, -35.0])
    # -------------------------------------------------------------------------
    drop_count = 0

    # 7a. CT-1 Cable Tray Drops (8 drops: West & East half-aisles serving Rows A, B, C, D)
    ct_drop_h = Z_ACCESS_BOT - ct_top_z  # 41.5 mm
    ct_drop_locs = [
        ("CT-DROP-AB-W1",  4800.0, 4350.0, "A/B-West"),
        ("CT-DROP-AB-W2",  9600.0, 4350.0, "A/B-West"),
        ("CT-DROP-AB-E1", 15000.0, 4350.0, "A/B-East"),
        ("CT-DROP-AB-E2", 18800.0, 4350.0, "A/B-East"),
        ("CT-DROP-CD-W1",  4800.0, 9300.0, "C/D-West"),
        ("CT-DROP-CD-W2",  9600.0, 9300.0, "C/D-West"),
        ("CT-DROP-CD-E1", 15000.0, 9300.0, "C/D-East"),
        ("CT-DROP-CD-E2", 18800.0, 9300.0, "C/D-East"),
    ]
    for dname, dx, dy, zone_lbl in ct_drop_locs:
        el_d = assign_element(
            model, storey, "IfcBuildingElementProxy", dname,
            "USERDEFINED", "TrayDrop",
            make_rect_extrusion(model, body_ctx, 60.0, 60.0, ct_drop_h),
            placement_matrix(dx, dy, ct_top_z), f"drop:{dname}",
        )
        add_pset(model, el_d, "Pset_DCM_ServiceDrop", {
            "Service": "CT-1", "ServedZone": zone_lbl,
            "CenterX_mm": dx, "CenterY_mm": dy,
            "BottomElevation_mm": round(ct_top_z, 2), "TopElevation_mm": Z_ACCESS_BOT,
        })
        drop_count += 1

    # 7b. BW-1 Busway Tap-Offs (8 taps, offset >= 150 mm from every busway support)
    bw_tap_h = Z_ACCESS_BOT - bw_top_z  # 41.5 mm
    bw_tap_candidates = [
        ("BW-TAP-AB-W1",  4800.0,  5100.0, "A/B-West"),
        ("BW-TAP-AB-W2",  9600.0,  5100.0, "A/B-West"),
        ("BW-TAP-AB-E1", 15000.0,  5100.0, "A/B-East"),
        ("BW-TAP-AB-E2", 18800.0,  5100.0, "A/B-East"),
        ("BW-TAP-CD-W1",  4800.0, 10050.0, "C/D-West"),
        ("BW-TAP-CD-W2",  9600.0, 10050.0, "C/D-West"),
        ("BW-TAP-CD-E1", 15000.0, 10050.0, "C/D-East"),
        ("BW-TAP-CD-E2", 18800.0, 10050.0, "C/D-East"),
    ]
    for dname, dx, dy, zone_lbl in bw_tap_candidates:
        # Ensure at least 150 mm clearance along X from any busway support on the same Y
        while any(abs(sy - dy) < 10.0 and abs(sx - dx) < 150.0 for _, sx, sy in support_positions):
            dx += 160.0
        el_d = assign_element(
            model, storey, "IfcBuildingElementProxy", dname,
            "USERDEFINED", "BuswayTap",
            make_rect_extrusion(model, body_ctx, 60.0, 60.0, bw_tap_h),
            placement_matrix(dx, dy, bw_top_z), f"drop:{dname}",
        )
        add_pset(model, el_d, "Pset_DCM_ServiceDrop", {
            "Service": "BW-1", "ServedZone": zone_lbl,
            "CenterX_mm": dx, "CenterY_mm": dy,
            "BottomElevation_mm": round(bw_top_z, 2), "TopElevation_mm": Z_ACCESS_BOT,
        })
        drop_count += 1

    # 7c. CHW-1 Terminations (16 vertical riser stubs, one per CRAH: 12 in-row + 4 perimeter)
    # Placed directly on the serving CHW branch (Y=2100, 4850, 9800), strictly clear of CT & BW!
    chw_term_h = Z_ACCESS_BOT - chw_top_z  # 362.45 mm
    used_chw_xy: list[tuple[float, float]] = []
    for cname, crow, ccx, ccy in (inrow_crahs_meta + perim_crahs_meta):
        if crow == "PERIMETER":
            ty = 2100.0
            tx = max(2900.0, min(24000.0, ccx))
        elif crow in ("A", "B"):
            ty = 4850.0
            tx = max(2900.0, min(19700.0, ccx))
        else:
            ty = 9800.0
            tx = max(2900.0, min(19400.0, ccx))
        # Offset slightly along branch if two CRAHs share exact X (e.g. Row A & Row B at X=4500)
        while any(abs(uy - ty) < 10.0 and abs(ux - tx) < 120.0 for ux, uy in used_chw_xy):
            tx += 150.0
        used_chw_xy.append((tx, ty))
        tname = f"CHW-TERM-{cname}"
        el_t = assign_element(
            model, storey, "IfcBuildingElementProxy", tname,
            "USERDEFINED", "CHWTermination",
            make_circle_extrusion(model, body_ctx, 25.0, chw_term_h),
            placement_matrix(tx, ty, chw_top_z), f"drop:{tname}",
        )
        add_pset(model, el_t, "Pset_DCM_ServiceDrop", {
            "Service": "CHW-1", "ServedEquipment": cname, "ServedRow": crow,
            "CenterX_mm": round(tx, 2), "CenterY_mm": round(ty, 2),
            "BottomElevation_mm": round(chw_top_z, 2), "TopElevation_mm": Z_ACCESS_BOT,
        })
        drop_count += 1

    # -------------------------------------------------------------------------
    # 8. STOREY-LEVEL DIAGNOSTIC SUMMARY PSET (ITEMS 1, 2, 3, 4, 5)
    # -------------------------------------------------------------------------
    add_pset(model, storey, "Pset_DCM_RoutingSummary", {
        "CT_TotalLength_mm": round(ct_total_len, 2),
        "CT_UnderFloorLength_mm": round(ct_total_len, 2),
        "CT_OverheadLength_mm": 0.0,
        "BW_TotalLength_mm": round(bw_total_len, 2),
        "BW_UnderFloorLength_mm": round(bw_total_len, 2),
        "BW_OverheadLength_mm": 0.0,
        "CHW_TotalLength_mm": round(chw_total_len, 2),
        "CHW_UnderFloorLength_mm": round(chw_total_len, 2),
        "CHW_OverheadLength_mm": 0.0,
        "TotalMEPLength_mm": round(ct_total_len + bw_total_len + chw_total_len, 2),
        "MinCTBWSeparation_mm": round(global_min_ct_bw_sep, 2),
        "MinSprinklerClearance_mm": round(min_spr_clr, 2),
        "BuswaySupportCount": len(support_positions),
        "BuswayMaxUnsupportedSpan_mm": round(actual_max_span, 2),
        "ServiceDropCount": drop_count,
        "OverheadPathwayZoneAvailable": False,
        "UnderFloorPlenumClearHeight_mm": 565.0,
    })

    # Ensure 100% deterministic GlobalIds and deterministic set ordering for byte-identical output
    for cls_name in ("IfcPropertySet", "IfcRelationship", "IfcOpeningElement"):
        for idx_ent, ent in enumerate(model.by_type(cls_name)):
            ent.GlobalId = det_guid(f"{cls_name}:{idx_ent}:{getattr(ent, 'Name', '')}")
    for ua in model.by_type("IfcUnitAssignment"):
        ua.Units = tuple(sorted(ua.Units, key=lambda u: u.id()))
    for rel in model.by_type("IfcRelContainedInSpatialStructure"):
        rel.RelatedElements = tuple(sorted(rel.RelatedElements, key=lambda e: e.id()))
    for rel in model.by_type("IfcRelDefinesByProperties"):
        rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))
    for rel in model.by_type("IfcRelAggregates"):
        rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))

    out_dir = os.path.dirname(os.path.abspath(output_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    model.write(output_path)


if __name__ == "__main__":
    out_ifc = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")
    build_model(out_ifc)
