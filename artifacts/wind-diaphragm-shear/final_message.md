ENGINEERING TRANSMITTAL — BUILDING A2 WIND LATERAL PACKAGE
Northern Divide Data Campus, Lewis and Clark County, Montana

Deliverable Archive:
  /filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip

Contents (5 files at archive root, 100% cross-reconciled):
  1. lateral_schedule.xlsx      — 9 worksheets matching template headings exactly, 0 blank cells, pure evaluated numbers
  2. diaphragm_plan.dxf         — Building grid in feet, all 7 Spec 01 33 00 layers populated, TRANSVERSE (W01) & LONGITUDINAL (W07) plans, explicit ASD statement
  3. constraint_register.xlsx   — Worksheet Register, 124 verified governing-corpus rows (<= 150 cap, <= 8 numbers/row, 0 superseded/other-building citations)
  4. calculations.pdf           — 6-page 8.5x11 portrait calculation package covering all EOR-NDDC-A2-S01 §11.1 sections, VE-1 verification, convergence, figures, and ASD statement
  5. design_basis.md            — Exact 9-item basis table, 6-line governing scenario table, and prose resolution of all document conflicts

GOVERNING DESIGN BASIS & RESOLVED CONFLICTS
  - Code & AHJ (NDDC-AHJ-014, EOR-NDDC-A2-S01 Rev 2): 2021 IBC (Montana ARM 24.301.131), ASCE/SEI 7-16, Risk Category III, Exposure C, V = 115 mph, Kd = 0.85, semi-rigid diaphragm analysis required (DIAPH-MT 1.0). Supersedes 2024 Rev 0 / pre-app memo (105 mph, RC II, Kzt = 1.00, Ke = 1.00, rigid diaphragm, 3 ft uniform parapet) and Building A1 Hall B Lateral Study.
  - Site Factors: Kzt = 1.19 across entire footprint (TS-2026-02 §4); zg = 3,940.0 ft NAVD 88 (ALTA-2025-77 §1 FF-A2) -> Ke = exp(-0.0000362 * 3940.0) = 0.8671; h = 28.00 ft (SR-2026-118 §3) -> strength-level q_h = 28.75 psf, q_p(31.0 ft) = 29.37 psf, q_p(36.0 ft) = 30.31 psf. Internal pressure GCpi = +/-0.18 excluded from net MWFRS lateral loads (§4.1).
  - As-Built Geometry (NDDC-A2_Federated_Model_2026.ifc, SR-2026-118, A-101/A-301/S-201 Rev C): L-shaped 240x180 ft roof minus 60x40 ft NE generator yard notch and 40x30 ft interior mechanical well = 39,600 sf net across 12 deck zones (Z11-Z43; supersedes rectangular A-101 Rev A). Mechanical screen wall on panels N108-N111 (x = 96 to 168 ft) is solid precast to EL +36.00 ft (+8.00 ft above deck; supersedes 31.00 ft on 2024 PC-S01). Field-cut opening S14-O1 (x = 194.5 to 202.5 ft, 8x12 ft, absent from PC-S01/PC-S02 Rev 2/A-301) divides S14 into a 2.50 ft active west leg (S14-1) and a 1.50 ft east leg neglected per §5.4 -> 73 active piers across 63 panels.
  - Load Basis: All reported shears, line loads, reactions, chord/collector forces, and deflections are ASD (0.6W per §3.3); panel overturning stability checked under 0.6D + 0.6W on gross panel area (§5.8).

SOLVER VERIFICATION & MESH CONVERGENCE
  - VE-1 Benchmark (EOR-NDDC-A2-S01 §9.8): Exact match on all 7 published quantities — 240 elements / 273 nodes, 20.00 kips resultant, 10.00 / 10.00 kips reactions, 185.23 plf (185.2) max unit shear, 2.571 kips (2.57) max chord force, 0.16690 in (0.1669) max Y-displacement.
  - Mesh Convergence (§9.7, Line W reaction in W01):
      L1 (H = 10.0 ft,   396 elems): max shear W01 = 578.06 plf, R_W = 48.2117 kips
      L2 (H =  5.0 ft, 1,584 elems): max shear W01 = 702.00 plf, R_W = 48.3613 kips (reported level)
      L3 (H =  2.5 ft, 6,336 elems): max shear W01 = 772.01 plf, R_W = 48.4391 kips
      Relative change L2 -> L3 = 0.160% <= 5.0% (PASS).

KEY VERIFIED DESIGN QUANTITIES & ACCEPTANCE CHECKS (ALL HARD GATES PASS WITH >= 5% MARGIN)
  - Roof Deck (4 distinct CDS-B36 types <= 4 cap per OBD-NDDC-A2 §4.6; omega_d = 2.35; Z22 4'-0" span uses G' x 1.15 with strength unchanged):
      D22-36/4-2 (Z11, Z21, Z31, Z32, Z43), D22-36/4-4 (Z22, Z23, Z41), D22-36/7-4 (Z12, Z42), D20-36/7-4 (Z13, Z33).
      Peak zone unit shear D/C across all 12 zones x 12 scenarios = 0.9492 (Z43) <= 1.00 (PASS).
  - Chords & Collectors (12 lines, 1,300 ft total, KRS-CH ASTM A572 Gr 50 plates @ $2.85/lb):
      PL3x3/8 on 11 lines; PL12x1 on C-E2 (40 ft) to distribute re-entrant corner shear across E201-E204.
      Peak axial tension/compression D/C = 0.522 (C-N2 compression, 10.60 / 20.3 kips) <= 1.00 (PASS).
  - Governing Shear Wall Line Reactions (ASD, L2):
      S: 31.82 k (W07) | E: 21.36 k (W10) | N1: 27.21 k (W07) | W: 48.36 k (W01) | N2: 21.89 k (W03) | E2: 45.83 k (W01).
  - Precast Panel Base Shear (B1 = 1.40 kip/ft, KRS-CN §3.1-3.2):
      All 63 panels pass; controlling panel E201 V_max = 13.23 kips <= 14.00 kips (D/C = 0.945 <= 1.00, PASS).
  - Overturning Stability (0.6D + 0.6W, §5.8) & Deck-to-Panel Embeds (E1 = 4.20 kips ASD, KRS-CN §2.1-2.3):
      16 panels receive Type T1 base tie-down assemblies (88 kips ASD at lever arm L; all 47 untied panels have M_ot/M_res <= 0.923).
      198 Type E1 embeds total across 63 panels, satisfying <= 8'-0" o.c. spacing (including end-to-end ceil(L/8)+1 and >= 2/panel) and shear demand.
  - Serviceability Deflection & Pier Drift (§8.2-8.3, OBD-NDDC-A2 §4.4):
      Max relative diaphragm deflection: X = 0.3604 in (W06), Y = 0.5218 in (W01) <= 0.5500 in (D/C = 0.949, PASS).
      Max pier drift = 0.03896 in << h/400 = 0.8400 in (PASS).
  - Total Installed Lateral Package Cost (OBD-NDDC-A2 §4.7 cap $310,000.00):
      Deck $139,878.00 + Chords/Collectors $18,404.73 + E1 Embeds $36,630.00 (198 x $185) + T1 Tie-Downs $39,200.00 (16 x $2,450) = $234,112.73 ($75,887.27 under cap, PASS).

Engineering Conclusion: GO — Building A2 wind lateral package satisfies all structural, geometric, serviceability, trade-standardisation, mesh-convergence, cost-cap, and submittal requirements with >= 5% margin on all governing limits.