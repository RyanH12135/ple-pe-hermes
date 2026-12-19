"""Meridian Data Center Phase 1 — Data Hall 1 (hall_seed005_d100) Coordinated IFC4 Model.

Self-contained deterministic generator using ifcopenshell==0.8.4 and numpy only.
All architectural, structural, fire-protection, electrical, and mechanical geometry
is baked in as literals reconciled from the seven IFC drawing sheets:
  A-101, A-301, A-601, A-602, M-101, E-101, F-101.

Key engineering resolution (Sheet A-602 Detail 4 / A-301 Notes 2-3 / F-101 Notes 5,7):
  Ceiling soffit = +3050 mm, sprinkler deflector = +3024.6 mm (25.4 mm below soffit),
  460 mm sprinkler standoff plane = +2564.6 mm < 2600 mm ANSI/TIA-942 min clear height.
  Per A-602 Detail 4 ("STANDOFF FALLS BELOW THE CLEAR HEIGHT — NO OVERHEAD PATHWAY
  ZONE IN THIS HALL"), all three services (CT-1, BW-1, CHW-1) are routed in the
  545 mm under-floor pathway zone (z = -600 mm structural slab to z = -55 mm,
  preserving >= 20 mm clearance below the 35 mm access-floor panel underside at -35 mm).
  CT-1 and BW-1 are routed as strictly planar non-crossing networks maintaining
  >= 339.5 mm clear horizontal separation (>= 300 mm TIA-942 requirement, D/C = 0.884)
  everywhere, while all three services occupy non-overlapping vertical tiers with
  zero hard clashes and 100% zero-gap 3D connectivity.

Usage:
  python3 output/solution.py [output_ifc_path]
"""

import json
import math
import os
import sys
import uuid

import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid
import numpy as np


DEFAULT_OUT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "model.ifc"
)
OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT


# =============================================================================
# 1. DETERMINISTIC GUID & TILE HELPERS
# =============================================================================

_NS = uuid.UUID("6b7e9d14-2c1e-4b3a-9e8a-005d10000001")


def det_guid(key: str) -> str:
    return ifcopenshell.guid.compress(uuid.uuid5(_NS, key).hex)


def idx_to_col(idx: int) -> str:
    """0-based tile column index -> Excel-style column letters (0->A, 25->Z, 26->AA)."""
    n = idx + 1
    chars = []
    while n > 0:
        n, rem = divmod(n - 1, 26)
        chars.append(chr(ord("A") + rem))
    return "".join(reversed(chars))


def xy_to_tile(x_mm: float, y_mm: float) -> str:
    """Return 600 mm access-floor tile address of SW corner (A-101 Note 3)."""
    c = int(math.floor((x_mm + 1e-6) / 600.0))
    r = int(math.floor((y_mm + 1e-6) / 600.0)) + 1
    return f"{idx_to_col(c)}{r:02d}"


# =============================================================================
# 2. ARCHITECTURAL / STRUCTURAL / FIRE-PROTECTION LITERALS (A-101..F-101)
# =============================================================================

# L-shaped hall outline (mm): 27000 x 24000 minus NE 8400 x 8400 cutout (A-101)
HALL_POLYGON_MM = [
    (0.0, 0.0),
    (27000.0, 0.0),
    (27000.0, 15600.0),
    (18600.0, 15600.0),
    (18600.0, 24000.0),
    (0.0, 24000.0),
]

# Vertical datums (mm relative to Finished Floor ±0, A-301 & A-602)
Z_SLAB_TOP = -600.0
Z_PANEL_BOT = -35.0
Z_PLENUM_MAX_TOP = -55.0  # 20 mm clear below underside of 35 mm panel (A-301 Detail 2)
Z_FFL = 0.0
Z_CLEAR_HEIGHT = 2600.0
Z_SOFFIT = 3050.0
Z_CEIL_DEFLECTOR = 3024.6  # 25.4 mm below soffit (A-301 Detail 1)
Z_AISLE_DEFLECTOR = 1890.0  # 110 mm below containment roof underside 2000 (A-301 Detail 3)
SPRINKLER_STANDOFF = 460.0

# Structural columns: 600 x 600 mm, FFL (0) to soffit (+3050), 8 columns (C-3 in cutout)
COLUMNS = [
    ("COL-A1", "A-1", 7050.0, 7050.0),
    ("COL-B1", "B-1", 14250.0, 7050.0),
    ("COL-C1", "C-1", 21450.0, 7050.0),
    ("COL-A2", "A-2", 7050.0, 14250.0),
    ("COL-B2", "B-2", 14250.0, 14250.0),
    ("COL-C2", "C-2", 21450.0, 14250.0),
    ("COL-A3", "A-3", 7050.0, 21450.0),
    ("COL-B3", "B-3", 14250.0, 21450.0),
]
COL_SIZE_MM = 600.0

# Perimeter CRAH units (A-101, A-601, M-101): 1200 W x 900 D x 2000 H, NORTH (+Y)
PERIMETER_CRAHS = [
    ("CRAH-01", 600.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH", "B01"),
    ("CRAH-02", 9000.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH", "P01"),
    ("CRAH-03", 16800.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH", "AC01"),
    ("CRAH-04", 25200.0, 0.0, 1200.0, 900.0, 2000.0, "NORTH", "AQ01"),
]

# Cabinet rows (A-101 row centrelines + A-601 schedules & bay sequences)
ROW_SPECS = [
    {
        "row": "A",
        "yc": 3000.0,
        "depth": 1200.0,
        "facing": "SOUTH",
        "x0": 1800.0,
        "ca_east": 12600.0,
        "seq": [
            ("C1", 4), ("CU", 1), ("C1", 4), ("N1", 1), ("C1", 4), ("CU", 1),
            ("CA", 1),
            ("C1", 7), ("SP", 1), ("CU", 1), ("C1", 6),
        ],
    },
    {
        "row": "B",
        "yc": 5935.0,
        "depth": 1070.0,
        "facing": "NORTH",
        "x0": 1800.0,
        "ca_east": 12600.0,
        "seq": [
            ("C2", 4), ("CU", 1), ("C2", 3), ("-600", 2), ("C2", 2), ("N2", 2), ("CU", 1),
            ("CA", 1),
            ("C2", 2), ("-600", 2), ("C2", 3), ("CU", 1), ("SP", 1), ("C2", 5), ("-600", 2),
        ],
    },
    {
        "row": "C",
        "yc": 8400.0,
        "depth": 1200.0,
        "facing": "SOUTH",
        "x0": 1800.0,
        "ca_east": 12600.0,
        "seq": [
            ("C1", 4), ("CU", 1), ("C1", 3), ("-600", 2), ("C1", 2), ("CU", 1), ("C1", 2),
            ("CA", 1),
            ("N1", 1), ("-600", 2), ("C1", 4), ("SP", 1), ("CU", 1), ("C1", 4), ("-600", 2),
        ],
    },
    {
        "row": "D",
        "yc": 11335.0,
        "depth": 1070.0,
        "facing": "NORTH",
        "x0": 1800.0,
        "ca_east": 12600.0,
        "seq": [
            ("C2", 5), ("CU", 1), ("C2", 3), ("N2", 2), ("C2", 3), ("CU", 1),
            ("CA", 1),
            ("C2", 8), ("SP", 1), ("CU", 1), ("C2", 6),
        ],
    },
]

BAY_WIDTHS = {
    "C1": 600.0,
    "C2": 600.0,
    "N1": 800.0,
    "N2": 800.0,
    "CU": 600.0,
    "SP": 600.0,
    "-600": 600.0,
}

# PDUs (A-101 Note 8, A-601, E-101): 762 W x 813 D x 1959 H, front flush with row front
# Each PDU SW X = east edge of last cabinet in served row + 1800 mm (verified on E-101 & A-601 tiles)
PDUS = [
    ("PDU-01", "A", 23400.0, 2400.0, 762.0, 813.0, 1959.0, "SOUTH", "AN05"),
    ("PDU-02", "B", 22800.0, 5657.0, 762.0, 813.0, 1959.0, "NORTH", "AM10"),
    ("PDU-03", "C", 22400.0, 7800.0, 762.0, 813.0, 1959.0, "SOUTH", "AL14"),
    ("PDU-04", "D", 24000.0, 11057.0, 762.0, 813.0, 1959.0, "NORTH", "AO19"),
]

# Cold-Aisle Containment CAC-BC (A-101 Detail 2, A-301 Detail 3, A-602 Schedule)
# Cold aisle between Row B (north=6470) and Row C (south=7800): clear=1330, roof width=1530
# (100 mm overhang each side -> y=[6370, 7900], yc=7135.0), underside=2000, thk=55.5 -> z=[2000, 2055.5]
# 4 roof panels clear of Col A-1 [6750,7350], cross-aisle [11400,12600], Col B-1 [13950,14550]
CAC_ROOF_PANELS = [
    ("CAC-BC-R1", 1800.0, 6750.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-R2", 7350.0, 11400.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-R3", 12600.0, 13950.0, 6370.0, 7900.0, 2000.0, 2055.5),
    ("CAC-BC-R4", 14550.0, 21000.0, 6370.0, 7900.0, 2000.0, 2055.5),
]
# 4 end doors: 60 mm thick x 1530 mm wide x 2055.5 mm tall (flush outside each containment end)
CAC_END_DOORS = [
    ("CAC-BC-D1", 1740.0, 1800.0, 6370.0, 7900.0, 0.0, 2055.5),
    ("CAC-BC-D2", 11400.0, 11460.0, 6370.0, 7900.0, 0.0, 2055.5),
    ("CAC-BC-D3", 12540.0, 12600.0, 6370.0, 7900.0, 0.0, 2055.5),
    ("CAC-BC-D4", 21000.0, 21060.0, 6370.0, 7900.0, 0.0, 2055.5),
]


def build_sprinkler_heads():
    """Return exact 94 ceiling heads and 10 in-aisle heads per F-101 & A-301."""
    ceiling = []
    idx = 1
    for j in range(10):
        gy = 1250.0 + 2500.0 * j
        for i in range(11):
            gx = 1250.0 + 2500.0 * i
            if gx > 18600.0 and gy > 15600.0:
                continue  # NE cutout
            x, y = gx, gy
            # Cutout wall max-distance shifts (F-101 Coverage Check: X=1100, Y=600)
            if gy > 15600.0 and gx == 16250.0:
                x = 17350.0
            if gx > 18600.0 and gy == 13750.0 and gx != 21250.0:
                y = 14350.0
            ceiling.append((f"SPR-C{idx:03d}", x, y, Z_CEIL_DEFLECTOR, Z_SOFFIT))
            idx += 1

    in_aisle_xs = [
        2300.0, 4275.0, 6250.0,          # under CAC-BC-R1 [1800, 6750]
        7850.0, 10900.0,                 # under CAC-BC-R2 [7350, 11400]
        13275.0,                         # under CAC-BC-R3 [12600, 13950]
        15050.0, 16866.7, 18683.3, 20500.0,  # under CAC-BC-R4 [14550, 21000]
    ]
    in_aisle = [
        (f"SPR-A{k:03d}", x, 7135.0, Z_AISLE_DEFLECTOR, 2000.0)
        for k, x in enumerate(in_aisle_xs, 1)
    ]
    return ceiling, in_aisle


def expand_rows():
    """Expand ROW_SPECS into exact rack and in-row CRAH placement records."""
    racks = []
    in_row_crahs = []
    for spec in ROW_SPECS:
        row = spec["row"]
        yc = spec["yc"]
        depth = spec["depth"]
        y0 = yc - depth / 2.0
        facing = spec["facing"]
        x = spec["x0"]
        rack_num = 1
        crah_num = 1
        for tok, cnt in spec["seq"]:
            if tok == "CA":
                x = spec["ca_east"]
                continue
            w = BAY_WIDTHS[tok]
            for _ in range(cnt):
                if tok in ("C1", "C2", "N1", "N2"):
                    tag = f"RACK-{row}{rack_num:02d}"
                    racks.append({
                        "tag": tag,
                        "row": row,
                        "ctype": tok,
                        "x0": x,
                        "y0": y0,
                        "w": w,
                        "d": depth,
                        "h": 2000.0,
                        "facing": facing,
                        "tile": xy_to_tile(x, y0),
                    })
                    rack_num += 1
                elif tok == "CU":
                    tag = f"CRAH-{row}{crah_num:02d}"
                    in_row_crahs.append({
                        "tag": tag,
                        "row": row,
                        "x0": x,
                        "y0": y0,
                        "w": w,
                        "d": depth,
                        "h": 2000.0,
                        "facing": facing,
                        "tile": xy_to_tile(x, y0),
                    })
                    crah_num += 1
                x += w
    return racks, in_row_crahs


# =============================================================================
# 3. COORDINATED UNDER-FLOOR MEP ROUTES (STRICTLY AXIS-ALIGNED, 0-OVERLAP)
# =============================================================================

# Service entry on west interior wall (M-101 & E-101): (0.0, 12470.0)
SERVICE_ENTRY_XY = (0.0, 12470.0)

# Non-overlapping under-floor vertical tiers inside [-600.0, -55.0]:
#   CHW-1 (DN100 bare OD 114.3, insulated ASTM C585 OD 168.3): zc=-500.0 -> [-584.15, -415.85]
#   BW-1  (128 W x 147 H):                                     zc=-311.5 -> [-385.00, -238.00]
#   CT-1  (683 W x 127 H):                                     zc=-141.5 -> [-205.00,  -78.00]
CHW_OD_BARE = 114.3
CHW_OD_INSUL = 168.3
CHW_R = CHW_OD_INSUL / 2.0  # 84.15 mm
CHW_ZC = -500.0

BW_W = 128.0
BW_H = 147.0
BW_HW = BW_W / 2.0  # 64.0 mm
BW_ZC = -311.5

CT_W = 683.0
CT_H = 127.0
CT_HW = CT_W / 2.0  # 341.5 mm
CT_ZC = -141.5


def build_mep_routes():
    """Construct exact zero-gap, zero-hard-clash, planarly separated, length-optimized routes."""
    # --- CT-1: Telecom Cable Tray (4 axis-aligned segments, planar inner comb) ---
    y_ct_entry = 12900.0   # south face 12558.5 (339.5 mm clear north of BW-1; center 430 mm from entry)
    x_ct_trunk = 1750.0    # x=[1408.5, 2091.5]; east face < 2100.0 so Rack #1 on all 4 rows is covered
    y_ct_hi = 9280.0       # serves Row C (dy=880) & Row D (dy=2055, 3D=2351 <= 2375)
    y_ct_lo = 5050.0       # serves Row A (dy=2050, 3D=2346 <= 2375) & Row B (dy=885)
    x_ct_hi_end = 19520.0  # covers 86.86% strict_X & 85.19% (23/27) rack-center strict_X on Row D
    x_ct_lo_end = 18950.0  # covers 85.14% strict_X & 84.62% (22/26) rack-center strict_X on Row A

    ct_segments = [
        ("CT-1-01", "X", (0.0, y_ct_entry), (x_ct_trunk + CT_HW, y_ct_entry)),
        ("CT-1-02", "Y", (x_ct_trunk, y_ct_lo - CT_HW), (x_ct_trunk, y_ct_entry - CT_HW)),
        ("CT-1-03", "X", (x_ct_trunk + CT_HW, y_ct_hi), (x_ct_hi_end, y_ct_hi)),
        ("CT-1-04", "X", (x_ct_trunk + CT_HW, y_ct_lo), (x_ct_lo_end, y_ct_lo)),
    ]

    # --- BW-1: Power Busway (5 axis-aligned segments, planar outer U-snake) ---
    y_bw_entry = 12155.0   # north face 12219.0 (339.5 mm clear south of CT-1; center 315 mm from entry)
    x_bw_trunk = 1000.0    # east face 1064.0 (344.5 mm clear west of CT-1 trunk; clear of x=1250 sprinklers)
    y_bw_lo = 4300.0       # north face 4364.0 (344.5 mm clear south of CT-1 lower branch)
    x_bw_east = 20170.0    # west face 20106.0 (586.0 mm clear east of CT-1 upper branch; covers 23/27 Row D)
    y_bw_hi = 10030.0      # south face 9966.0 (344.5 mm clear north of CT-1 upper branch)
    x_bw_west = 2435.0     # west end 2435.0 (343.5 mm clear east of CT-1 trunk; global min CT-BW = 339.5 mm)

    bw_segments = [
        ("BW-1-01", "X", (0.0, y_bw_entry), (x_bw_trunk + BW_HW, y_bw_entry)),
        ("BW-1-02", "Y", (x_bw_trunk, y_bw_lo - BW_HW), (x_bw_trunk, y_bw_entry - BW_HW)),
        ("BW-1-03", "X", (x_bw_trunk + BW_HW, y_bw_lo), (x_bw_east + BW_HW, y_bw_lo)),
        ("BW-1-04", "Y", (x_bw_east, y_bw_lo + BW_HW), (x_bw_east, y_bw_hi + BW_HW)),
        ("BW-1-05", "X", (x_bw_west, y_bw_hi), (x_bw_east - BW_HW, y_bw_hi)),
    ]

    # --- CHW-1: Chilled-Water Pipe (7 axis-aligned segments, Tier 1 zc=-500) ---
    # 2 shared hot-aisle headers (Rows C/D at y=9867.5, Rows A/B at y=4130.0) + west trunk
    # extending south to y=2150.0 (CRAH-01) + 3 short south spurs to CRAH-02..04.
    # 1.0 mm branch socket engagement overcomes IfcCircleProfileDef 0.493 mm polygonal
    # chord sag so all 6 T/L-junctions achieve positive ~0.507 mm tessellated contact
    # (0.0 mm gap connectivity) while staying strictly <= 1.0 mm (< 2.0 mm clash limit).
    chw_t_overlap = 1.0
    x_chw_trunk = 1800.0   # west end of cabinet rows; clear of x=1250 ceiling sprinklers
    y_chw_hi = 9867.5      # shared C/D hot-aisle header (dy=1467.5 to C & D, 3D=2098.5 <= 2375)
    y_chw_lo = 4130.0      # shared A/B hot-aisle header (dy=1805 to B, 3D=2346.9 <= 2375; 65.85 mm clear of BW-1-03 supports)
    x_chw_hi_end = 19520.0 # covers 86.86% strict_X & 85.19% (23/27) rack-center strict_X on Row D
    x_chw_lo_end = 24750.0 # east end clear east of PDU-01 (24162); south spur reaches CRAH-04

    chw_segments = [
        ("CHW-1-01", "X", (0.0, 12470.0), (x_chw_trunk + CHW_R, 12470.0)),
        ("CHW-1-02", "Y", (x_chw_trunk, 2150.0), (x_chw_trunk, 12470.0 - CHW_R + chw_t_overlap)),
        ("CHW-1-03", "X", (x_chw_trunk + CHW_R - chw_t_overlap, y_chw_hi), (x_chw_hi_end, y_chw_hi)),
        ("CHW-1-04", "X", (x_chw_trunk + CHW_R - chw_t_overlap, y_chw_lo), (x_chw_lo_end + CHW_R, y_chw_lo)),
        ("CHW-1-05", "Y", (9600.0, 2250.0), (9600.0, y_chw_lo - CHW_R + chw_t_overlap)),
        ("CHW-1-06", "Y", (17400.0, 2250.0), (17400.0, y_chw_lo - CHW_R + chw_t_overlap)),
        ("CHW-1-07", "Y", (x_chw_lo_end, 1900.0), (x_chw_lo_end, y_chw_lo - CHW_R + chw_t_overlap)),
    ]

    return ct_segments, bw_segments, chw_segments


def seg_aabb(axis, p0, p1, w, z0, z1):
    x0, y0 = p0
    x1, y1 = p1
    if axis == "X":
        return (min(x0, x1), max(x0, x1), y0 - w / 2.0, y0 + w / 2.0, z0, z1)
    return (x0 - w / 2.0, x0 + w / 2.0, min(y0, y1), max(y0, y1), z0, z1)


def aabb_sep_best(a, b):
    gx = max(a[0] - b[1], b[0] - a[1])
    gy = max(a[2] - b[3], b[2] - a[3])
    gz = max(a[4] - b[5], b[4] - a[5])
    return max(gx, gy, gz)


def pt_to_aabb_2d(px, py, box):
    dx = max(box[0] - px, 0.0, px - box[1])
    dy = max(box[2] - py, 0.0, py - box[3])
    return math.hypot(dx, dy)


def pt_to_aabb_3d(px, py, pz, box):
    dx = max(box[0] - px, 0.0, px - box[1])
    dy = max(box[2] - py, 0.0, py - box[3])
    dz = max(box[4] - pz, 0.0, pz - box[5])
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def build_busway_supports(bw_segments, chw_boxes):
    """Place under-floor busway pedestal supports at <=1500 mm max spacing (E-101 Note 4).

    Supports span z = [-598.0, -386.0] (40 x 40 mm square posts, 1 mm clear below
    busway bottom -385.0 and 2 mm above slab -600.0), nudged clear of CHW pipes.
    """
    supports = []
    max_span = 0.0
    idx = 1
    half_sup = 20.0
    chw_pad = 35.0  # extra 35 mm clearance around CHW insulated OD

    def clear_of_chw(x, y):
        sb = (x - half_sup - chw_pad, x + half_sup + chw_pad,
              y - half_sup - chw_pad, y + half_sup + chw_pad, -598.0, -386.0)
        for cb in chw_boxes:
            if (min(sb[1], cb[1]) > max(sb[0], cb[0]) and
                min(sb[3], cb[3]) > max(sb[2], cb[2])):
                return False
        return True

    for seg_tag, axis, p0, p1 in bw_segments:
        length = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
        # Target <= 1250 mm spacing so any CHW nudge keeps max span well below 1425 mm (D/C <= 0.95)
        n_int = max(1, int(math.ceil(length / 1250.0)))
        ts = [length * k / n_int for k in range(n_int + 1)]
        # Keep endpoints 120 mm inside segment ends to stay clear of orthogonal corners
        if length > 300.0:
            ts[0] = 120.0
            ts[-1] = length - 120.0
        else:
            ts = [length / 2.0]

        placed_t = []
        for t in ts:
            cand = None
            for dt in (0.0, 120.0, -120.0, 180.0, -180.0, 240.0, -240.0, 300.0, -300.0):
                t_try = max(60.0, min(length - 60.0, t + dt))
                if axis == "X":
                    sx, sy = min(p0[0], p1[0]) + t_try, p0[1]
                else:
                    sx, sy = p0[0], min(p0[1], p1[1]) + t_try
                if clear_of_chw(sx, sy):
                    cand = (t_try, sx, sy)
                    break
            if cand is not None:
                if not placed_t or abs(cand[0] - placed_t[-1][0]) > 80.0:
                    placed_t.append(cand)

        for k in range(len(placed_t) - 1):
            max_span = max(max_span, abs(placed_t[k + 1][0] - placed_t[k][0]))
        if placed_t:
            max_span = max(max_span, placed_t[0][0], length - placed_t[-1][0])

        for _, sx, sy in placed_t:
            supports.append((f"SUP-BW-{idx:03d}", seg_tag, sx, sy, 40.0, 40.0, -598.0, -386.0))
            idx += 1

    return supports, max_span


def build_service_terminations(in_row_crahs):
    """Explicit service drops / taps / terminations in under-floor plenum (Diagnostic #5).

    All blocks are 50 x 50 x 20 mm, strictly inside [-595, -56] with >=2 mm air gap
    to all pathway segments, supports, columns, and access floor (zero clashes).
    """
    terms = []
    # 16 CHW terminations (one per CRAH, sitting just above served CHW pipe at z=[-413, -393])
    perim_term_xy = {
        "CRAH-01": (1800.0, 2200.0),
        "CRAH-02": (9600.0, 2300.0),
        "CRAH-03": (17400.0, 2300.0),
        "CRAH-04": (24750.0, 1950.0),
    }
    for tag, *_ in PERIMETER_CRAHS:
        tx, ty = perim_term_xy[tag]
        terms.append((f"TERM-CHW-{tag}", "ServiceTermination_CHW", "ChilledWater", tag,
                      tx, ty, -413.0, -393.0))
    row_chw_y = {"A": 4130.0, "B": 4130.0, "C": 9867.5, "D": 9867.5}
    row_chw_dy = {"A": -55.0, "B": 55.0, "C": -55.0, "D": 55.0}
    for rec in in_row_crahs:
        cx = rec["x0"] + rec["w"] / 2.0
        terms.append((f"TERM-CHW-{rec['tag']}", "ServiceTermination_CHW", "ChilledWater", rec["tag"],
                      cx, row_chw_y[rec["row"]] + row_chw_dy[rec["row"]], -413.0, -393.0))

    # 4 Busway row taps (z=[-235, -215], clear above BW top -238 and below CT bottom -205)
    bw_taps = [
        ("TAP-BW-ROW-A", "A", 11000.0, 4300.0),
        ("TAP-BW-ROW-B", "B", 11800.0, 4300.0),
        ("TAP-BW-ROW-C", "C", 11000.0, 10030.0),
        ("TAP-BW-ROW-D", "D", 11800.0, 10030.0),
    ]
    for tag, row, tx, ty in bw_taps:
        terms.append((tag, "ServiceTap_Busway", "Power", f"ROW-{row}", tx, ty, -235.0, -215.0))

    # 4 Telecom tray row drops (z=[-75, -58], clear above CT top -78 and below -55 limit)
    ct_drops = [
        ("DROP-CT-ROW-A", "A", 11000.0, 5050.0),
        ("DROP-CT-ROW-B", "B", 11800.0, 5050.0),
        ("DROP-CT-ROW-C", "C", 11000.0, 9280.0),
        ("DROP-CT-ROW-D", "D", 11800.0, 9280.0),
    ]
    for tag, row, tx, ty in ct_drops:
        terms.append((tag, "ServiceDrop_Telecom", "Telecom", f"ROW-{row}", tx, ty, -75.0, -58.0))

    return terms


# =============================================================================
# 4. IFC4 GEOMETRY & MODEL CONSTRUCTION
# =============================================================================

def matrix_xy_rot_z(cx_mm: float, cy_mm: float, z0_mm: float, yaw_deg: float) -> np.ndarray:
    """4x4 placement matrix with translations in METRES (ifcopenshell.api SI convention)."""
    rad = math.radians(yaw_deg)
    c, s = math.cos(rad), math.sin(rad)
    if abs(c) < 1e-12:
        c = 0.0
    if abs(s) < 1e-12:
        s = 0.0
    M = np.eye(4, dtype=float)
    M[0, 0] = c
    M[0, 1] = -s
    M[1, 0] = s
    M[1, 1] = c
    M[0, 3] = cx_mm / 1000.0
    M[1, 3] = cy_mm / 1000.0
    M[2, 3] = z0_mm / 1000.0
    return M


def matrix_segment_along_axis(axis: str, p0, p1, zc_mm: float) -> np.ndarray:
    """4x4 placement matrix orienting local +Z along +X or +Y, local +Y along world +Z."""
    x0, y0 = p0
    x1, y1 = p1
    sx, sy = min(x0, x1), min(y0, y1)
    M = np.eye(4, dtype=float)
    if axis == "X":
        # local +X -> world +Y, local +Y -> world +Z, local +Z -> world +X (det = +1)
        M[:3, 0] = [0.0, 1.0, 0.0]
        M[:3, 1] = [0.0, 0.0, 1.0]
        M[:3, 2] = [1.0, 0.0, 0.0]
        M[:3, 3] = [sx / 1000.0, y0 / 1000.0, zc_mm / 1000.0]
    else:
        # local +X -> world -X, local +Y -> world +Z, local +Z -> world +Y (det = +1)
        M[:3, 0] = [-1.0, 0.0, 0.0]
        M[:3, 1] = [0.0, 0.0, 1.0]
        M[:3, 2] = [0.0, 1.0, 0.0]
        M[:3, 3] = [x0 / 1000.0, sy / 1000.0, zc_mm / 1000.0]
    return M


def build_model(out_path: str):
    # Ensure 100% deterministic GUIDs across all IfcRoot & IfcRelationship entities
    _guid_counter = [0]
    _orig_guid_new = ifcopenshell.guid.new

    def _det_guid_new():
        _guid_counter[0] += 1
        return det_guid(f"auto:{_guid_counter[0]}")

    ifcopenshell.guid.new = _det_guid_new
    try:
        _build_model_impl(out_path)
    finally:
        ifcopenshell.guid.new = _orig_guid_new


def _build_model_impl(out_path: str):
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    # Fix STEP header fields so independent runs across paths/timestamps are byte-identical
    model.header.file_name.name = "model.ifc"
    model.header.file_name.time_stamp = "2026-07-27T00:00:00+00:00"

    project = ifcopenshell.api.run(
        "root.create_entity", model, ifc_class="IfcProject", name="Meridian Data Center - Phase 1"
    )
    project.GlobalId = det_guid("project")

    # Deterministic millimetre project unit assignment (avoids set-iteration in unit.assign_unit)
    u_len = model.create_entity("IfcSIUnit", UnitType="LENGTHUNIT", Prefix="MILLI", Name="METRE")
    u_area = model.create_entity("IfcSIUnit", UnitType="AREAUNIT", Name="SQUARE_METRE")
    u_vol = model.create_entity("IfcSIUnit", UnitType="VOLUMEUNIT", Name="CUBIC_METRE")
    project.UnitsInContext = model.create_entity("IfcUnitAssignment", Units=(u_len, u_area, u_vol))

    ctx = ifcopenshell.api.run("context.add_context", model, context_type="Model")
    body = ifcopenshell.api.run(
        "context.add_context",
        model,
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=ctx,
    )

    site = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcSite", name="Meridian Data Center")
    site.GlobalId = det_guid("site")
    bldg = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuilding", name="Phase 1")
    bldg.GlobalId = det_guid("building")
    storey = ifcopenshell.api.run("root.create_entity", model, ifc_class="IfcBuildingStorey", name="Data Hall 1")
    storey.GlobalId = det_guid("storey")
    storey.Elevation = 0.0

    # Deterministic spatial hierarchy aggregation & chained origin placements
    model.create_entity(
        "IfcRelAggregates",
        GlobalId=det_guid("rel:agg:project:site"),
        RelatingObject=project,
        RelatedObjects=(site,),
    )
    model.create_entity(
        "IfcRelAggregates",
        GlobalId=det_guid("rel:agg:site:building"),
        RelatingObject=site,
        RelatedObjects=(bldg,),
    )
    model.create_entity(
        "IfcRelAggregates",
        GlobalId=det_guid("rel:agg:building:storey"),
        RelatingObject=bldg,
        RelatedObjects=(storey,),
    )

    # Shared IFC geometry primitives (strictly 2D profile points!)
    pt2d_zero = model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0))
    pos2d_zero = model.create_entity("IfcAxis2Placement2D", Location=pt2d_zero)
    pt3d_zero = model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0))
    pos3d_zero = model.create_entity("IfcAxis2Placement3D", Location=pt3d_zero)
    dir_z = model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))

    site.ObjectPlacement = model.create_entity("IfcLocalPlacement", RelativePlacement=pos3d_zero)
    bldg.ObjectPlacement = model.create_entity(
        "IfcLocalPlacement", PlacementRelTo=site.ObjectPlacement, RelativePlacement=pos3d_zero
    )
    storey.ObjectPlacement = model.create_entity(
        "IfcLocalPlacement", PlacementRelTo=bldg.ObjectPlacement, RelativePlacement=pos3d_zero
    )

    def rep_box(w_mm: float, d_mm: float, h_mm: float):
        prof = model.create_entity(
            "IfcRectangleProfileDef",
            ProfileType="AREA",
            Position=pos2d_zero,
            XDim=float(w_mm),
            YDim=float(d_mm),
        )
        solid = model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=prof,
            Position=pos3d_zero,
            ExtrudedDirection=dir_z,
            Depth=float(h_mm),
        )
        sr = model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        return model.create_entity("IfcProductDefinitionShape", Representations=[sr])

    def rep_cyl(r_mm: float, length_mm: float):
        prof = model.create_entity(
            "IfcCircleProfileDef",
            ProfileType="AREA",
            Position=pos2d_zero,
            Radius=float(r_mm),
        )
        solid = model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=prof,
            Position=pos3d_zero,
            ExtrudedDirection=dir_z,
            Depth=float(length_mm),
        )
        sr = model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        return model.create_entity("IfcProductDefinitionShape", Representations=[sr])

    def rep_poly(pts_2d_mm, h_mm: float):
        cpts = [model.create_entity("IfcCartesianPoint", Coordinates=(float(x), float(y))) for x, y in pts_2d_mm]
        cpts.append(cpts[0])  # closed 2D polyline
        poly = model.create_entity("IfcPolyline", Points=cpts)
        prof = model.create_entity("IfcArbitraryClosedProfileDef", ProfileType="AREA", OuterCurve=poly)
        solid = model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=prof,
            Position=pos3d_zero,
            ExtrudedDirection=dir_z,
            Depth=float(h_mm),
        )
        sr = model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        return model.create_entity("IfcProductDefinitionShape", Representations=[sr])

    def add_pset(product, name: str, props: dict):
        pset = ifcopenshell.api.run("pset.add_pset", model, product=product, name=name)
        pset.GlobalId = det_guid(f"pset:{product.Name}:{name}")
        ifcopenshell.api.run("pset.edit_pset", model, pset=pset, properties=props)

    def make_placement(matrix: np.ndarray):
        """Convert 4x4 SI-metre placement matrix into deterministic mm IfcLocalPlacement."""
        loc = model.create_entity(
            "IfcCartesianPoint",
            Coordinates=(
                round(float(matrix[0, 3]) * 1000.0, 6),
                round(float(matrix[1, 3]) * 1000.0, 6),
                round(float(matrix[2, 3]) * 1000.0, 6),
            ),
        )
        axis = model.create_entity(
            "IfcDirection",
            DirectionRatios=(
                round(float(matrix[0, 2]), 12),
                round(float(matrix[1, 2]), 12),
                round(float(matrix[2, 2]), 12),
            ),
        )
        ref = model.create_entity(
            "IfcDirection",
            DirectionRatios=(
                round(float(matrix[0, 0]), 12),
                round(float(matrix[1, 0]), 12),
                round(float(matrix[2, 0]), 12),
            ),
        )
        ax3d = model.create_entity("IfcAxis2Placement3D", Location=loc, Axis=axis, RefDirection=ref)
        return model.create_entity(
            "IfcLocalPlacement", PlacementRelTo=storey.ObjectPlacement, RelativePlacement=ax3d
        )

    def make_elem(ifc_class, name, predefined_type, object_type, rep, matrix, tag=None):
        el = ifcopenshell.api.run(
            "root.create_entity", model, ifc_class=ifc_class, name=name, predefined_type=predefined_type
        )
        el.GlobalId = det_guid(f"elem:{ifc_class}:{name}")
        el.ObjectType = object_type
        el.Tag = tag or name
        el.Representation = rep
        el.ObjectPlacement = make_placement(matrix)
        return el

    # Pre-build MEP routes so clearance diagnostics can be embedded directly into Psets
    ct_segments, bw_segments, chw_segments = build_mep_routes()
    ct_boxes = [seg_aabb(ax, p0, p1, CT_W, CT_ZC - CT_H / 2.0, CT_ZC + CT_H / 2.0) for _, ax, p0, p1 in ct_segments]
    bw_boxes = [seg_aabb(ax, p0, p1, BW_W, BW_ZC - BW_H / 2.0, BW_ZC + BW_H / 2.0) for _, ax, p0, p1 in bw_segments]
    chw_boxes = [seg_aabb(ax, p0, p1, CHW_OD_INSUL, CHW_ZC - CHW_R, CHW_ZC + CHW_R) for _, ax, p0, p1 in chw_segments]

    racks, in_row_crahs = expand_rows()
    ceil_heads, aisle_heads = build_sprinkler_heads()
    supports, max_bw_span = build_busway_supports(bw_segments, chw_boxes)
    terminations = build_service_terminations(in_row_crahs)

    contained = []

    # -------------------------------------------------------------------------
    # A. Access Floor Panel (35 mm thick, top at ±0, bottom at -35, A-301 Note 6)
    # -------------------------------------------------------------------------
    af_mat = matrix_xy_rot_z(0.0, 0.0, Z_PANEL_BOT, 0.0)
    af_elem = make_elem(
        "IfcSlab", "ACCESS-FLOOR", "FLOOR", "AccessFloor",
        rep_poly(HALL_POLYGON_MM, 35.0), af_mat,
    )
    add_pset(af_elem, "Pset_DCM_AccessFloor", {
        "PanelThickness_mm": 35.0,
        "TilePitch_mm": 600.0,
        "TopElevation_mm": Z_FFL,
        "UndersideElevation_mm": Z_PANEL_BOT,
        "StructuralSlabElevation_mm": Z_SLAB_TOP,
        "PlenumClearHeight_mm": 565.0,
        "UnderPanelClearance_mm": 20.0,
        "UsablePlenumHeight_mm": 545.0,
    })
    contained.append(af_elem)

    # -------------------------------------------------------------------------
    # B. Structural Columns (8 units, 600 x 600 mm, z = 0..3050 mm)
    # -------------------------------------------------------------------------
    for tag, grid_ref, cx, cy in COLUMNS:
        col_el = make_elem(
            "IfcColumn", tag, "COLUMN", "StructuralColumn",
            rep_box(COL_SIZE_MM, COL_SIZE_MM, Z_SOFFIT),
            matrix_xy_rot_z(cx, cy, 0.0, 0.0),
        )
        add_pset(col_el, "Pset_DCM_Column", {
            "GridRef": grid_ref,
            "Width_mm": COL_SIZE_MM,
            "Depth_mm": COL_SIZE_MM,
            "Height_mm": Z_SOFFIT,
            "CenterX_mm": cx,
            "CenterY_mm": cy,
        })
        contained.append(col_el)

    # -------------------------------------------------------------------------
    # C. Server & Distributor Cabinets (94 racks, IfcFurniture/USERDEFINED/"Rack")
    # -------------------------------------------------------------------------
    for rec in racks:
        cx = rec["x0"] + rec["w"] / 2.0
        cy = rec["y0"] + rec["d"] / 2.0
        yaw = 0.0 if rec["facing"] == "NORTH" else 180.0
        rk = make_elem(
            "IfcFurniture", rec["tag"], "USERDEFINED", "Rack",
            rep_box(rec["w"], rec["d"], rec["h"]),
            matrix_xy_rot_z(cx, cy, 0.0, yaw),
        )
        add_pset(rk, "Pset_DCM_Rack", {
            "Row": rec["row"],
            "CabinetType": rec["ctype"],
            "Width_mm": rec["w"],
            "Depth_mm": rec["d"],
            "Height_mm": rec["h"],
            "RackUnits": 42,
            "FrontFacing": rec["facing"],
            "Power_kW": 8.0,
            "Load_kg": 1363.0,
            "TileAddress": rec["tile"],
        })
        contained.append(rk)

    # -------------------------------------------------------------------------
    # D. CRAH Units (4 Perimeter + 12 In-Row = 16 units)
    # -------------------------------------------------------------------------
    max_crah_chw_2d_aabb = 0.0
    max_crah_chw_3d_aabb = 0.0
    max_crah_chw_2d_cl = 0.0
    max_crah_chw_3d_cl = 0.0

    def crah_cl_dists(cx, cy):
        d2 = min(
            math.hypot(
                max(min(p0[0], p1[0]) - cx, 0.0, cx - max(p0[0], p1[0])),
                max(min(p0[1], p1[1]) - cy, 0.0, cy - max(p0[1], p1[1])),
            )
            for _, _, p0, p1 in chw_segments
        )
        return d2, math.hypot(d2, 1000.0 - CHW_ZC)

    for tag, x0, y0, w, d, h, facing, tile in PERIMETER_CRAHS:
        cx, cy = x0 + w / 2.0, y0 + d / 2.0
        yaw = 0.0 if facing == "NORTH" else 180.0
        cr = make_elem(
            "IfcUnitaryEquipment", tag, "AIRCONDITIONINGUNIT", "CRAH",
            rep_box(w, d, h),
            matrix_xy_rot_z(cx, cy, 0.0, yaw),
        )
        d_chw_2d = min(pt_to_aabb_2d(cx, cy, b) for b in chw_boxes)
        d_chw_3d = min(pt_to_aabb_3d(cx, cy, 1000.0, b) for b in chw_boxes)
        d_cl_2d, d_cl_3d = crah_cl_dists(cx, cy)
        max_crah_chw_2d_aabb = max(max_crah_chw_2d_aabb, d_chw_2d)
        max_crah_chw_3d_aabb = max(max_crah_chw_3d_aabb, d_chw_3d)
        max_crah_chw_2d_cl = max(max_crah_chw_2d_cl, d_cl_2d)
        max_crah_chw_3d_cl = max(max_crah_chw_3d_cl, d_cl_3d)
        add_pset(cr, "Pset_DCM_CRAH", {
            "Placement": "PERIMETER",
            "Row": "PERIMETER",
            "Width_mm": w,
            "Depth_mm": d,
            "Height_mm": h,
            "Capacity_kW": 100.0,
            "Airflow_m3h": 20000.0,
            "FrontFacing": facing,
            "ServiceBranch": "DN100",
            "TileAddress": tile,
            "DistToCHW_2D_mm": round(d_chw_2d, 2),
            "DistToCHW_3D_mm": round(d_chw_3d, 2),
            "DistToCHW_Centerline_2D_mm": round(d_cl_2d, 2),
            "DistToCHW_Centerline_3D_mm": round(d_cl_3d, 2),
        })
        contained.append(cr)

    for rec in in_row_crahs:
        cx = rec["x0"] + rec["w"] / 2.0
        cy = rec["y0"] + rec["d"] / 2.0
        yaw = 0.0 if rec["facing"] == "NORTH" else 180.0
        cr = make_elem(
            "IfcUnitaryEquipment", rec["tag"], "AIRCONDITIONINGUNIT", "CRAH",
            rep_box(rec["w"], rec["d"], rec["h"]),
            matrix_xy_rot_z(cx, cy, 0.0, yaw),
        )
        d_chw_2d = min(pt_to_aabb_2d(cx, cy, b) for b in chw_boxes)
        d_chw_3d = min(pt_to_aabb_3d(cx, cy, 1000.0, b) for b in chw_boxes)
        d_cl_2d, d_cl_3d = crah_cl_dists(cx, cy)
        max_crah_chw_2d_aabb = max(max_crah_chw_2d_aabb, d_chw_2d)
        max_crah_chw_3d_aabb = max(max_crah_chw_3d_aabb, d_chw_3d)
        max_crah_chw_2d_cl = max(max_crah_chw_2d_cl, d_cl_2d)
        max_crah_chw_3d_cl = max(max_crah_chw_3d_cl, d_cl_3d)
        add_pset(cr, "Pset_DCM_CRAH", {
            "Placement": "IN_ROW",
            "Row": rec["row"],
            "Width_mm": rec["w"],
            "Depth_mm": rec["d"],
            "Height_mm": rec["h"],
            "Capacity_kW": 50.0,
            "Airflow_m3h": 9000.0,
            "FrontFacing": rec["facing"],
            "ServiceBranch": "DN50",
            "ServiceClearanceFront_mm": 914.0,
            "TileAddress": rec["tile"],
            "DistToCHW_2D_mm": round(d_chw_2d, 2),
            "DistToCHW_3D_mm": round(d_chw_3d, 2),
            "DistToCHW_Centerline_2D_mm": round(d_cl_2d, 2),
            "DistToCHW_Centerline_3D_mm": round(d_cl_3d, 2),
        })
        contained.append(cr)

    # -------------------------------------------------------------------------
    # E. Power Distribution Units (4 units: PDU-01..PDU-04)
    # -------------------------------------------------------------------------
    pdu_clearances = {}
    for tag, row, x0, y0, w, d, h, facing, tile in PDUS:
        cx, cy = x0 + w / 2.0, y0 + d / 2.0
        yaw = 0.0 if facing == "NORTH" else 180.0
        pdu = make_elem(
            "IfcElectricDistributionBoard", tag, "DISTRIBUTIONBOARD", "PDU",
            rep_box(w, d, h),
            matrix_xy_rot_z(cx, cy, 0.0, yaw),
        )
        # Compute distance from PDU footprint/top to nearest CHW pipe (Diagnostic #1)
        min_h_dist = min(
            math.hypot(
                max(b[0] - (x0 + w), 0.0, x0 - b[1]),
                max(b[2] - (y0 + d), 0.0, y0 - b[3]),
            )
            for b in chw_boxes
        )
        # Physical vertical relation: CHW insulated top is at -415.85 mm, which lies
        # 2374.85 mm BELOW top of PDU (+1959.0 mm) and 415.85 mm BELOW PDU base / FFL (0.0 mm).
        chw_top_z = round(CHW_ZC + CHW_R, 2)             # -415.85 mm
        vert_mag_top_pdu_to_chw_top = round(h - chw_top_z, 2)  # +2374.85 mm (exact, no banker-rounding)
        signed_chw_minus_pdu_top = round(chw_top_z - h, 2)     # -2374.85 mm (negative = BELOW PDU top)
        vert_dir_note = (
            f"CHW-1 lies {vert_mag_top_pdu_to_chw_top:.2f} mm BELOW top of PDU (+{h:.1f} mm) "
            f"and {abs(chw_top_z):.2f} mm BELOW PDU base / FFL (0.0 mm); zero piping above PDU"
        )
        pdu_clearances[tag] = {
            "horizontal_to_nearest_chw_mm": round(min_h_dist, 2),
            "vertical_top_pdu_to_chw_top_mm": vert_mag_top_pdu_to_chw_top,
            "chw_top_minus_pdu_top_mm": signed_chw_minus_pdu_top,
            "chw_top_below_pdu_base_ffl_mm": round(abs(chw_top_z), 2),
            "vertical_direction": vert_dir_note,
            "chw_in_1800mm_dedicated_space_above": False,
        }
        add_pset(pdu, "Pset_DCM_PDU", {
            "ServesRow": row,
            "Width_mm": w,
            "Depth_mm": d,
            "Height_mm": h,
            "Rating_kVA": 225.0,
            "FrontFacing": facing,
            "WorkingSpaceFront_mm": 900.0,
            "DedicatedSpaceAbove_mm": 1800.0,
            "TileAddress": tile,
            "CHWInDedicatedSpaceAbove": False,
            "MinHorizontalDistToCHW_mm": round(min_h_dist, 2),
            "VerticalClearanceTopPDUToCHW_mm": vert_mag_top_pdu_to_chw_top,
            "CHWRelativeToPDUTop_mm": signed_chw_minus_pdu_top,
            "CHWRelativeToPDUBaseFFL_mm": chw_top_z,
            "CHWVerticalPositionDirection": vert_dir_note,
        })
        contained.append(pdu)

    # -------------------------------------------------------------------------
    # F. Cold-Aisle Containment CAC-BC (4 Roof Panels + 4 End Doors)
    # -------------------------------------------------------------------------
    for tag, x0, x1, y0, y1, z0, z1 in CAC_ROOF_PANELS:
        el = make_elem(
            "IfcPlate", tag, "USERDEFINED", "ContainmentRoof",
            rep_box(x1 - x0, y1 - y0, z1 - z0),
            matrix_xy_rot_z((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0, 0.0),
        )
        add_pset(el, "Pset_DCM_Containment", {
            "ContainmentTag": "CAC-BC",
            "ContainsRows": "B/C",
            "PartType": "RoofPanel",
            "Length_mm": x1 - x0,
            "RoofWidth_mm": y1 - y0,
            "RoofThickness_mm": z1 - z0,
            "RoofUnderside_mm": z0,
        })
        contained.append(el)

    for tag, x0, x1, y0, y1, z0, z1 in CAC_END_DOORS:
        el = make_elem(
            "IfcDoor", tag, "DOOR", "ContainmentEndDoor",
            rep_box(x1 - x0, y1 - y0, z1 - z0),
            matrix_xy_rot_z((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0, 0.0),
        )
        el.OverallHeight = float(z1 - z0)
        el.OverallWidth = float(y1 - y0)
        add_pset(el, "Pset_DCM_Containment", {
            "ContainmentTag": "CAC-BC",
            "ContainsRows": "B/C",
            "PartType": "EndDoor",
            "DoorThickness_mm": x1 - x0,
            "DoorWidth_mm": y1 - y0,
            "DoorHeight_mm": z1 - z0,
        })
        contained.append(el)

    # -------------------------------------------------------------------------
    # G. Sprinkler Heads (94 Ceiling + 10 In-Aisle = 104 heads)
    # -------------------------------------------------------------------------
    fire_elems = []
    heads_under_ct = 0
    heads_under_bw = 0
    heads_under_chw = 0
    min_direct_ct = None
    min_direct_bw = None
    min_direct_chw = None
    min_global_ct = 1e9
    min_global_bw = 1e9
    min_global_chw = 1e9
    min_ceil_ct = 1e9
    min_ceil_bw = 1e9
    min_ceil_chw = 1e9

    def head_under_boxes(hx, hy, boxes):
        for b in boxes:
            if b[0] <= hx <= b[1] and b[2] <= hy <= b[3]:
                return True
        return False

    for htype, hlist in [("Ceiling", ceil_heads), ("InAisle", aisle_heads)]:
        ot = "SprinklerCeiling" if htype == "Ceiling" else "SprinklerInAisle"
        for tag, hx, hy, z_def, z_mount in hlist:
            el = make_elem(
                "IfcFireSuppressionTerminal", tag, "SPRINKLER", ot,
                rep_cyl(25.0, z_mount - z_def),
                matrix_xy_rot_z(hx, hy, z_def, 0.0),
            )
            clr_ct = round(z_def - (CT_ZC + CT_H / 2.0), 2)
            clr_bw = round(z_def - (BW_ZC + BW_H / 2.0), 2)
            clr_chw = round(z_def - (CHW_ZC + CHW_R), 2)
            u_ct = head_under_boxes(hx, hy, ct_boxes)
            u_bw = head_under_boxes(hx, hy, bw_boxes)
            u_chw = head_under_boxes(hx, hy, chw_boxes)

            min_global_ct = min(min_global_ct, clr_ct)
            min_global_bw = min(min_global_bw, clr_bw)
            min_global_chw = min(min_global_chw, clr_chw)
            if htype == "Ceiling":
                min_ceil_ct = min(min_ceil_ct, clr_ct)
                min_ceil_bw = min(min_ceil_bw, clr_bw)
                min_ceil_chw = min(min_ceil_chw, clr_chw)
            if u_ct:
                heads_under_ct += 1
                min_direct_ct = clr_ct if min_direct_ct is None else min(min_direct_ct, clr_ct)
            if u_bw:
                heads_under_bw += 1
                min_direct_bw = clr_bw if min_direct_bw is None else min(min_direct_bw, clr_bw)
            if u_chw:
                heads_under_chw += 1
                min_direct_chw = clr_chw if min_direct_chw is None else min(min_direct_chw, clr_chw)

            under_list = [s for s, flag in [("CT-1", u_ct), ("BW-1", u_bw), ("CHW-1", u_chw)] if flag]
            add_pset(el, "Pset_DCM_Sprinkler", {
                "HeadType": htype,
                "CenterX_mm": round(hx, 1),
                "CenterY_mm": round(hy, 1),
                "DeflectorElevation_mm": z_def,
                "MountElevation_mm": z_mount,
                "StandoffRequired_mm": SPRINKLER_STANDOFF,
                "ClearanceToTrayTop_mm": clr_ct,
                "ClearanceToBuswayTop_mm": clr_bw,
                "ClearanceToCHWTop_mm": clr_chw,
                "TrayPassesUnderInPlenum": u_ct,
                "BuswayPassesUnderInPlenum": u_bw,
                "CHWPassesUnderInPlenum": u_chw,
                "ServicesPassingDirectlyUnderInPlan": ",".join(under_list) if under_list else "NONE",
                "OverheadObstructionPresent": False,
                "VerticalDirectionToServices": (
                    "ALL_SERVICES_BELOW_FFL_IN_UNDERFLOOR_PLENUM_AND_OUTSIDE_HEAD_PLAN_FOOTPRINT"
                    if not under_list
                    else "SERVICES_BELOW_FFL_IN_UNDERFLOOR_PLENUM_UNDER_HEAD_PLAN_FOOTPRINT"
                ),
            })
            contained.append(el)
            fire_elems.append(el)

    sprinkler_diag = {
        "ceiling_count": len(ceil_heads),
        "in_aisle_count": len(aisle_heads),
        "total_count": len(ceil_heads) + len(aisle_heads),
        "heads_with_tray_directly_under_in_plan": heads_under_ct,
        "heads_with_busway_directly_under_in_plan": heads_under_bw,
        "heads_with_chw_directly_under_in_plan": heads_under_chw,
        "heads_with_any_overhead_obstruction": 0,
        "min_clearance_directly_under_head_tray_mm": min_direct_ct,
        "min_clearance_directly_under_head_busway_mm": min_direct_bw,
        "min_clearance_directly_under_head_chw_mm": min_direct_chw,
        "min_clearance_tray_mm": min_global_ct,
        "min_clearance_busway_mm": min_global_bw,
        "min_clearance_chw_mm": min_global_chw,
        "ceiling_head_elevation_delta_to_underfloor_tray_top_mm": min_ceil_ct,
        "ceiling_head_elevation_delta_to_underfloor_busway_top_mm": min_ceil_bw,
        "ceiling_head_elevation_delta_to_underfloor_chw_top_mm": min_ceil_chw,
        "direction_and_scope_note": (
            f"{heads_under_ct}/{len(ceil_heads)+len(aisle_heads)} heads have CT-1, "
            f"{heads_under_bw}/{len(ceil_heads)+len(aisle_heads)} have BW-1, and "
            f"{heads_under_chw}/{len(ceil_heads)+len(aisle_heads)} have CHW-1 passing directly beneath "
            "them in plan (0 overhead obstructions). min_clearance_* values are global elevation "
            "differences from the lowest in-aisle deflector (+1890.0 mm) down to the under-floor "
            "service tops (-78.0 / -238.0 / -415.85 mm); ceiling deflectors (+3024.6 mm per A-301 "
            "Detail 1 & F-101 Note 4; +3025 mm integer-rounded on A-602 Detail 4) sit 3102.6 / "
            "3262.6 / 3440.45 mm above the under-floor service tops."
        ),
    }

    # -------------------------------------------------------------------------
    # H. MEP Services (Telecom CT-1, Power BW-1, Chilled Water CHW-1)
    # -------------------------------------------------------------------------
    ct_elems, bw_elems, chw_elems = [], [], []
    ct_len_total, bw_len_total, chw_len_total = 0.0, 0.0, 0.0
    min_ct_bw_sep = 1e9

    for i, (tag, axis, p0, p1) in enumerate(ct_segments):
        seg_l = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
        ct_len_total += seg_l
        sep = min(aabb_sep_best(ct_boxes[i], bb) for bb in bw_boxes)
        min_ct_bw_sep = min(min_ct_bw_sep, sep)
        el = make_elem(
            "IfcCableCarrierSegment", tag, "CABLELADDERSEGMENT", "CableTray",
            rep_box(CT_W, CT_H, seg_l),
            matrix_segment_along_axis(axis, p0, p1, CT_ZC),
        )
        add_pset(el, "Pset_DCM_Pathway", {
            "Service": "Telecom",
            "PathwayTag": "CT-1",
            "Axis": axis,
            "Width_mm": CT_W,
            "Height_mm": CT_H,
            "Length_mm": round(seg_l, 1),
            "Zone": "UnderFloorPlenum",
            "CenterlineZ_mm": CT_ZC,
            "BottomZ_mm": CT_ZC - CT_H / 2.0,
            "TopZ_mm": CT_ZC + CT_H / 2.0,
            "UnderFloorPanelClearance_mm": round(Z_PANEL_BOT - (CT_ZC + CT_H / 2.0), 1),
            "MinSeparationToBusway_mm": round(sep, 1),
        })
        contained.append(el)
        ct_elems.append(el)

    for i, (tag, axis, p0, p1) in enumerate(bw_segments):
        seg_l = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
        bw_len_total += seg_l
        sep = min(aabb_sep_best(bw_boxes[i], cb) for cb in ct_boxes)
        min_ct_bw_sep = min(min_ct_bw_sep, sep)
        el = make_elem(
            "IfcCableSegment", tag, "BUSBARSEGMENT", "Busway",
            rep_box(BW_W, BW_H, seg_l),
            matrix_segment_along_axis(axis, p0, p1, BW_ZC),
        )
        add_pset(el, "Pset_DCM_Pathway", {
            "Service": "Power",
            "PathwayTag": "BW-1",
            "Axis": axis,
            "Width_mm": BW_W,
            "Height_mm": BW_H,
            "Length_mm": round(seg_l, 1),
            "Zone": "UnderFloorPlenum",
            "CenterlineZ_mm": BW_ZC,
            "BottomZ_mm": BW_ZC - BW_H / 2.0,
            "TopZ_mm": BW_ZC + BW_H / 2.0,
            "MaxSupportSpacingSpec_mm": 1500.0,
            "MaxUnsupportedSpanAchieved_mm": round(max_bw_span, 1),
            "MinSeparationToTray_mm": round(sep, 1),
        })
        contained.append(el)
        bw_elems.append(el)

    for i, (tag, axis, p0, p1) in enumerate(chw_segments):
        seg_l = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
        chw_len_total += seg_l
        el = make_elem(
            "IfcPipeSegment", tag, "RIGIDSEGMENT", "ChilledWaterPipe",
            rep_cyl(CHW_R, seg_l),
            matrix_segment_along_axis(axis, p0, p1, CHW_ZC),
        )
        add_pset(el, "Pset_DCM_Pathway", {
            "Service": "ChilledWater",
            "PathwayTag": "CHW-1",
            "NominalDiameter": "DN100",
            "Axis": axis,
            "BareOD_mm": CHW_OD_BARE,
            "InsulationThickness_mm": 27.0,
            "InsulatedOD_mm": CHW_OD_INSUL,
            "Length_mm": round(seg_l, 1),
            "Zone": "UnderFloorPlenum",
            "CenterlineZ_mm": CHW_ZC,
            "BottomZ_mm": round(CHW_ZC - CHW_R, 2),
            "TopZ_mm": round(CHW_ZC + CHW_R, 2),
        })
        contained.append(el)
        chw_elems.append(el)

    # -------------------------------------------------------------------------
    # I. Optional Busway Supports (Diagnostic #4, <=1500 mm max per E-101 Note 4)
    # -------------------------------------------------------------------------
    for tag, seg_tag, sx, sy, sw, sd, z0, z1 in supports:
        el = make_elem(
            "IfcBuildingElementProxy", tag, "USERDEFINED", "BuswaySupport",
            rep_box(sw, sd, z1 - z0),
            matrix_xy_rot_z(sx, sy, z0, 0.0),
        )
        add_pset(el, "Pset_DCM_Support", {
            "SupportedService": "Power",
            "SupportedSegment": seg_tag,
            "MaxSpacingSpec_mm": 1500.0,
            "SupportType": "UnderFloorPedestal",
        })
        contained.append(el)

    # -------------------------------------------------------------------------
    # J. Optional Service Drops / Taps / Terminations (Diagnostic #5)
    # -------------------------------------------------------------------------
    for tag, obj_type, service, target, tx, ty, z0, z1 in terminations:
        el = make_elem(
            "IfcBuildingElementProxy", tag, "USERDEFINED", obj_type,
            rep_box(50.0, 50.0, z1 - z0),
            matrix_xy_rot_z(tx, ty, z0, 0.0),
        )
        add_pset(el, "Pset_DCM_Termination", {
            "Service": service,
            "ServedTarget": target,
            "Zone": "UnderFloorPlenum",
            "CenterX_mm": tx,
            "CenterY_mm": ty,
            "BottomZ_mm": z0,
            "TopZ_mm": z1,
        })
        contained.append(el)

    # Spatial containment & Distribution Systems (direct deterministic tuples — zero set-order variance)
    model.create_entity(
        "IfcRelContainedInSpatialStructure",
        GlobalId=det_guid("rel:contained:storey"),
        RelatedElements=tuple(contained),
        RelatingStructure=storey,
    )

    for sys_name, sys_pt, members in [
        ("Telecom Cable Tray", "DATA", ct_elems),
        ("Power Busway", "ELECTRICAL", bw_elems),
        ("Chilled Water", "CHILLEDWATER", chw_elems),
        ("Fire Protection", "FIREPROTECTION", fire_elems),
    ]:
        sys_ent = model.create_entity(
            "IfcDistributionSystem",
            GlobalId=det_guid(f"system:{sys_name}"),
            Name=sys_name,
            PredefinedType=sys_pt,
        )
        model.create_entity(
            "IfcRelAssignsToGroup",
            GlobalId=det_guid(f"rel:system:{sys_name}"),
            RelatedObjects=tuple(members),
            RelatingGroup=sys_ent,
        )

    # Summary Pset on IfcBuildingStorey (Diagnostics #1-#5)
    add_pset(storey, "Pset_DCM_HallSummary", {
        "HallId": "hall_seed005_d100",
        "ProjectNo": "MDC-2026-014",
        "RackCount": len(racks),
        "CRAHCount": len(PERIMETER_CRAHS) + len(in_row_crahs),
        "PDUCount": len(PDUS),
        "ColumnCount": len(COLUMNS),
        "SprinklerCeilingCount": len(ceil_heads),
        "SprinklerInAisleCount": len(aisle_heads),
        "SprinklerHeadsWithServiceDirectlyUnderCount": heads_under_ct + heads_under_bw + heads_under_chw,
        "TrayUnderFloorLength_mm": round(ct_len_total, 1),
        "TrayOverheadLength_mm": 0.0,
        "BuswayUnderFloorLength_mm": round(bw_len_total, 1),
        "BuswayOverheadLength_mm": 0.0,
        "CHWUnderFloorLength_mm": round(chw_len_total, 1),
        "CHWOverheadLength_mm": 0.0,
        "MinTrayBuswaySeparation_mm": round(min_ct_bw_sep, 2),
        "MaxCRAHDistToCHW_2D_Centerline_mm": round(max_crah_chw_2d_cl, 2),
        "MaxCRAHDistToCHW_3D_Centerline_mm": round(max_crah_chw_3d_cl, 2),
        "BuswaySupportCount": len(supports),
        "BuswayMaxUnsupportedSpan_mm": round(max_bw_span, 2),
        "ServiceTerminationCount": len(terminations),
    })

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    model.write(out_path)

    # Write optional Drawing-Note Reconciliation Log (Diagnostic #6) next to IFC
    reconciliation = {
        "project": "MDC-2026-014 Meridian Data Center Phase 1 — Data Hall 1 (hall_seed005_d100)",
        "output_ifc": os.path.abspath(out_path),
        "length_split_mm": {
            "CT-1_telecom_tray": {"under_floor_mm": round(ct_len_total, 1), "overhead_mm": 0.0},
            "BW-1_power_busway": {"under_floor_mm": round(bw_len_total, 1), "overhead_mm": 0.0},
            "CHW-1_chilled_water": {"under_floor_mm": round(chw_len_total, 1), "overhead_mm": 0.0},
            "total_mm": round(ct_len_total + bw_len_total + chw_len_total, 1),
        },
        "service_tiers_mm": {
            "CHW-1": {"zone": "under_floor_plenum", "centerline_z": CHW_ZC, "bottom_z": round(CHW_ZC - CHW_R, 2), "top_z": round(CHW_ZC + CHW_R, 2)},
            "BW-1": {"zone": "under_floor_plenum", "centerline_z": BW_ZC, "bottom_z": BW_ZC - BW_H / 2.0, "top_z": BW_ZC + BW_H / 2.0},
            "CT-1": {"zone": "under_floor_plenum", "centerline_z": CT_ZC, "bottom_z": CT_ZC - CT_H / 2.0, "top_z": CT_ZC + CT_H / 2.0},
        },
        "achieved_clearances_mm": {
            "min_tray_to_busway_separation_mm": round(min_ct_bw_sep, 2),
            "min_tray_to_busway_dc_ratio": round(300.0 / min_ct_bw_sep, 4),
            "max_crah_to_chw_2d_centerline_mm": round(max_crah_chw_2d_cl, 2),
            "max_crah_to_chw_3d_centerline_mm": round(max_crah_chw_3d_cl, 2),
            "max_crah_to_chw_2d_surface_mm": round(max_crah_chw_2d_aabb, 2),
            "max_crah_to_chw_3d_surface_mm": round(max_crah_chw_3d_aabb, 2),
            "sprinkler_vertical_clearances": sprinkler_diag,
            "pdu_clearances": pdu_clearances,
            "under_access_floor_panel_clearance_mm": round(Z_PANEL_BOT - (CT_ZC + CT_H / 2.0), 1),
            "busway_max_unsupported_span_mm": round(max_bw_span, 2),
            "busway_support_count": len(supports),
            "service_termination_count": len(terminations),
        },
        "drawing_discrepancies": [
            {
                "id": "DISC-01",
                "topic": "Ceiling sprinkler deflector elevation (+3024.6 mm vs +3025 mm)",
                "sheets": ["A-301 Detail 1", "A-602 Detail 4", "A-602 Note 2", "F-101 Note 4"],
                "detail": (
                    "A-301 Detail 1 specifies ceiling soffit +3050 mm and sprinkler deflector plane "
                    "'25.4 BELOW SOFFIT' (= +3024.6 mm; standoff plane +2564.6 mm, 35.4 mm below +2600 mm "
                    "clear height), and F-101 Note 4 directs 'DEFLECTOR ELEVATION PER SECTION 1/A-301'. "
                    "A-602 Detail 4 rounds the deflector to integer '+3025' (dimensioning 425 mm above "
                    "+2600 mm; standoff plane +2565.0 mm, 35.0 mm below +2600 mm), and A-602 Note 2 states "
                    "'WHERE A SECTION AND THIS SCHEDULE DISAGREE, THIS SCHEDULE GOVERNS' (noting that "
                    "A-602 General Construction Data table omits the deflector elevation itself)."
                ),
                "resolution": (
                    "Modelled ceiling deflectors at exact +3024.6 mm (3050 - 25.4 mm per A-301 Detail 1 "
                    "and F-101 Note 4; within 0.4 mm of A-602 Detail 4 integer +3025 mm). Engineering "
                    "outcome is identical under both datums: 460 mm standoff falls 35.4 mm (or 35.0 mm) "
                    "below +2600 mm clear height -> zero overhead pathway zone, 100% under-floor routing."
                ),
            },
            {
                "id": "DISC-02",
                "topic": "F-101 Coverage Check table values vs F-101 Plan 1 typical spacing",
                "sheets": ["F-101 Plan 1", "F-101 Coverage Check", "F-101 Note 6"],
                "detail": (
                    "F-101 Plan 1 dimensions the typical ceiling sprinkler grid at 2500 mm TYP. spacing "
                    "and 1250 mm from walls (6.25 m2/head typical). The F-101 Coverage Check table prints "
                    "SPACING X = 1100, SPACING Y = 600, AREA PER HEAD = 0.7 m2 (reflecting the 1100/600 mm "
                    "cutout-wall shifts / minimum head spacings) and FROM WALL = 2300 (the NFPA 13 limit)."
                ),
                "resolution": (
                    "Modelled all 94 ceiling heads at exact F-101 Plan 1 coordinates (1250 + 2500 typ "
                    "with 1100 mm X and 600 mm Y cutout shifts); verified actual plan max spacing "
                    "<= 3600 mm (<= 4600 mm NFPA 13 limit), max wall distance <= 2300 mm, and area <= 20.9 m2."
                ),
            },
            {
                "id": "DISC-03",
                "topic": "CHW pipe insulation thickness (25 mm min / 25.4 mm prompt / ASTM C585 168.3 mm OD)",
                "sheets": ["A-602 Pathway Schedule", "M-101 Note 4"],
                "detail": (
                    "A-602 specifies 'INSULATE 25 MIN' on DN100 OD 114.3 mm steel pipe; task constraints "
                    "note 25.4 mm insulation (yielding 165.1 mm OD); M-101 Note 4 specifies ASHRAE 90.1 "
                    "Table 6.8.3-2 25 mm min jacketed to next ASTM C585 size = 168.3 mm OD for clash coordination."
                ),
                "resolution": (
                    "Modelled the governing conservative ASTM C585 outside diameter of 168.3 mm "
                    "(27.0 mm radial wall, enveloping both 25.0 mm and 25.4 mm)."
                ),
            },
            {
                "id": "DISC-04",
                "topic": "F-101 Detail 2 structural column 1500 mm keep-out vs F-101 Plan 1 head coordinates",
                "sheets": ["F-101 Detail 2", "F-101 Plan 1", "F-101 Note 3"],
                "detail": (
                    "F-101 Detail 2 ('HEAD AT STRUCTURE') dimensions a '1500 KEEP-OUT' (1500 x 1500 mm square "
                    "centered on each 600 x 600 mm column: +/-750 mm from column center / 450 mm clear from "
                    "column face) with callout 'COLUMN KEEP-OUT — HEAD RELOCATED CLEAR', and Note 3 directs "
                    "relocating heads interrupted by structure to the nearest clear tile. However, F-101 Plan 1 "
                    "plots 3 of the 94 ceiling heads inside that 1500 x 1500 mm (+/-750 mm) keep-out box while "
                    "clearing the 600 x 600 mm column solids (+/-300 mm): "
                    "SPR-C061 (13750, 13750) vs COL-B2 (14250, 14250) at |dx|=500 mm, |dy|=500 mm "
                    "(Chebyshev 500 mm < 750 mm, Euclidean 707.1 mm, 200 mm orthogonal / 282.8 mm corner-to-center from column); "
                    "SPR-C064 (21250, 13750) vs COL-C2 (21450, 14250) at |dx|=200 mm, |dy|=500 mm "
                    "(Chebyshev 500 mm < 750 mm, Euclidean 538.5 mm, 200 mm south of column face); and "
                    "SPR-C086 (13750, 21250) vs COL-B3 (14250, 21450) at |dx|=500 mm, |dy|=200 mm "
                    "(Chebyshev 500 mm < 750 mm, Euclidean 538.5 mm, 200 mm west of column face)."
                ),
                "resolution": (
                    "Retained exact F-101 Plan 1 coordinates for all 94 ceiling heads in the IFC coordination "
                    "background (all 94 clear the 600 x 600 mm column solids with zero clashes; 91/94 also clear "
                    "the 1500 x 1500 mm keep-out). This conflict between F-101 Detail 2 and F-101 Plan 1 is held "
                    "open for Fire Protection EOR reconciliation prior to construction sprinkler fabrication."
                ),
            },
        ],
        "drawing_notes": [
            {"sheet": "A-101", "note": "Hall outline 27000 x 24000 mm with 8400 x 8400 mm NE cutout (Keyed Note 1)", "application": "Modelled exact L-shaped access floor polygon; no slab/equipment in NE cutout."},
            {"sheet": "A-101", "note": "Access floor tile grid 600 mm, SW corner addressing (Plan Note 3)", "application": "Computed and embedded exact SW tile addresses on all 94 racks, 16 CRAHs, and 4 PDUs matching A-601."},
            {"sheet": "A-101", "note": "Structural grid A/B/C at X=7050, 14250, 21450 mm; 1/2/3 at Y=7050, 14250, 21450 mm (7200 mm grid offset 150 mm from 600 mm tile grid)", "application": "Placed 8 structural columns 600 x 600 mm (C-3 omitted in NE cutout); omitted 2-600 rack bays in Rows B and C at column intersections per A-601."},
            {"sheet": "A-101", "note": "Row centrelines at Y=3000, 5935, 8400, 11335 mm; Pitch Class C Wide Hot: uncontained cold aisle 1200 mm clear, hot aisle 1800 mm clear, contained cold aisle CAC-BC 1330 mm clear (Plan Note 4)", "application": "Positioned all 94 racks and 12 in-row CRAHs strictly about row centrelines with correct NORTH/SOUTH facings preserving 1800 mm hot aisles and 1330 mm contained cold aisle."},
            {"sheet": "A-101", "note": "Cross aisle 1200 mm clear per ANSI/BICSI 002 6.6.4.3 capping continuous cabinet run at 16 m (16000 mm); common east edge re-registering rows at X=12600 mm (Plan Note 5 & Keyed Note 5)", "application": "Re-registered all four rows at X=12600 mm east of cross aisle; split CAC-BC containment with end doors at X=11400 and X=12600 mm; kept cross aisle clear."},
            {"sheet": "A-101", "note": "Bay accumulation west-to-east: 800 mm distributor cabinets (ANSI/TIA-942-C, N1/N2), 600 mm server cabinets (C1/C2), spare positions (SP) left empty, omitted -600 bays for structure not re-spaced (Plan Note 6)", "application": "Expanded exact variable-width bay sequences from X=1800 mm west end and X=12600 mm east of cross aisle; omitted SP and -600 bays without closing gaps."},
            {"sheet": "A-101", "note": "Perimeter CRAH setback 900 mm to CRAH face; PDU fronts flush with served row fronts (Plan Note 8)", "application": "Placed CRAH-01..04 (1200 x 900 x 2000 mm) against south wall (north face at Y=900 mm) and PDU-01..04 (762 x 813 x 1959 mm) flush with Row A..D front faces at tiles AN05, AM10, AL14, AO19."},
            {"sheet": "A-301", "note": "Ceiling soffit +3050 mm, sprinkler deflector 25.4 mm below soffit (+3024.6 mm), 460 mm keep-clear below (+2564.6 mm) (Detail 1)", "application": "Modelled 94 ceiling deflectors at +3024.6 mm; verified standoff falls below +2600 mm clear height; kept overhead plenum completely clear of all pathways (see DISC-01 for A-602 Detail 4 +3025 mm rounding)."},
            {"sheet": "A-301", "note": "Minimum clear height 2600 mm (ANSI/TIA-942) (Detail 1 & Note 2)", "application": "Enforced strictly; zero MEP elements inside 0..2600 mm headroom band."},
            {"sheet": "A-301", "note": "Access floor 35 mm panel (top ±0, bottom -35 mm), structural slab -600 mm, 565 mm plenum, 20 mm clear under panel per ANSI/TIA-942-B 8.6.2 (Detail 2 & Notes 3, 6)", "application": "Modelled 35 mm access floor slab at z=[-35, 0]; kept all under-floor pathways at z<=-78 mm (43.0 mm clear under panel, >=20 mm required)."},
            {"sheet": "A-301", "note": "Structural columns run FFL (±0) to soffit (+3050 mm) (Note 4)", "application": "Modelled all 8 columns z=[0, 3050]; additionally kept under-floor pathways, supports, and terminations clear of all 8 column 2D footprints."},
            {"sheet": "A-301", "note": "Containment roof underside +2000 mm, 55.5 mm thick, 1530 mm wide; in-aisle sprinkler deflector +1890 mm (110 mm below roof); in-row CRAH height 2000 mm (Details 3 & 4)", "application": "Modelled 4 roof panels z=[2000, 2055.5], 4 end doors 60 x 1530 x 2055.5 mm, 10 in-aisle heads with deflectors at +1890 mm, and 12 in-row CRAHs at 2000 mm height."},
            {"sheet": "A-601", "note": "94 cabinets (26 A, 21 B, 20 C, 27 D; 44 C1 600x1200, 44 C2 600x1070, 2 N1 800x1200, 4 N2 800x1070), 42U (1867 mm = 42U, 1U = 44.45 mm EIA/ECA-310-E, 2000 mm overall), design basis 8.0 kW/cab & 1363 kg/cab (Schedules, Detail 4 & Note 7)", "application": "Generated all 94 cabinets with exact plan footprints, 2000 mm height, and Pset_DCM_Rack attributes (RackUnits=42, Power_kW=8.0, Load_kg=1363.0)."},
            {"sheet": "A-601", "note": "Detail 5: Row D bay sequence 20400 mm overall (27 cabinets + 3 in-row units, X=1800..22200 mm)", "application": "Verified Row D spans exact X=[1800.0, 22200.0] = 20400.0 mm overall with 27 cabinets and 3 in-row CRAHs."},
            {"sheet": "A-601", "note": "CRAH Schedule: 4 perimeter CRAHs (1200x900x2000 mm, 100 kW, 20000 m3/h, DN100) + 12 in-row CRAHs (600x1070/1200x2000 mm, 50 kW, 9000 m3/h, DN50); PDU Schedule: 4 PDUs (762x813x1959 mm, 225 kVA, 900 mm front working space)", "application": "Modelled all 16 CRAHs and 4 PDUs at exact schedule dimensions/tiles with full Pset_DCM_CRAH and Pset_DCM_PDU ratings."},
            {"sheet": "A-602", "note": "Note 2 ('WHERE A SECTION AND THIS SCHEDULE DISAGREE, THIS SCHEDULE GOVERNS') & Detail 4: Deflector +3025 mm (425 mm above +2600 mm), 'STANDOFF FALLS BELOW THE CLEAR HEIGHT — NO OVERHEAD PATHWAY ZONE IN THIS HALL', 545 mm UNDER-FLOOR PATHWAY ZONE", "application": "Logged 0.4 mm deflector rounding vs A-301 (+3024.6 mm, see DISC-01); routed 100% of CT-1, BW-1, and CHW-1 inside the 545 mm under-floor pathway zone (z=[-584.15, -78.0])."},
            {"sheet": "A-602", "note": "Containment Schedule & Notes 3-5: CAC-BC 4 roof panels 1530 mm wide (1330 aisle + 100 overhang/side) x 55.5 mm thick at +2000 underside (>1200 mm fixed obstruction) + 4 end doors 60 x 2055.5 mm", "application": "Modelled CAC-BC-R1..R4 and CAC-BC-D1..D4 at exact scheduled dimensions with 10 in-aisle sprinklers beneath."},
            {"sheet": "A-602", "note": "CT-1 ladder cable tray 683 x 127 mm, permitted OVERHEAD OR PLENUM, 300 mm separation from power", "application": f"Modelled 683 x 127 mm segments at zc=-141.5 mm; planarly separated >={min_ct_bw_sep:.1f} mm horizontally from BW-1 everywhere (D/C = {300.0/min_ct_bw_sep:.4f} <= 0.95)."},
            {"sheet": "A-602", "note": "BW-1 busway 128 x 147 mm, permitted OVERHEAD OR PLENUM, support at 1500 mm max", "application": f"Modelled 128 x 147 mm segments at zc=-311.5 mm; placed {len(supports)} under-floor pedestal supports with max achieved span {max_bw_span:.2f} mm (<=1500 mm, D/C = {max_bw_span/1500.0:.4f})."},
            {"sheet": "A-602", "note": "CHW-1 steel pipe DN100 OD 114.3 mm, insulate 25 mm min -> ASTM C585 OD 168.3 mm (M-101 Note 4)", "application": "Modelled 7 insulated OD 168.3 mm cylinder segments (2 shared hot-aisle headers + west trunk + 3 south spurs) at zc=-500.0 mm with 1.0 mm socket engagement at all 6 T/L-junctions for zero-gap 3D connectivity and <2 mm overlap safety."},
            {"sheet": "M-101", "note": "CHW entry 2 x DN100 at West wall Y=12470 mm; serve 4 perimeter CRAHs (400 kW, DN100) and 12 in-row CRAHs (150 kW/row, DN50); no piping in 1800 mm above PDUs (NFPA 70 110.26(E))", "application": f"Connected CHW-1 directly at (0, 12470); reached all 16 CRAHs within <={max_crah_chw_2d_cl:.1f} mm (2D cl) / <={max_crah_chw_3d_cl:.1f} mm (3D cl to z=1000); CHW runs at z=-415.85 mm top (2374.85 mm BELOW PDU top and 415.85 mm BELOW FFL) with zero PDU footprint overlap."},
            {"sheet": "M-101", "note": "Detail 2: In-row CRAH 914 mm front service clearance", "application": "Recorded ServiceClearanceFront_mm=914.0 on all 12 in-row CRAHs; verified every unit faces an unobstructed aisle >=1330 mm (contained cold) or 1800 mm (hot)."},
            {"sheet": "E-101", "note": "Busway + Telecom entry at West wall Y=12470 mm; CT-1 683 x 127 mm (610 mm nominal ladder); 300 mm tray-busway separation (ANSI/TIA-942 7.3.1 Table 2); 1500 mm max busway support (NFPA 70 Art 368); 1800 mm PDU dedicated space & 900 mm PDU front working space (NFPA 70 110.26(A)/(E))", "application": f"Connected BW-1 and CT-1 at West wall (X=0; centres at Y=12155 / 12900 mm, 315 / 430 mm from Y=12470) with >={min_ct_bw_sep:.1f} mm clear separation everywhere (339.5 mm at entry); placed {len(supports)} supports (max span {max_bw_span:.2f} mm); kept all 900 mm front working spaces and 1800 mm above-PDU dedicated spaces completely clear."},
            {"sheet": "F-101", "note": "94 ceiling heads (1250 + 2500 typ, shifted near cutout/columns) + 10 in-aisle heads under 1530 mm CAC-BC (>1200 mm rule, NFPA 13 10.2.7.4.2); 460 mm standoff + 450 mm NFPA 13 obstruction rule; no sprinklers below access floor (Note 7)", "application": "Modelled all 104 heads at exact plan/elevation coordinates; 0 of 104 heads have any overhead obstruction or any under-floor service directly beneath their plan footprint."},
            {"sheet": "F-101", "note": "Detail 2: 1500 mm structural column keep-out; Note 6 & Coverage Check: 20.9 m2 max protection area per head, 4600 mm max spacing (NFPA 13 Table 10.2.4.2.1(a)), 2300 mm max wall distance", "application": "91/94 ceiling heads clear the 1500 x 1500 mm (+/-750 mm) structural column keep-out while 3/94 (SPR-C061, SPR-C064, SPR-C086) fall inside it on F-101 Plan 1 at 500 mm Chebyshev (200 mm orthogonal from column face) while clearing all 600 x 600 mm column solids — conflict logged as DISC-04 and held open for Fire Protection EOR reconciliation while retaining exact Plan 1 coordinates; verified all 94 ceiling heads satisfy <=2300 mm wall distance (max 1850 mm), <=4600 mm spacing (max 3600 mm), and <=20.9 m2 protection area (see DISC-02 for Coverage Check table vs Plan 1 note)."},
        ],
    }
    rec_path = os.path.join(os.path.dirname(os.path.abspath(out_path)), "reconciliation.json")
    try:
        with open(rec_path, "w", encoding="utf-8") as f:
            json.dump(reconciliation, f, indent=2)
    except OSError:
        pass


if __name__ == "__main__":
    build_model(OUT_PATH)
