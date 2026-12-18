ENGINEERING TRANSMITTAL MEMO — DC-2 HELENA DATA CENTRE, BUILDING A: ROOF DECK DESIGN

Deliverable packaged and verified at:
  /filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip

Root contents of submission.zip:
  1. deck_design.xlsx          (sheets: Zones, DesignBasis, Drifts, CalcSummary, Diaphragm, BOM; evaluated values only)
  2. roof_deck_plan.dxf        (feet, grid coordinates 1-9 / A-G; layers S-DECK-ZONE, S-DECK-TEXT, S-FRAMING, S-OPENING)
  3. constraint_register.xlsx  (sheet: Register; 115 atomic, single-document governing requirement rows)
  4. design_basis.md           (narrative covering document precedence, snow/seismic basis, FEA, and zoning decisions)

------------------------------------------------------------------------
1. GOVERNING DOCUMENT PRECEDENCE & CONFLICT RESOLUTION
------------------------------------------------------------------------
Per Document Transmittal T-118 (01 Aug 2026), Owner's Basis of Design OBD-DC2-A Rev A (31 Jul 2026), and Model Note DC2-A-STR Rev C (31 Jul 2026):
  - Structural Design Criteria: EOR-DC-RD-01 Rev 2 governs; Rev 1 is withdrawn (Rev 2 enforces unreduced Lr = 20 psf on deck, 4-direction windward + leeward drifts, 20% flat-roof snow in seismic weight when pf > 30 psf, computed diaphragm classification, and >= 36/7 + >= 3 sidelaps/span on perimeter and opening-edge zones).
  - Geometry of Record: IFC4 model DC2-A-STR Rev C (authored in mm; 1 ft = 304.8 mm) and A-201 Rev C / M-401 Rev C govern; A-201 Rev B is withdrawn. SCR-N is at centerline y = 164.0 ft (south face y = 163.67 ft, h = 6 ft); SCR-E is at x = 215.67..216.33 ft, y = 24..144 ft, h = 7 ft; MEP-PH-1 is [60,180] x [60,120] ft, h = 12 ft; 12 RTUs (RTU-1..12) are included and adjacent DC-1 Building B rows (DC1-RTU-11, DC1-EF-3) are excluded.
  - Ground Snow Load: SNOW-2026-014 Rev 0 (AHJ-accepted 28 Apr 2026) governs with pg = 63 psf (RC II, 50-yr MRI, elev. 4,880 ft); single-station Canyon Ferry CSV (34 psf at 3,830 ft) is supporting data only.
  - Seismic Hazard: USGS ASCE 7-22 (Risk Category III, Site Class D) governs with SDS = 0.44, SD1 = 0.24, SDC D; 2019 preliminary ASCE 7-16 RC II Site Class C JSON is rejected.
  - Procurement & Product Rules: NORDECK B-36 (2026 Edition) governs (Hall A 2019 Butte archive Cascade C-30 is non-governing/discontinued). Per OBD-DC2-A Sec. 5 (<= 9-week lead time) and Deck_Stock_Availability_2026-07, gages 22 (2 wk), 20 (3 wk), and 18 (4 wk) are available; 16 gage (14-week mill order) is unavailable and excluded. Per Catalogue Cl. 6.4, button punch (BP) is permitted only on 20 gage and thinner (prohibited on 18 gage).
  - Code Overlay: UFC 3-301-01 (Change 6) Table E-1 Item 51 (Lo = 20 psf), Sec. 2-4.5/1608.2.3 (RC II snow study), Sec. 3-4.1 (obstruction snow buildup), Sec. 2-4.2/1604.3.1 (L/240 deflection); thermal effects excluded per AHJ agreement (OBD Sec. 9); no structural deck over framed openings RO-1, RO-2, RO-3 (29 CFR 1926.754(e)(3) for temporary covers).

------------------------------------------------------------------------
2. VERIFIED DESIGN BASIS & BENCHMARK DRIFTS
------------------------------------------------------------------------
DesignBasis (all 17 keys):
  PG_PSF = 63.0, CE = 0.90, CT = 1.00, IS = 1.10, PF_PSF = 43.66, GAMMA_PCF = 22.19 (hb = 1.968 ft),
  LR_PSF = 20.0 (At = 18 sf <= 200 sf -> R1 = 1.0), QH_PSF = 29.93, A_ZONE_FT = 12.8 (2a = 25.6 ft),
  SDS = 0.44, IE = 1.25, R = 3.25 (Cs = 0.16923 inside [0.110, 0.220]),
  W_SEISMIC_PSF = 26.73 (18.0 dead + 0.20 * 43.66 snow), FPX_KIP = 195.43 (over 43,200 sf; also checked at net 191.41 kip),
  WIND_X_KIP = 118.0, WIND_Y_KIP = 152.0, DIAPHRAGM_CLASS = semi-rigid.

Drifts (running from face outwards):
  MEP-PH-1 face W (leeward, lu=120 ft):      peak = 104.28 psf | band = 60.00 to 41.20 ft
  SCR-N    face S (windward, lu=163.67 ft):  peak =  89.46 psf | band = 163.67 to 147.54 ft
  PARAPET  face N (windward, truncated 8hc): peak =  34.01 psf | band = 179.33 to 167.07 ft
  RTU-1    face E (windward, lu=204 ft):     peak =  98.17 psf | band = 36.00 to 53.70 ft

Net roof deck coverage on 6 ft x 6 ft module:
  Gross = 1,200 cells (43,200 sf). Framed openings void 28 cells (1,008 sf):
    RO-1 [96,108] x [48,60] (4 cells), RO-2 [132,144] x [120,132] (4 cells), RO-3 [180,210] x [60,80] -> voids [180,210] x [60,84] (20 cells).
  Decked area = 1,172 cells = 42,192 sf, covered 100% with zero overlaps and zero opening intrusion.

------------------------------------------------------------------------
3. OPTIMIZED ROOF DECK ZONING & INSTALLED COST
------------------------------------------------------------------------
Constructability compliance (EOR-DC-RD-01 Rev 2 Cl. 10.2–10.6):
  2 gages (<= 2), 3 attachment patterns (<= 3), 3 zones (<= 12), 14 axis-aligned rectangles (<= 14), all on 6 ft module.

  Z1: 18 gage | 36/9 HX-12 | SCREW-10 @ 5/span | G' = 45.6 kip/in | phi*Sn = 1,225.7 plf | w_allow = 177.0 psf | u_cap = 119.8 psf
      Area = 9,720 sf (2 rectangles: West [0,24]x[0,180], East [210,240]x[0,180])
      Governing scenario = S04 (D/C = 0.909; grav 160.9/177.0 psf, shear 1,014.5/1,225.7 plf, uplift 94.9/119.8 psf)

  Z2: 18 gage | 36/7 HX-12 | SCREW-10 @ 3/span | G' = 26.8 kip/in | phi*Sn =   742.7 plf | w_allow = 177.0 psf | u_cap =  93.1 psf
      Area = 17,928 sf (8 rectangles covering MEP-PH-1 exterior drift ring, SCR-N, RTU bands, and opening edges)
      Governing scenario = S02 (D/C = 0.909; grav 160.9/177.0 psf, shear 647.5/742.7 plf, uplift 67.9/93.1 psf)

  Z3: 22 gage | 36/9 HX-12 | BP @ 4/span       | G' = 17.6 kip/in | phi*Sn =   521.5 plf | w_allow = 106.0 psf | u_cap =  74.5 psf
      Area = 14,544 sf (4 rectangles: South [24,210]x[0,24], North [24,210]x[168,180], West-inner [24,36]x[48,132], MEP core [66,180]x[60,120])
      Governing scenario = S04 (D/C = 0.926; grav 98.2/106.0 psf, shear 481.2/521.5 plf, uplift 68.7/74.5 psf)

Coupled lateral FEA results (41 x 7 pure-shear-panel + axial-bar + braced-frame-spring model):
  S05 (Wind X):             max_q =   391.3 plf | defl = 0.504 in | chord = 11.55 kip | coll = 15.42 kip | semi-rigid
  S06 (Wind Y):             max_q =   731.5 plf | defl = 1.032 in | chord = 23.23 kip | coll = 16.24 kip | semi-rigid
  S07 (Seismic X):          max_q =   638.1 plf | defl = 0.806 in | chord = 19.36 kip | coll = 27.18 kip | semi-rigid
  S08 (Seismic Y):          max_q = 1,014.5 plf | defl = 1.318 in | chord = 30.23 kip | coll = 20.84 kip (2x = 41.68 kip) | semi-rigid
  S10 (Seismic X, Omega_0): max_q =   638.1 plf | defl = 0.806 in | chord = 19.36 kip | coll = 54.36 kip (<= 58.0 kip) | semi-rigid

Stiffness-tailoring insight: Uniformly stiff decks (G' >= 26.8) push S10 amplified collector force on Grid A to 60.1–61.7 kip (> 58.0 kip bolted splice), while uniformly soft decks (G' <= 20.8) fail the 1.60 in deflection limit in S08. Pairing stiff end bands Z1 (G' = 45.6, extending to x = 24 ft just west of BF-X1) with soft 22-gage Z3 (G' = 17.6) on the South perimeter and MEP core lowers S10 amplified collector demand to 54.36 kip (D/C = 0.937) while holding S08 deflection to 1.318 in (D/C = 0.824) and chord force to 30.23 kip (D/C = 0.796).

BOM & Installed Cost (Cost Plan CP-RD-2026):
  deck area 18 gage = 27,648 sf ($122,204.16) | deck area 22 gage = 14,544 sf ($44,359.20)
  support fasteners = 19,104 ea ($25,790.40)
  sidelap connectors = 8,920 ea (5,688 SCREW-10 = $6,541.20; 3,232 BP = $1,034.24)
  indirects = 3 zones ($2,700) + 14 rects ($3,640) + 2 gages ($9,600) + 3 patterns ($4,200) = $20,140.00
  Total Installed Cost = $220,069.20

------------------------------------------------------------------------
4. VERIFICATION SUMMARY & GO/NO-GO CONCLUSION
------------------------------------------------------------------------
Independent end-to-end verification from the unpacked output/submission.zip confirmed 7/7 gates:
  - Zip root contents, workbook schemas, headers, and zero uncached formula / None cells: PASS.
  - All 10 scenarios (S01–S10) and all 1,172 decked cells verified with worst-case D/C = 0.937 (>= 6.3% safety buffer across gravity strength, L/240 deflection, end reaction, C&C uplift, diaphragm shear, 1.60 in deflection, 38.0 kip chord splice, and 58.0 kip amplified collector splice; regularisation spring fraction = 0.034% << 2.0%), verified across polar, wall-couple, and load-ramp torsion modes and both gross/net Fpx: PASS.
  - Visual CAD QA of roof_deck_plan.dxf confirmed all 14 zone polylines, non-overlapping zone labels on S-DECK-TEXT inside their zones, trimmed joists on S-FRAMING, framed openings RO-1/RO-2/RO-3 on S-OPENING, braced frames, and legible schedule: PASS.
  - constraint_register.xlsx audited: 115 rows (<= 150), zero superseded/non-governing citations, zero multi-document rows, zero rows exceeding 8 numbers: PASS.
  - Cross-deliverable numerical reconciliation across XLSX, DXF, Register, and design_basis.md: PASS.

Engineering Conclusion: GO — the Building A roof deck design is complete, code-compliant, constructible, procurement-ready, and cost-optimized at $220,069.20.