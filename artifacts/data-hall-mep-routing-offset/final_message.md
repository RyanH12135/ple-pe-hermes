ENGINEERING TRANSMITTAL MEMO — DATA HALL 1 COORDINATED IFC4 BIM MODEL & MEP ROUTING
Project: Meridian Data Center Phase 1, Data Hall 1 (MDC-2026-014 | dc_model hall_seed005_d100)
Status: GO — ALL SCHEMA, CLASH, CONNECTIVITY, AND CODE-COMPLIANCE GATES VERIFIED PASS

1. DELIVERABLES PRODUCED
  - /app/files/dc_model__hall_seed005_d100__mep_routing/output/solution.py
    Self-contained deterministic Python builder (ifcopenshell==0.8.4 + numpy only; zero PNG reads at runtime; headless runtime 6.1 s vs 300 s limit; writes to sys.argv[1] defaulting to output/model.ifc).
  - /app/files/dc_model__hall_seed005_d100__mep_routing/output/model.ifc
    Validated IFC4 model (535 KB, 392 physical IfcElements + spatial hierarchy).
  - /app/files/dc_model__hall_seed005_d100__mep_routing/output/reconciliation.json
    Drawing-note reconciliation log covering all 25 numeric clearances, dimensions, and spacing notes across sheets A-101, A-301, A-601, A-602, M-101, E-101, and F-101.

2. RECONSTRUCTED HALL & COORDINATION BACKGROUND (EXACT TO DRAWINGS)
  - Room envelope (A-101): L-shaped 27000 x 24000 mm hall minus 8400 x 8400 mm NE no-slab notch (vertices (0,0)-(27000,0)-(27000,15600)-(18600,15600)-(18600,24000)-(0,24000)); clear height to soffit +3050 mm; structural slab top -600 mm; 35 mm access floor panel (IfcSlab/FLOOR, z = -35..0 mm).
  - Structural columns (A-101, A-301 Note 4, F-101): 8 columns (IfcColumn/COLUMN), 600 x 600 mm, z = 0..3050 mm on 7200 mm grid offset 150 mm from 600 mm tile grid (A/1..C/1, A/2..C/2, A/3..B/3 at 7050/14250/21450 mm; no C/3 in notch).
  - Racks (A-101, A-601): 94 units (IfcFurniture/USERDEFINED/"Rack") with exact bay accumulation from x = 1800 mm (tile col D), common cross-aisle east edge x = 12600 mm, omitted 2-600 structural bays in Rows B and C, and facing rotations about footprint centres:
      Row A (y = 3000, depth 1200, South): 26 cabinets (RACK-A01..A26), D05..AJ05
      Row B (y = 5935, depth 1070, North): 21 cabinets (RACK-B01..B21), D10..AI10
      Row C (y = 8400, depth 1200, South): 20 cabinets (RACK-C01..C20), D14..AH14
      Row D (y = 11335, depth 1070, North): 27 cabinets (RACK-D01..D27), D19..AK19
  - CRAH units (A-601, M-101): 16 units (IfcUnitaryEquipment/AIRCONDITIONINGUNIT): 4 perimeter units (CRAH-01..04 at B01/P01/AC01/AQ01, 1200 x 900 x 2000 mm, North, 100 kW, DN100) + 12 in-row units (CRAH-A01..D03, 600 x 1200/1070 x 2000 mm, row facing, 50 kW, DN50).
  - PDUs (A-101 Note 8, A-601, E-101): 4 units (IfcElectricDistributionBoard/DISTRIBUTIONBOARD), 762 x 813 x 1959 mm, 225 kVA, fronts flush with served row fronts (PDU-01 AN05 South, PDU-02 AM10 North, PDU-03 AL14 South, PDU-04 AO19 North).
  - Cold-aisle containment CAC-BC (A-101, A-301 Detail 3, A-602): 4 roof panels (IfcCovering/USERDEFINED/"ContainmentRoof", width 1530 mm centered at y = 7135, z = 2000..2055.5 mm, segmented cleanly at COL-A1 [6750..7350], cross aisle [11400..12600], and COL-B1 [13950..14550]) + 4 flush-outside end doors (IfcDoor/DOOR, 60 x 1530 x 2055.5 mm at x = 1740..1800, 11400..11460, 12540..12600, 21000..21060).
  - Sprinkler heads (F-101, A-301): 104 heads (IfcFireSuppressionTerminal/SPRINKLER) — 94 ceiling pendent heads (deflector +3024.6 mm, 2500 mm typ grid from 1250 mm wall offset with exact notch-wall and COL-C2 relocations) + 10 in-aisle heads under CAC-BC roof panels (deflector +1890.0 mm along y = 7135 mm).

3. COORDINATED MEP ROUTING STRATEGY & KEY VERIFIED METRICS
  - Vertical budget resolution (A-602 Detail 4): Ceiling soffit +3050 mm places deflectors at +3024.6 mm; the 460 mm keep-clear standoff reaches +2564.6 mm, below the +2600 mm minimum clear height ("NO OVERHEAD PATHWAY ZONE IN THIS HALL"). Per A-301 Note 3 and A-602 Pathway Schedule, 100% of all three services are routed in the 545 mm under-floor pathway zone (z in [-600, -55] mm, maintaining >= 20 mm clear below the -35 mm access floor panel underside per ANSI/TIA-942-B 8.6.2).
  - Unambiguous single-tier elevation assignments (mm relative to FF ±0):
      CT-1  (IfcCableCarrierSegment/CABLETRAYSEGMENT, 683 x 127): z = [-190.00, -63.00] (28.0 mm clear below -35 mm panel)
      BW-1  (IfcCableSegment/BUSBARSEGMENT, 128 x 147):           z = [-345.00, -198.00]
      CHW-1 (IfcPipeSegment/RIGIDSEGMENT, ASTM C585 OD 168.3):    z = [-569.15, -400.85] (30.85 mm above -600 mm slab)
  - Planar non-crossing topology & route lengths (100% under-floor, 0% overhead, 0% in 0..2600 clear-height band):
      CT-1:  3 axis-aligned segments, 1 connected component, entry dist 190.2 mm from (0, 12470), length = 44.77 m
      BW-1:  5 axis-aligned segments, 1 connected component, entry dist 166.3 mm from (0, 12470), length = 45.58 m
      CHW-1: 7 axis-aligned segments, 1 connected component, entry dist  10.0 mm from (0, 12470), length = 60.93 m
      Combined total centreline length = 151.28 m.

4. POST-EXPORT 3D VERIFICATION RESULTS (RE-OPENED FROM DISK VIA ifcopenshell.geom)
  - Schema gate: IFC4, unit scale = 0.001 (mm), 0 non-2D profile points, 0 issues under ifcopenshell.validate(..., express_rules=True).
  - Clash gate: 0 hard clashes (> 2.0 mm) across all 392 physical elements (12 intentional same-service butt-joints measure 0.71..1.00 mm overlap and 0.00 mm gap).
    Stress tests: 0 clashes even with CHW-1 radially inflated by an extra +25.4 mm, and 0 clashes even with all 8 columns projected downward to z = -600 mm.
  - Connectivity & coverage gate:
      All 3 services: 1 connected component each (tol = 0.01 mm), all reaching West-wall entry (0, 12470).
      Row coverage (>= 80% within 2500 mm):
        2D centreline: 93.6% - 100.0% across all 4 rows x 3 services
        2D far edge:   89.2% - 100.0% across all 4 rows x 3 services
        3D centroid:   91.5% - 100.0% across all 4 rows x 3 services
        Strict 1D X-projection (no end-rounding, including omitted bays): 84.1% - 100.0%
      CRAH coverage by CHW-1: all 16/16 CRAHs served; worst 2D distance = 1633.7 mm, worst 3D distance = 2152.2 mm (limit 2500 mm).
  - Code-compliance gate:
      2600 mm headroom: 0 violations (0 segments in 0..2600 mm).
      460 mm sprinkler standoff + NFPA 13 450 mm obstruction rule: 0 violations (minimum vertical clearance across all 104 heads = 1953.0 mm).
      20 mm under-panel clearance (ANSI/TIA-942-B 8.6.2): 0 violations (28.0 mm achieved).
      300 mm tray-busway separation (ANSI/TIA-942 7.3.1 Table 2): global minimum separation across all (CT-1, BW-1) pairs = 354.50 mm (no crossings anywhere).
      PDU 1800 mm dedicated space (NFPA 70 110.26(E)): 0 violations (minimum XY distance from any PDU to CHW-1 = 953.8 mm).
  - Diagnostic items (Additional Requirements 1-6):
      1. Achieved clearances realized geometrically and populated in Pset_DCM_Sprinkler, Pset_DCM_PDU, Pset_DCM_Pathway, and Pset_DCM_Hall.
      2. Under-floor vs overhead split: 100% under-floor (CT-1 44.77 m, BW-1 45.58 m, CHW-1 60.93 m), 0.00 m overhead.
      3. Unambiguous single-tier elevations per service below finished floor.
      4. Supports: 110 pedestal supports (40 BuswaySupport, 35 CableTraySupport, 35 PipeSupport); verified max BW-1 unsupported span = 1314.4 mm (<= 1500 mm per E-101 / NFPA 70 Art. 368).
      5. Drops / taps: 32 explicit under-floor terminations (16 ChilledWaterTap — one per CRAH, 8 BuswayTap, 8 TelecomDrop), all clash-free.
      6. Reconciliation log written to /app/files/dc_model__hall_seed005_d100__mep_routing/output/reconciliation.json.