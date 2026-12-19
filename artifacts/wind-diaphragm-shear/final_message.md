FINAL ENGINEERING TRANSMITTAL — BUILDING A2 LATERAL PACKAGE
Northern Divide Data Campus, Building A2 — Lewis and Clark County, Montana
Delegated Design: Roof Deck Diaphragm, Chords & Collectors, and Precast Perimeter Shear Wall Connections
Reporting Basis: Allowable Stress Design (ASD, 0.6W; 0.6D + 0.6W for panel overturning stability) per EOR-NDDC-A2-S01 Rev 2 Sections 3.3 and 5.8

1. DELIVERABLE PACKAGE STATUS & FILE MANIFEST

Status: COMPLETE AND VERIFIED — GO FOR EOR REVIEW
Archive Path: /filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip (291,920 bytes; unchanged from Round 2 verified build; output/ contains zero scratch files)

Contents (5 required files):
  1. lateral_schedule.xlsx (24,009 bytes) — 9 worksheets (DeckZones 12 rows, ChordSchedule 12 rows, Piers 73 rows, ShearWalls 72 rows, Diaphragm 216 rows, Chords 144 rows, Drift 24 rows, Convergence 3 rows, Cost 8 rows); 0 formulas, 0 uncached None values, 0 formula errors.
  2. diaphragm_plan.dxf (85,697 bytes) — 289 entities across all 7 required layers (S-GRID: 26, S-ANNO-TEXT: 161, S-DIAP-ZONE: 18, S-CHRD: 12, S-COLL: 12, S-DIAP-SHEAR: 48, S-WALL-REAC: 12); TRANSVERSE (W01) and LONGITUDINAL (W07) plan views on building grid in feet, ASD load basis on drawing face, all 36 quarter-point station shear callouts clear and unclipped.
  3. constraint_register.xlsx (15,981 bytes) — Register worksheet with 132 data rows (<= 150 cap) across 21 governing issued documents, 0 superseded or other-building rows, max 7 numeric tokens per row (<= 8 cap).
  4. calculations.pdf (301,375 bytes) — 7 portrait 8.5 x 11 in pages, ASD (0.6W) load basis stated on every page, VE-1 verification, L1/L2/L3 mesh convergence, velocity pressures, parapet/screen wall lever transfer, all 12 wind scenarios, deck/chord/panel/drift/cost checks.
  5. design_basis.md (12,798 bytes) — Both Spec 01 33 00 Section 1.6 tables (Design Basis Summary and Governing Wind Scenario by Wall Line) plus 8 documented conflict resolutions.

2. GOVERNING DESIGN BASIS & AS-BUILT GEOMETRY

  Governing Code:       2021 IBC (Montana ARM 24.301.131), ASCE/SEI 7-16, UFC 3-301-01 Tables 2-1 & 2-2 (per OBD-NDDC-A2)
  Governing Criteria:   EOR-NDDC-A2-S01 Rev 2 (2026-08-14), Spec 01 33 00 (2026-08-14), NDDC-AHJ-014 (2026-06-11)
  Risk Category / V:    Risk Category III, V = 115 mph (3-sec gust), Exposure C, Kd = 0.85
  Topography / Elev:    Kzt = 1.19 (TS-2026-02 Section 4); zg = 3940.0 ft NAVD 88 (FF-A2, ALTA-2025-77 Section 1); Ke = 0.8671 (exp(-0.0000362 * 3940.0) = 0.867077)
  Velocity Pressures:   Strength q_h (z = 28.00 ft) = 28.75 psf (28.7458 psf; ASD 0.6*q_h = 17.25 psf)
                        Strength q_p (z = 31.00 ft, typical parapet) = 29.37 psf (ASD = 17.62 psf)
                        Strength q_p (z = 36.00 ft, screen wall N108-N111) = 30.31 psf (ASD = 18.18 psf)
  Parapet / Screen:     Typical 3.00 ft parapet (EL +31.00 ft, z_c/h = 1.0536): +83.54 plf windward / -55.70 plf leeward ASD
                        Screen wall panels N108-N111 (8.00 ft solid precast to EL +36.00 ft, z_c/h = 1.1429, per SR-2026-118 Section 5.2 & 2026 IFC): +249.39 plf windward / -166.26 plf leeward ASD
  As-Built Roof Area:   39,600 sf net (240 ft x 180 ft less 60 ft x 40 ft NE generator yard notch [180,240] x [140,180] and 40 ft x 30 ft mechanical well [100,140] x [100,130]; zone Z43 net area = 1,200 sf)
  As-Built S14-O1:      Field-cut opening 8.0 ft w x 12.0 ft h at stations 194.5-202.5 ft in panel S14 (NDDC-A2_Federated_Model_2026.ifc) produces 2.50 ft west leg (active pier S14-L1, k = 5.703 kip/in) and 1.50 ft east leg (< 2.0 ft, neglected per EOR-NDDC-A2-S01 Rev 2 Section 5.4), yielding 73 active piers across 63 perimeter panels.
  Zone Z22 Span Adj:    4'-0" deck span on doubled joists (SJ-201 Note 2, CDS-B36 Note 4): G'_used = 1.15 * 17.8 = 20.47 kip/in, ASD strength unadjusted (417.02 plf).
  Excluded Records:     Superseded 90_archive/ files (EOR-NDDC-A2-S01 Rev 0, A-101 Rev A, PC-S02 Rev 1, HallB_Lateral_Study_2023.pdf for Building A1) and superseded 2024 schedule PC-S01 excluded from design and register per T-204.

3. VERIFIED DIAPH-MT 1.0 FEM RESULTS (REPORTED AT MESH LEVEL L2, H = 5.0 FT, ASD 0.6W)

  VE-1 Benchmark (Section 9.8, strength level):
    Elements / Nodes:   240 / 273 (exact)
    Applied Y / R_0 / R_100: 20.0000 / 10.0000 / 10.0000 kips (0.000% error)
    Max Unit Shear:     185.23 plf vs 185.2 plf target (0.017% error)
    Max Chord Force:    2.5711 kips vs 2.57 kips target (0.044% error)
    Max Y Displacement: 0.16690 in vs 0.1669 in target (0.003% error)

  Mesh Convergence (Section 9.7, Scenario W01, Wall Line W):
    Level  Mesh H (ft)  Elements  Max Unit Shear W01 (plf)  Key Reaction W, W01 (kips)
    L1     10.00        396       486.95                    46.958
    L2     5.00         1,584     614.54                    47.178  (Reported)
    L3     2.50         6,336     686.22                    47.269
    Convergence metric: |47.269 - 47.178| / 47.269 = 0.1919% (0.192% <= 5.0% limit — PASS)
    Global equilibrium max residual across all 12 scenarios: 9.20e-11 kips

  Governing Shear Wall Reactions & Peak Roof-Level Line Loads (ASD 0.6W, L2):
    Line  Gov. Reaction Scen.  Max Reaction (kips)  Max Line Load (plf)  Line Load Scen.
    S     W07                  32.516               253.06               W05
    E     W10                  22.651               253.42               W03
    N1    W07                  24.268               321.78               W01
    W     W01                  47.178               252.34               W07
    N2    W03                  23.676               265.68               W01
    E2    W01                  45.307               263.98               W07
    (Note: Line E reaction in W05 is 22.632 kips, slightly below governing W10 at 22.651 kips.)

  Peak Quarter-Point Diaphragm Station Unit Shear (lateral_schedule.xlsx::Diaphragm):
    527.73 plf (W05, Wall Line E2, station 0.25)

  Diaphragm Relative Deflection & Pier Drift (EOR-NDDC-A2-S01 Rev 2 Sections 8.2-8.3, OBD-NDDC-A2 Section 4.4):
    Max Relative Deflection X: 0.3677 in (W06) vs 0.5500 in limit (D/C = 0.6685 — PASS)
    Max Relative Deflection Y: 0.5194 in (W01) vs 0.5500 in limit (D/C = 0.9444 — PASS, 5.6% margin)
    Max Precast Pier Drift:    0.0392 in vs h/400 = 0.8400 in limit (D/C = 0.0466 — PASS)

  Non-Governing Sensitivity Note (Panel-Varying L2 Loads vs. Governing Uniform Line Load Basis):
    The governing code basis per EOR-NDDC-A2-S01 Rev 2 Sections 6.4 and 9.5 applies uniform roof-level wall-line loads along each wall line, under which every hard gate passes with >= 5.5% margin (Y deflection = 0.5194 in, D/C = 0.9444; non-TD stability max D/C = 0.9335; B1 base shear max D/C = 0.9377). Under a non-governing sensitivity run applying panel-varying L2 loads instead of the Section 6.4/9.5 uniform wall-line load, non-TD stability D/C = 0.9768, B1 base shear D/C = 0.9937, and Y relative deflection = 0.5525 in (D/C = 1.0045 vs 0.5500 in).

4. HARD-GATE COMPLIANCE SUMMARY (ALL PASS AT L2 AND L3)

  Roof Deck Shear (CDS-B36, omega_d = 2.35):   Max D/C = 0.8644 (Z33, W08: 728.3 plf <= 842.55 plf ASD) — PASS
  Distinct Deck Types (OBD-NDDC-A2 Sec 4.6):   4 types <= 4 max (D18-36/9-4, D22-36/4-2, D22-36/7-2, D22-36/7-4) — PASS
  Chords & Collectors (KRS-CH, A572 Gr. 50):   Max D/C = 0.5480 (C-N2, W08: 11.125 kips <= 20.30 kips ASD comp.; C-E2 PL12x1 max 23.869 kips in W05, D/C = 0.111; K-E2 max 9.345 kips in W01, D/C = 0.459) — PASS
  E1 Deck-to-Panel Embeds (KRS-CN, 4.20 k):    199 embeds across 63 unique panels, 0 failures, max shear D/C = 0.9114 — PASS
  B1 Panel Base Shear (1.40 kip/ft * L):       All 63 panels pass; max D/C = 0.9377 at L2 (E201, W01: 13.13 <= 14.00 kips) and 0.9257 at L3 — PASS
  T1 Panel Overturning (0.6D + 0.6W):          10 panels receive T1 assemblies (S17, N110, N112, N201, N202, N204, E201, E202, E203, E204; max D/C <= 0.3778 with T1). All 53 non-tie-down panels pass by self-weight alone: max D/C = 0.9335 at L2 (N111, W06) and 0.9455 at L3 (N111, W06) — PASS
  Diaphragm Relative Deflection (<= 0.55 in):  Max X = 0.3677 in (D/C = 0.6685), Max Y = 0.5194 in (D/C = 0.9444) — PASS
  Pier Drift (<= h/400 = 0.840 in):            Max = 0.0392 in (D/C = 0.0466) — PASS
  Mesh Convergence (<= 5.0%):                  0.1919% (0.192%) — PASS
  Installed Package Cost (<= $310,000.00):     $225,159.73 ($84,840.27 under budget) — PASS

5. INSTALLED COST BREAKDOWN (lateral_schedule.xlsx::Cost)

  Roof deck D18-36/9-4 (sf)               3,600.00 x $5.41     =  $19,476.00  (Zone Z12)
  Roof deck D22-36/4-2 (sf)              17,600.00 x $3.05     =  $53,680.00  (Zones Z11, Z13, Z21, Z22, Z31)
  Roof deck D22-36/7-2 (sf)               1,200.00 x $3.62     =   $4,344.00  (Zone Z43)
  Roof deck D22-36/7-4 (sf)              17,200.00 x $3.95     =  $67,940.00  (Zones Z23, Z32, Z33, Z41, Z42)
  Chord & collector plate PL12x1 (lb)     1,632.00 x $2.85     =   $4,651.20  (Line C-E2, 40 ft)
  Chord & collector plate PL3x3/8 (lb)    4,825.80 x $2.85     =  $13,753.53  (11 lines, 1,260 ft; O-W & O-E = $327.465 ea)
  Deck-to-panel embed connection E1 (ea)    199.00 x $185.00   =  $36,815.00  (63 unique panels)
  Panel base tie-down assembly T1 (ea)       10.00 x $2,450.00 =  $24,500.00  (10 panels)
  TOTAL INSTALLED LATERAL PACKAGE COST                         = $225,159.73  (Cap: $310,000.00 per OBD-NDDC-A2 Section 4.7)

6. ROUND 2 AUDIT REMEDIATION SUMMARY

  - Round 2 Finding #1 [P0-CONSISTENCY]: Resolved. Every numerical figure, governing wall-line scenario, mesh convergence result, deflection, equilibrium residual, and sensitivity note in this Final Engineering Transmittal has been audited directly against the 5 verified files inside /filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip and matches 100% exactly.
  - Archive Integrity: output/submission.zip was intentionally left unmodified as instructed by the Round 2 audit (all 5 internal files already verified passing with zero defects).
  - MCP Actions: None applicable (no MCP servers configured for this task).