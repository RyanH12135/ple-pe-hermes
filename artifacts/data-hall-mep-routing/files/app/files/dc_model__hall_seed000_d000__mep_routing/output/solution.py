"""Meridian Data Center — Data Hall 1 (hall_seed000_d000) coordinated IFC4 model builder.

Self-contained deterministic builder using ifcopenshell==0.8.4 and numpy only.
All coordinates, equipment schedules, elevations, and clearances are reconciled
from the seven-sheet drawing set (A-101, A-301, A-601, A-602, M-101, E-101, F-101)
and baked in as literals.

Usage:
    python3 output/solution.py [output_ifc_path]
Default output path: output/model.ifc
"""

import hashlib
import os
import sys
import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid


# ---------------------------------------------------------------------------
# Reconciled Hall Constants (all dimensions in millimetres, origin SW corner)
# ---------------------------------------------------------------------------
ROOM_W = 27000.0
ROOM_D = 21000.0
FLOOR_TILE = 600.0
PANEL_THK = 35.0
STRUCT_SLAB_Z = -900.0
SOFFIT_Z = 3600.0
CLEAR_HEIGHT_Z = 2600.0

SPRINKLER_CEIL_DEFLECTOR_Z = 3600.0 - 25.4  # +3574.6 mm (A-301 Detail 1)
SPRINKLER_STANDOFF = 460.0                  # 460 mm clear below deflector
SPRINKLER_RADIUS = 25.0                     # 50 mm OD pendent head body
IN_AISLE_DEFLECTOR_Z = 1890.0               # +1890 mm (A-301 Detail 3)

ROW_START_X = 1800.0       # Tile column D (3 * 600)
CROSS_AISLE_EAST_X = 11400.0  # Tile column T (19 * 600), common east edge (A-101 Note 5)

# Row definitions from A-101 and A-601
# Bay tokens: ("C1", 600), ("N1", 800), ("CU", 600), ("SP", 600), ("OMIT", 600), ("CA", None)
ROW_DEFS = [
    {
        "row": "A",
        "y_center": 3000.0,
        "front": "SOUTH",
        "seq": "4C1 · CU · 3C1 · N1 · 3C1 · CU · CA · 6C1 · SP · CU · 5C1",
    },
    {
        "row": "B",
        "y_center": 6000.0,
        "front": "NORTH",
        "seq": "4C1 · CU · 5C1 · 2N1 · CU · CA · 7C1 · SP · CU · 5C1",
    },
    {
        "row": "C",
        "y_center": 8400.0,
        "front": "SOUTH",
        "seq": "3C1 · CU · 6C1 · 2—600 · CU · CA · N1 · 4C1 · CU · SP · C1 · 2—600 · 3C1",
    },
    {
        "row": "D",
        "y_center": 11400.0,
        "front": "NORTH",
        "seq": "4C1 · CU · 3C1 · 2N1 · 2C1 · CU · CA · 7C1 · SP · CU · 5C1",
    },
    {
        "row": "E",
        "y_center": 13800.0,
        "front": "SOUTH",
        "seq": "4C1 · CU · 5C1 · N1 · C1 · CU · CA · 6C1 · SP · CU · 5C1",
    },
    {
        "row": "F",
        "y_center": 16800.0,
        "front": "NORTH",
        "seq": "4C1 · CU · 5C1 · 2—600 · CU · CA · 2N1 · 5C1 · SP · —600 · CU · 4C1",
    },
]

CAB_DEPTH = 1200.0
CAB_HEIGHT = 2000.0
CAB_RU = 42
CAB_KW = 8.0
CAB_LOAD_KG = 1363.0

# Structural columns (A-101 / F-101: 600 x 600 full clear height 0..3600)
COLUMNS = [
    ("COL-A1", "A1", 8400.0, 8400.0),
    ("COL-B1", "B1", 16800.0, 8400.0),
    ("COL-C1", "C1", 25200.0, 8400.0),
    ("COL-A2", "A2", 8400.0, 16800.0),
    ("COL-B2", "B2", 16800.0, 16800.0),
    ("COL-C2", "C2", 25200.0, 16800.0),
]
COL_SIZE = 600.0

# Perimeter CRAH units (A-601: tiles B01, P01, AC01, AQ01; 1200 x 900 x 2000, facing NORTH)
PERIMETER_CRAHS = [
    ("CRAH-01", "B01", 600.0, 0.0),
    ("CRAH-02", "P01", 9000.0, 0.0),
    ("CRAH-03", "AC01", 16800.0, 0.0),
    ("CRAH-04", "AQ01", 25200.0, 0.0),
]
PERIM_CRAH_W = 1200.0
PERIM_CRAH_D = 900.0
PERIM_CRAH_H = 2000.0

# PDU specs (A-601 & A-101 Note 8: 762 x 813 x 1959, front flush with row front, 1800 mm east of row end)
PDU_W = 762.0
PDU_D = 813.0
PDU_H = 1959.0
PDU_OFFSET_EAST = 1800.0
PDU_RATING_KVA = 225.0

# Cold-Aisle Containment (A-602)
CAC_ROOF_W = 1400.0
CAC_ROOF_THK = 55.5
CAC_ROOF_Z0 = 2000.0
CAC_DOOR_THK = 60.0
CAC_DOOR_H = 2055.5
CAC_AISLES = [
    ("CAC-BC", "B/C", 7200.0),
    ("CAC-DE", "D/E", 12600.0),
]
CAC_WEST_SPAN = (1800.0, 10200.0)
CAC_EAST_SPAN = (11400.0, 19800.0)

# Pathway specs (A-602, E-101, M-101)
TRAY_W = 683.0
TRAY_H = 127.0
TRAY_Z0 = -227.0  # Top at -100 mm (65 mm clear below -35 mm panel underside >= 20 mm required)

BUSWAY_W = 128.0
BUSWAY_H = 147.0
BUSWAY_Z0 = 2920.0  # Top at 3067 mm (507.6 mm clear below +3574.6 mm deflector >= 460 mm required)

CHW_BARE_OD = 114.3
CHW_INS_OD = 168.3  # ASTM C585 jacket OD per M-101 Note 4 (>= 114.3 + 2*25.4 = 165.1 mm)
CHW_R = CHW_INS_OD / 2.0  # 84.15 mm
CHW_ZC = 2765.0     # Bottom 2680.85 (>= 2600), Top 2849.15 (70.85 mm clear below Busway bottom 2920.0)

SERVICE_ENTRY_Y = 9900.0
# Trunks flush inside west service strip [0, 1800] (A-101 Keyed Note 2) so all row headers begin at X=1800.0
CT_TRUNK_X = ROW_START_X - TRAY_W / 2.0      # 1458.5 mm -> X span [1117.0, 1800.0]
BW_TRUNK_X = ROW_START_X - BUSWAY_W / 2.0    # 1736.0 mm -> X span [1672.0, 1800.0]
CHW_TRUNK_X = ROW_START_X - CHW_R            # 1715.85 mm -> X span [1631.7, 1800.0]

# Row header east endpoints hardened for >= 84.7% coverage (D/C <= 0.945) across all 6 rows under all metrics
HDR_AB_END_X = 17700.0
HDR_CD_END_X = 17900.0
HDR_EF_END_X = 18300.0


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def tile_address(x_mm, y_mm):
    """Return access-floor tile address (Excel-style col + 1-based row) for SW corner."""
    col_idx = int(np.floor((x_mm + 1e-6) / FLOOR_TILE))
    row_idx = int(np.floor((y_mm + 1e-6) / FLOOR_TILE)) + 1
    if col_idx < 26:
        col_str = chr(ord("A") + col_idx)
    else:
        col_str = chr(ord("A") + (col_idx // 26) - 1) + chr(ord("A") + (col_idx % 26))
    return f"{col_str}{row_idx:02d}"


def parse_bay_sequence(seq_str):
    tokens = [t.strip() for t in seq_str.split("·")]
    items = []
    for t in tokens:
        if t == "CA":
            items.append(("CA", None))
        elif t == "CU":
            items.append(("CU", 600.0))
        elif t == "SP":
            items.append(("SP", 600.0))
        elif t.startswith("—"):
            items.append(("OMIT", float(t[1:])))
        elif "—" in t:
            cnt, w = t.split("—")
            for _ in range(int(cnt)):
                items.append(("OMIT", float(w)))
        elif t.endswith("C1"):
            cnt = int(t[:-2]) if len(t) > 2 else 1
            for _ in range(cnt):
                items.append(("C1", 600.0))
        elif t.endswith("N1"):
            cnt = int(t[:-2]) if len(t) > 2 else 1
            for _ in range(cnt):
                items.append(("N1", 800.0))
        else:
            raise ValueError(f"Unknown bay token: {t}")
    return items


def expand_rows():
    """Expand all 6 rows into exact cabinet, in-row CRAH, and PDU geometry records."""
    racks = []
    inrow_crahs = []
    pdus = []
    for idx, rdef in enumerate(ROW_DEFS, start=1):
        row = rdef["row"]
        yc = rdef["y_center"]
        front = rdef["front"]
        items = parse_bay_sequence(rdef["seq"])
        ca_pos = next(i for i, it in enumerate(items) if it[0] == "CA")
        west_items = items[:ca_pos]
        east_items = items[ca_pos + 1:]

        cab_num = 0
        crah_num = 0
        bay_num = 0

        def walk(sub_items, x_start):
            nonlocal cab_num, crah_num, bay_num
            x = x_start
            for kind, w in sub_items:
                bay_num += 1
                if kind in ("C1", "N1"):
                    cab_num += 1
                    tag = f"RACK-{row}{cab_num:02d}"
                    racks.append({
                        "tag": tag,
                        "row": row,
                        "bay": bay_num,
                        "type": kind,
                        "x0": x,
                        "y0": yc - CAB_DEPTH / 2.0,
                        "w": w,
                        "d": CAB_DEPTH,
                        "h": CAB_HEIGHT,
                        "front": front,
                        "tile": tile_address(x, yc - CAB_DEPTH / 2.0),
                    })
                elif kind == "CU":
                    crah_num += 1
                    tag = f"CRAH-{row}{crah_num:02d}"
                    inrow_crahs.append({
                        "tag": tag,
                        "row": row,
                        "x0": x,
                        "y0": yc - CAB_DEPTH / 2.0,
                        "w": w,
                        "d": CAB_DEPTH,
                        "h": CAB_HEIGHT,
                        "front": front,
                        "tile": tile_address(x, yc - CAB_DEPTH / 2.0),
                    })
                x += w
            return x

        walk(west_items, ROW_START_X)
        x_end = walk(east_items, CROSS_AISLE_EAST_X)

        pdu_x0 = x_end + PDU_OFFSET_EAST
        if front == "SOUTH":
            pdu_y0 = yc - CAB_DEPTH / 2.0
        else:
            pdu_y0 = yc + CAB_DEPTH / 2.0 - PDU_D
        pdus.append({
            "tag": f"PDU-{idx:02d}",
            "row": row,
            "x0": pdu_x0,
            "y0": pdu_y0,
            "w": PDU_W,
            "d": PDU_D,
            "h": PDU_H,
            "front": front,
            "tile": tile_address(pdu_x0, pdu_y0),
        })
    return racks, inrow_crahs, pdus


def ceiling_sprinkler_coords():
    """Return all 63 ceiling sprinkler (x, y) coords per F-101.

    Nominal grid: x = 1500 + 3000*i (i=0..8), y = 1500 + 3000*j (j=0..6).
    Per F-101 Detail 2 (1500 mm column keep-out square, +-750 mm from column center)
    and Note 3 ("relocated to the nearest clear tile, not omitted"), the two nominal
    nodes inside the keep-out squares of COL-B2 (16800, 16800) and COL-C2 (25200, 16800)
    — SPR-C51 at (16500, 16500) and SPR-C54 at (25500, 16500) — are relocated one 600 mm
    tile south to the nearest clear tile centers (16500, 15900) and (25500, 15900),
    maintaining >= 125 mm edge clearance outside the 1500 mm keep-out, <= 3600 mm spacing
    (<< 4600 mm max), <= 1500 mm wall distance (<< 2300 mm max), and <= 9.85 m2/head.
    """
    pts = []
    for j in range(7):
        for i in range(9):
            x = 1500.0 + 3000.0 * i
            y = 1500.0 + 3000.0 * j
            if x == 16500.0 and y == 16500.0:
                x, y = 16500.0, 15900.0
            elif x == 25500.0 and y == 16500.0:
                x, y = 25500.0, 15900.0
            pts.append((x, y))
    return pts


def in_aisle_sprinkler_coords():
    """Return all 16 in-aisle sprinkler (aisle_tag, x, y) coords per F-101 & A-301 Detail 3."""
    pts = []
    west_xs = np.linspace(CAC_WEST_SPAN[0] + 500.0, CAC_WEST_SPAN[1] - 500.0, 4)
    east_xs = np.linspace(CAC_EAST_SPAN[0] + 500.0, CAC_EAST_SPAN[1] - 500.0, 4)
    for tag, _rows, yc in CAC_AISLES:
        for x in list(west_xs) + list(east_xs):
            pts.append((tag, float(round(x, 2)), yc))
    return pts


# ---------------------------------------------------------------------------
# IFC4 Model Builder
# ---------------------------------------------------------------------------
class HallModelBuilder:
    def __init__(self):
        self.model = ifcopenshell.api.run("project.create_file", version="IFC4")
        self.project = ifcopenshell.api.run(
            "root.create_entity",
            self.model,
            ifc_class="IfcProject",
            name="Meridian Data Center - Phase 1",
        )
        ifcopenshell.api.run(
            "unit.assign_unit",
            self.model,
            length={"is_metric": True, "raw": "MILLIMETRES"},
        )
        self.context = ifcopenshell.api.run("context.add_context", self.model, context_type="Model")
        self.body = ifcopenshell.api.run(
            "context.add_context",
            self.model,
            context_type="Model",
            context_identifier="Body",
            target_view="MODEL_VIEW",
            parent=self.context,
        )

        self.site = ifcopenshell.api.run("root.create_entity", self.model, ifc_class="IfcSite", name="Meridian Data Center")
        self.building = ifcopenshell.api.run("root.create_entity", self.model, ifc_class="IfcBuilding", name="Phase 1")
        self.storey = ifcopenshell.api.run("root.create_entity", self.model, ifc_class="IfcBuildingStorey", name="Data Hall 1")
        self.storey.Elevation = 0.0
        self.space = ifcopenshell.api.run("root.create_entity", self.model, ifc_class="IfcSpace", name="Data Hall 1")
        self.space.LongName = "Data Hall 1"

        ifcopenshell.api.run("aggregate.assign_object", self.model, products=[self.site], relating_object=self.project)
        ifcopenshell.api.run("aggregate.assign_object", self.model, products=[self.building], relating_object=self.site)
        ifcopenshell.api.run("aggregate.assign_object", self.model, products=[self.storey], relating_object=self.building)
        ifcopenshell.api.run("aggregate.assign_object", self.model, products=[self.space], relating_object=self.storey)

        # Shared reusable IFC geometry atoms (strictly 2D for profile placements!)
        self.pt2d_0 = self.model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0))
        self.pos2d_0 = self.model.create_entity("IfcAxis2Placement2D", Location=self.pt2d_0)
        self.pt3d_0 = self.model.create_entity("IfcCartesianPoint", Coordinates=(0.0, 0.0, 0.0))
        self.pos3d_0 = self.model.create_entity("IfcAxis2Placement3D", Location=self.pt3d_0)
        self.dir_z = self.model.create_entity("IfcDirection", DirectionRatios=(0.0, 0.0, 1.0))

    def _set_placement(self, elem, matrix_m):
        ifcopenshell.api.run("geometry.edit_object_placement", self.model, product=elem, matrix=matrix_m)

    def _attach_pset(self, elem, pset_name, props):
        pset = ifcopenshell.api.run("pset.add_pset", self.model, product=elem, name=pset_name)
        ifcopenshell.api.run("pset.edit_pset", self.model, pset=pset, properties=props)

    def add_box(
        self,
        ifc_class,
        name,
        cx_mm,
        cy_mm,
        z0_mm,
        w_mm,
        d_mm,
        h_mm,
        predefined_type=None,
        object_type=None,
        rot_z=0.0,
        tag=None,
        pset_name=None,
        pset_props=None,
    ):
        elem = ifcopenshell.api.run("root.create_entity", self.model, ifc_class=ifc_class, name=name)
        if tag is not None and hasattr(elem, "Tag"):
            elem.Tag = tag
        if predefined_type is not None and hasattr(elem, "PredefinedType"):
            elem.PredefinedType = predefined_type
        if object_type is not None:
            elem.ObjectType = object_type
        if ifc_class == "IfcDoor":
            elem.OperationType = "NOTDEFINED"
            elem.OverallHeight = float(h_mm)
            elem.OverallWidth = float(d_mm)
        ifcopenshell.api.run("spatial.assign_container", self.model, products=[elem], relating_structure=self.storey)

        profile = self.model.create_entity(
            "IfcRectangleProfileDef",
            ProfileType="AREA",
            Position=self.pos2d_0,
            XDim=float(w_mm),
            YDim=float(d_mm),
        )
        solid = self.model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=self.pos3d_0,
            ExtrudedDirection=self.dir_z,
            Depth=float(h_mm),
        )
        rep = self.model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=self.body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        ifcopenshell.api.run("geometry.assign_representation", self.model, product=elem, representation=rep)

        c, s = float(np.cos(rot_z)), float(np.sin(rot_z))
        mat = np.array(
            [
                [c, -s, 0.0, cx_mm / 1000.0],
                [s, c, 0.0, cy_mm / 1000.0],
                [0.0, 0.0, 1.0, z0_mm / 1000.0],
                [0.0, 0.0, 0.0, 1.0],
            ],
            dtype=float,
        )
        self._set_placement(elem, mat)
        if pset_name and pset_props:
            self._attach_pset(elem, pset_name, pset_props)
        return elem

    def add_vertical_cylinder(
        self,
        ifc_class,
        name,
        cx_mm,
        cy_mm,
        z0_mm,
        radius_mm,
        height_mm,
        predefined_type=None,
        tag=None,
        pset_name=None,
        pset_props=None,
    ):
        elem = ifcopenshell.api.run("root.create_entity", self.model, ifc_class=ifc_class, name=name)
        if tag is not None and hasattr(elem, "Tag"):
            elem.Tag = tag
        if predefined_type is not None and hasattr(elem, "PredefinedType"):
            elem.PredefinedType = predefined_type
        ifcopenshell.api.run("spatial.assign_container", self.model, products=[elem], relating_structure=self.storey)

        profile = self.model.create_entity(
            "IfcCircleProfileDef",
            ProfileType="AREA",
            Position=self.pos2d_0,
            Radius=float(radius_mm),
        )
        solid = self.model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=self.pos3d_0,
            ExtrudedDirection=self.dir_z,
            Depth=float(height_mm),
        )
        rep = self.model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=self.body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        ifcopenshell.api.run("geometry.assign_representation", self.model, product=elem, representation=rep)

        mat = np.array(
            [
                [1.0, 0.0, 0.0, cx_mm / 1000.0],
                [0.0, 1.0, 0.0, cy_mm / 1000.0],
                [0.0, 0.0, 1.0, z0_mm / 1000.0],
                [0.0, 0.0, 0.0, 1.0],
            ],
            dtype=float,
        )
        self._set_placement(elem, mat)
        if pset_name and pset_props:
            self._attach_pset(elem, pset_name, pset_props)
        return elem

    def add_pipe_segment(
        self,
        name,
        p0_mm,
        p1_mm,
        radius_mm,
        tag=None,
        pset_name=None,
        pset_props=None,
    ):
        """Create a straight axis-aligned cylindrical IfcPipeSegment from p0_mm to p1_mm."""
        p0 = np.array(p0_mm, dtype=float)
        p1 = np.array(p1_mm, dtype=float)
        vec = p1 - p0
        length = float(np.linalg.norm(vec))
        assert length > 0.0
        z_axis = vec / length
        # Construct orthonormal right-handed frame with local +Z = pipe axis
        if abs(z_axis[2]) < 0.9:
            up = np.array([0.0, 0.0, 1.0])
        else:
            up = np.array([1.0, 0.0, 0.0])
        x_axis = np.cross(up, z_axis)
        x_axis /= np.linalg.norm(x_axis)
        y_axis = np.cross(z_axis, x_axis)

        elem = ifcopenshell.api.run("root.create_entity", self.model, ifc_class="IfcPipeSegment", name=name)
        elem.PredefinedType = "RIGIDSEGMENT"
        if tag is not None:
            elem.Tag = tag
        ifcopenshell.api.run("spatial.assign_container", self.model, products=[elem], relating_structure=self.storey)

        profile = self.model.create_entity(
            "IfcCircleProfileDef",
            ProfileType="AREA",
            Position=self.pos2d_0,
            Radius=float(radius_mm),
        )
        solid = self.model.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=self.pos3d_0,
            ExtrudedDirection=self.dir_z,
            Depth=length,
        )
        rep = self.model.create_entity(
            "IfcShapeRepresentation",
            ContextOfItems=self.body,
            RepresentationIdentifier="Body",
            RepresentationType="SweptSolid",
            Items=[solid],
        )
        ifcopenshell.api.run("geometry.assign_representation", self.model, product=elem, representation=rep)

        mat = np.eye(4, dtype=float)
        mat[:3, 0] = x_axis
        mat[:3, 1] = y_axis
        mat[:3, 2] = z_axis
        mat[:3, 3] = p0 / 1000.0
        self._set_placement(elem, mat)
        if pset_name and pset_props:
            self._attach_pset(elem, pset_name, pset_props)
        return elem

    def add_distribution_system(self, name, predefined_type, elements):
        sys_ent = ifcopenshell.api.run("system.add_system", self.model, ifc_class="IfcDistributionSystem")
        sys_ent.Name = name
        sys_ent.PredefinedType = predefined_type
        ifcopenshell.api.run("system.assign_system", self.model, products=elements, system=sys_ent)
        return sys_ent

    def build(self):
        racks, inrow_crahs, pdus = expand_rows()

        # 1. Access Floor Panel (35 mm thick, top at +-0, z = [-35, 0])
        self.add_box(
            ifc_class="IfcSlab",
            name="AccessFloor",
            tag="AF-01",
            cx_mm=ROOM_W / 2.0,
            cy_mm=ROOM_D / 2.0,
            z0_mm=-PANEL_THK,
            w_mm=ROOM_W,
            d_mm=ROOM_D,
            h_mm=PANEL_THK,
            predefined_type="FLOOR",
            pset_name="Pset_DCM_AccessFloor",
            pset_props={
                "FinishedFloorElevation_mm": 0.0,
                "PanelThickness_mm": PANEL_THK,
                "PlenumDepth_mm": 865.0,
                "StructuralSlabElevation_mm": STRUCT_SLAB_Z,
                "TileGrid_mm": FLOOR_TILE,
                "RoomWidth_mm": ROOM_W,
                "RoomDepth_mm": ROOM_D,
                "CeilingSoffit_mm": SOFFIT_Z,
            },
        )

        # 2. Structural Columns (6 x 600 x 600 x 3600)
        for tag, grid_ref, cx, cy in COLUMNS:
            self.add_box(
                ifc_class="IfcColumn",
                name=tag,
                tag=tag,
                cx_mm=cx,
                cy_mm=cy,
                z0_mm=0.0,
                w_mm=COL_SIZE,
                d_mm=COL_SIZE,
                h_mm=SOFFIT_Z,
                predefined_type="COLUMN",
                pset_name="Pset_DCM_Structure",
                pset_props={
                    "Tag": tag,
                    "GridRef": grid_ref,
                    "Width_mm": COL_SIZE,
                    "Depth_mm": COL_SIZE,
                    "Height_mm": SOFFIT_Z,
                },
            )

        # 3. Server & Distributor Cabinets (128 racks: 119 C1 + 9 N1)
        for rk in racks:
            rot = 0.0 if rk["front"] == "NORTH" else float(np.pi)
            self.add_box(
                ifc_class="IfcFurniture",
                name=rk["tag"],
                tag=rk["tag"],
                cx_mm=rk["x0"] + rk["w"] / 2.0,
                cy_mm=rk["y0"] + rk["d"] / 2.0,
                z0_mm=0.0,
                w_mm=rk["w"],
                d_mm=rk["d"],
                h_mm=rk["h"],
                predefined_type="USERDEFINED",
                object_type="Rack",
                rot_z=rot,
                pset_name="Pset_DCM_Rack",
                pset_props={
                    "Tag": rk["tag"],
                    "Row": rk["row"],
                    "BayIndex": rk["bay"],
                    "CabinetType": rk["type"],
                    "TileAddress": rk["tile"],
                    "Width_mm": rk["w"],
                    "Depth_mm": rk["d"],
                    "Height_mm": rk["h"],
                    "RU": CAB_RU,
                    "FrontFaces": rk["front"],
                    "PowerKW": CAB_KW,
                    "LoadKG": CAB_LOAD_KG,
                },
            )

        # 4. Perimeter CRAH Units (4 units along south wall)
        for tag, tile, x0, y0 in PERIMETER_CRAHS:
            self.add_box(
                ifc_class="IfcUnitaryEquipment",
                name=tag,
                tag=tag,
                cx_mm=x0 + PERIM_CRAH_W / 2.0,
                cy_mm=y0 + PERIM_CRAH_D / 2.0,
                z0_mm=0.0,
                w_mm=PERIM_CRAH_W,
                d_mm=PERIM_CRAH_D,
                h_mm=PERIM_CRAH_H,
                predefined_type="AIRHANDLER",
                rot_z=0.0,
                pset_name="Pset_DCM_CRAH",
                pset_props={
                    "Tag": tag,
                    "Placement": "PERIMETER",
                    "Row": "PERIMETER",
                    "TileAddress": tile,
                    "Width_mm": PERIM_CRAH_W,
                    "Depth_mm": PERIM_CRAH_D,
                    "Height_mm": PERIM_CRAH_H,
                    "CapacityKW": 100.0,
                    "AirflowM3H": 20000.0,
                    "FrontFaces": "NORTH",
                    "BranchDN": "DN100",
                    "Service": "CHILLED_WATER",
                },
            )

        # 5. In-Row CRAH Units (18 units, 3 per row)
        for cu in inrow_crahs:
            rot = 0.0 if cu["front"] == "NORTH" else float(np.pi)
            self.add_box(
                ifc_class="IfcUnitaryEquipment",
                name=cu["tag"],
                tag=cu["tag"],
                cx_mm=cu["x0"] + cu["w"] / 2.0,
                cy_mm=cu["y0"] + cu["d"] / 2.0,
                z0_mm=0.0,
                w_mm=cu["w"],
                d_mm=cu["d"],
                h_mm=cu["h"],
                predefined_type="AIRHANDLER",
                rot_z=rot,
                pset_name="Pset_DCM_CRAH",
                pset_props={
                    "Tag": cu["tag"],
                    "Placement": "IN_ROW",
                    "Row": cu["row"],
                    "TileAddress": cu["tile"],
                    "Width_mm": cu["w"],
                    "Depth_mm": cu["d"],
                    "Height_mm": cu["h"],
                    "CapacityKW": 50.0,
                    "AirflowM3H": 9000.0,
                    "FrontFaces": cu["front"],
                    "BranchDN": "DN50",
                    "Service": "CHILLED_WATER",
                },
            )

        # 6. Power Distribution Units (6 units, PDU-01..PDU-06)
        for pdu in pdus:
            rot = 0.0 if pdu["front"] == "NORTH" else float(np.pi)
            self.add_box(
                ifc_class="IfcElectricDistributionBoard",
                name=pdu["tag"],
                tag=pdu["tag"],
                cx_mm=pdu["x0"] + pdu["w"] / 2.0,
                cy_mm=pdu["y0"] + pdu["d"] / 2.0,
                z0_mm=0.0,
                w_mm=pdu["w"],
                d_mm=pdu["d"],
                h_mm=pdu["h"],
                predefined_type="DISTRIBUTIONBOARD",
                rot_z=rot,
                pset_name="Pset_DCM_PDU",
                pset_props={
                    "Tag": pdu["tag"],
                    "ServesRow": pdu["row"],
                    "TileAddress": pdu["tile"],
                    "Width_mm": pdu["w"],
                    "Depth_mm": pdu["d"],
                    "Height_mm": pdu["h"],
                    "RatingKVA": PDU_RATING_KVA,
                    "FrontFaces": pdu["front"],
                    "WorkingSpaceFront_mm": 900.0,
                    "DedicatedSpaceAbove_mm": 1800.0,
                },
            )

        # 7. Cold-Aisle Containment (CAC-BC and CAC-DE: 2 roof panels + 4 end doors each)
        for cac_tag, rows_lbl, yc in CAC_AISLES:
            for side_lbl, (xa, xb) in [("W", CAC_WEST_SPAN), ("E", CAC_EAST_SPAN)]:
                panel_name = f"{cac_tag}-ROOF-{side_lbl}"
                self.add_box(
                    ifc_class="IfcCovering",
                    name=panel_name,
                    tag=panel_name,
                    cx_mm=0.5 * (xa + xb),
                    cy_mm=yc,
                    z0_mm=CAC_ROOF_Z0,
                    w_mm=xb - xa,
                    d_mm=CAC_ROOF_W,
                    h_mm=CAC_ROOF_THK,
                    predefined_type="CEILING",
                    pset_name="Pset_DCM_Containment",
                    pset_props={
                        "Tag": cac_tag,
                        "ContainsRows": rows_lbl,
                        "ElementKind": "ROOF_PANEL",
                        "RoofWidth_mm": CAC_ROOF_W,
                        "RoofThickness_mm": CAC_ROOF_THK,
                        "RoofUnderside_mm": CAC_ROOF_Z0,
                    },
                )
            # 4 end doors flush outside roof panel ends (zero overlap with panels or racks)
            door_x_spans = [
                (CAC_WEST_SPAN[0] - CAC_DOOR_THK, CAC_WEST_SPAN[0]),
                (CAC_WEST_SPAN[1], CAC_WEST_SPAN[1] + CAC_DOOR_THK),
                (CAC_EAST_SPAN[0] - CAC_DOOR_THK, CAC_EAST_SPAN[0]),
                (CAC_EAST_SPAN[1], CAC_EAST_SPAN[1] + CAC_DOOR_THK),
            ]
            for d_idx, (dxa, dxb) in enumerate(door_x_spans, start=1):
                door_name = f"{cac_tag}-DOOR-{d_idx}"
                self.add_box(
                    ifc_class="IfcDoor",
                    name=door_name,
                    tag=door_name,
                    cx_mm=0.5 * (dxa + dxb),
                    cy_mm=yc,
                    z0_mm=0.0,
                    w_mm=CAC_DOOR_THK,
                    d_mm=CAC_ROOF_W,
                    h_mm=CAC_DOOR_H,
                    predefined_type="DOOR",
                    pset_name="Pset_DCM_Containment",
                    pset_props={
                        "Tag": cac_tag,
                        "ContainsRows": rows_lbl,
                        "ElementKind": "END_DOOR",
                        "DoorThickness_mm": CAC_DOOR_THK,
                        "DoorWidth_mm": CAC_ROOF_W,
                        "DoorHeight_mm": CAC_DOOR_H,
                    },
                )

        # 8. Sprinkler Heads (63 ceiling + 16 in-aisle = 79 heads)
        for idx, (sx, sy) in enumerate(ceiling_sprinkler_coords(), start=1):
            stag = f"SPR-C{idx:02d}"
            self.add_vertical_cylinder(
                ifc_class="IfcFireSuppressionTerminal",
                name=stag,
                tag=stag,
                cx_mm=sx,
                cy_mm=sy,
                z0_mm=SPRINKLER_CEIL_DEFLECTOR_Z,
                radius_mm=SPRINKLER_RADIUS,
                height_mm=SOFFIT_Z - SPRINKLER_CEIL_DEFLECTOR_Z,
                predefined_type="SPRINKLER",
                pset_name="Pset_DCM_Sprinkler",
                pset_props={
                    "Tag": stag,
                    "MountZone": "CEILING",
                    "DeflectorElevation_mm": SPRINKLER_CEIL_DEFLECTOR_Z,
                    "StandoffClear_mm": SPRINKLER_STANDOFF,
                    "SystemType": "WET_PIPE",
                    "HeadType": "PENDENT",
                },
            )

        for idx, (aisle_tag, sx, sy) in enumerate(in_aisle_sprinkler_coords(), start=1):
            stag = f"SPR-A{idx:02d}"
            self.add_vertical_cylinder(
                ifc_class="IfcFireSuppressionTerminal",
                name=stag,
                tag=stag,
                cx_mm=sx,
                cy_mm=sy,
                z0_mm=IN_AISLE_DEFLECTOR_Z,
                radius_mm=SPRINKLER_RADIUS,
                height_mm=CAC_ROOF_Z0 - IN_AISLE_DEFLECTOR_Z,
                predefined_type="SPRINKLER",
                pset_name="Pset_DCM_Sprinkler",
                pset_props={
                    "Tag": stag,
                    "MountZone": "IN_AISLE",
                    "Aisle": aisle_tag,
                    "DeflectorElevation_mm": IN_AISLE_DEFLECTOR_Z,
                    "StandoffClear_mm": SPRINKLER_STANDOFF,
                    "SystemType": "WET_PIPE",
                    "HeadType": "PENDENT",
                },
            )

        # 9. MEP Service 1: Telecom Cable Tray (CT-1, 683 x 127, under-floor plenum z = [-227, -100])
        # All junctions are flush face-to-face butt joints (0.0 mm overlap, 0.0 mm gap).
        hw_ct = TRAY_W / 2.0
        tray_specs = [
            ("CT-ENTRY", "X", 0.0, CT_TRUNK_X - hw_ct, SERVICE_ENTRY_Y, SERVICE_ENTRY_Y),
            ("CT-TRUNK", "Y", CT_TRUNK_X, CT_TRUNK_X, 4500.0 - hw_ct, 15300.0 + hw_ct),
            ("CT-HDR-AB", "X", CT_TRUNK_X + hw_ct, HDR_AB_END_X, 4500.0, 4500.0),
            ("CT-HDR-CD", "X", CT_TRUNK_X + hw_ct, HDR_CD_END_X, 9900.0, 9900.0),
            ("CT-HDR-EF", "X", CT_TRUNK_X + hw_ct, HDR_EF_END_X, 15300.0, 15300.0),
        ]
        tray_elems = []
        for seg_id, axis, xa, xb, ya, yb in tray_specs:
            if axis == "X":
                cx, cy = 0.5 * (xa + xb), ya
                w_box, d_box, seg_len = xb - xa, TRAY_W, xb - xa
            else:
                cx, cy = xa, 0.5 * (ya + yb)
                w_box, d_box, seg_len = TRAY_W, yb - ya, yb - ya
            el = self.add_box(
                ifc_class="IfcCableCarrierSegment",
                name=seg_id,
                tag=seg_id,
                cx_mm=cx,
                cy_mm=cy,
                z0_mm=TRAY_Z0,
                w_mm=w_box,
                d_mm=d_box,
                h_mm=TRAY_H,
                predefined_type="CABLETRAYSEGMENT",
                pset_name="Pset_DCM_Route",
                pset_props={
                    "Service": "TELECOM",
                    "PathwayTag": "CT-1",
                    "SegmentID": seg_id,
                    "Axis": axis,
                    "Length_mm": seg_len,
                    "Width_mm": TRAY_W,
                    "Height_mm": TRAY_H,
                    "CentrelineElevation_mm": TRAY_Z0 + TRAY_H / 2.0,
                    "BottomElevation_mm": TRAY_Z0,
                    "TopElevation_mm": TRAY_Z0 + TRAY_H,
                    "Zone": "UNDER_FLOOR_PLENUM",
                    "Tier": 1,
                },
            )
            tray_elems.append(el)
        self.add_distribution_system("Telecom Cable Tray CT-1", "DATA", tray_elems)

        # 10. MEP Service 2: Power Busway (BW-1, 128 x 147, overhead upper tier z = [2920, 3067])
        hw_bw = BUSWAY_W / 2.0
        busway_specs = [
            ("BW-ENTRY", "X", 0.0, BW_TRUNK_X - hw_bw, SERVICE_ENTRY_Y, SERVICE_ENTRY_Y),
            ("BW-TRUNK", "Y", BW_TRUNK_X, BW_TRUNK_X, 4500.0 - hw_bw, 15300.0 + hw_bw),
            ("BW-HDR-AB", "X", BW_TRUNK_X + hw_bw, HDR_AB_END_X, 4500.0, 4500.0),
            ("BW-HDR-CD", "X", BW_TRUNK_X + hw_bw, HDR_CD_END_X, 9900.0, 9900.0),
            ("BW-HDR-EF", "X", BW_TRUNK_X + hw_bw, HDR_EF_END_X, 15300.0, 15300.0),
        ]
        busway_elems = []
        for seg_id, axis, xa, xb, ya, yb in busway_specs:
            if axis == "X":
                cx, cy = 0.5 * (xa + xb), ya
                w_box, d_box, seg_len = xb - xa, BUSWAY_W, xb - xa
            else:
                cx, cy = xa, 0.5 * (ya + yb)
                w_box, d_box, seg_len = BUSWAY_W, yb - ya, yb - ya
            el = self.add_box(
                ifc_class="IfcCableSegment",
                name=seg_id,
                tag=seg_id,
                cx_mm=cx,
                cy_mm=cy,
                z0_mm=BUSWAY_Z0,
                w_mm=w_box,
                d_mm=d_box,
                h_mm=BUSWAY_H,
                predefined_type="BUSBARSEGMENT",
                pset_name="Pset_DCM_Route",
                pset_props={
                    "Service": "POWER",
                    "PathwayTag": "BW-1",
                    "SegmentID": seg_id,
                    "Axis": axis,
                    "Length_mm": seg_len,
                    "Width_mm": BUSWAY_W,
                    "Height_mm": BUSWAY_H,
                    "CentrelineElevation_mm": BUSWAY_Z0 + BUSWAY_H / 2.0,
                    "BottomElevation_mm": BUSWAY_Z0,
                    "TopElevation_mm": BUSWAY_Z0 + BUSWAY_H,
                    "Zone": "OVERHEAD_PLENUM",
                    "Tier": 3,
                },
            )
            busway_elems.append(el)
        self.add_distribution_system("Power Busway BW-1", "ELECTRICAL", busway_elems)

        # 11. MEP Service 3: Chilled-Water Pipe (CHW-1, DN100, insulated OD 168.3, z_c = 2765)
        # Reaches all 6 rack rows (hot aisles y=4500, 9900, 15300), all 18 in-row CRAHs,
        # and all 4 perimeter CRAHs via south trunk extension (CRAH-01) and 3 south stubs
        # off CHW-HDR-AB (CRAH-02 at X=9600, CRAH-03 at X=17400, CRAH-04 at X=24700).
        chw_specs = [
            ("CHW-ENTRY", "X", (0.0, SERVICE_ENTRY_Y, CHW_ZC), (CHW_TRUNK_X - CHW_R, SERVICE_ENTRY_Y, CHW_ZC)),
            ("CHW-TRUNK", "Y", (CHW_TRUNK_X, 1900.0, CHW_ZC), (CHW_TRUNK_X, 15300.0 + CHW_R, CHW_ZC)),
            ("CHW-HDR-AB", "X", (CHW_TRUNK_X + CHW_R, 4500.0, CHW_ZC), (24700.0 + CHW_R, 4500.0, CHW_ZC)),
            ("CHW-STUB-02", "Y", (9600.0, 2000.0, CHW_ZC), (9600.0, 4500.0 - CHW_R, CHW_ZC)),
            ("CHW-STUB-03", "Y", (17400.0, 2000.0, CHW_ZC), (17400.0, 4500.0 - CHW_R, CHW_ZC)),
            ("CHW-STUB-04", "Y", (24700.0, 1550.0, CHW_ZC), (24700.0, 4500.0 - CHW_R, CHW_ZC)),
            ("CHW-HDR-CD", "X", (CHW_TRUNK_X + CHW_R, 9900.0, CHW_ZC), (HDR_CD_END_X, 9900.0, CHW_ZC)),
            ("CHW-HDR-EF", "X", (CHW_TRUNK_X + CHW_R, 15300.0, CHW_ZC), (HDR_EF_END_X, 15300.0, CHW_ZC)),
        ]
        chw_elems = []
        for seg_id, axis, p0, p1 in chw_specs:
            seg_len = float(np.linalg.norm(np.array(p1) - np.array(p0)))
            el = self.add_pipe_segment(
                name=seg_id,
                tag=seg_id,
                p0_mm=p0,
                p1_mm=p1,
                radius_mm=CHW_R,
                pset_name="Pset_DCM_Route",
                pset_props={
                    "Service": "CHILLED_WATER",
                    "PathwayTag": "CHW-1",
                    "SegmentID": seg_id,
                    "Axis": axis,
                    "Length_mm": seg_len,
                    "NominalDiameter_mm": 100.0,
                    "BareOuterDiameter_mm": CHW_BARE_OD,
                    "InsulationThickness_mm": (CHW_INS_OD - CHW_BARE_OD) / 2.0,
                    "InsulatedOuterDiameter_mm": CHW_INS_OD,
                    "CentrelineElevation_mm": CHW_ZC,
                    "BottomElevation_mm": CHW_ZC - CHW_R,
                    "TopElevation_mm": CHW_ZC + CHW_R,
                    "Zone": "OVERHEAD_PLENUM",
                    "Tier": 2,
                },
            )
            chw_elems.append(el)
        self.add_distribution_system("Chilled Water Main CHW-1", "CHILLEDWATER", chw_elems)

        self._canonicalize_for_determinism()
        return self.model

    def _canonicalize_for_determinism(self):
        """Assign deterministic GlobalIds, sorted relationship sets, and fixed STEP header timestamp."""
        roots = sorted(self.model.by_type("IfcRoot"), key=lambda e: e.id())
        for idx, ent in enumerate(roots):
            key = f"hall_seed000_d000:{idx}:{ent.is_a()}:{ent.Name or ''}"
            ent.GlobalId = ifcopenshell.guid.compress(hashlib.md5(key.encode("utf-8")).hexdigest())
        for ua in self.model.by_type("IfcUnitAssignment"):
            ua.Units = tuple(sorted(ua.Units, key=lambda u: (u.is_a(), getattr(u, "UnitType", ""), u.id())))
        for rel in self.model.by_type("IfcRelContainedInSpatialStructure"):
            rel.RelatedElements = tuple(sorted(rel.RelatedElements, key=lambda e: e.id()))
        for rel in self.model.by_type("IfcRelAssignsToGroup"):
            rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))
        for rel in self.model.by_type("IfcRelAggregates"):
            rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))
        for rel in self.model.by_type("IfcRelDefinesByProperties"):
            rel.RelatedObjects = tuple(sorted(rel.RelatedObjects, key=lambda e: e.id()))
        self.model.header.file_name.time_stamp = "2026-07-27T00:00:00"


def main():
    default_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.ifc")
    out_path = sys.argv[1] if len(sys.argv) > 1 else default_out
    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    builder = HallModelBuilder()
    model = builder.build()
    model.write(out_path)


if __name__ == "__main__":
    main()
