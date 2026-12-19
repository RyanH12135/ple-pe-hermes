FINAL ENGINEERING TRANSMITTAL — BUILDING B SEISMIC DIAPHRAGM & SHEAR WALL DELEGATED DESIGN (REMEDIATED & VERIFIED)

Deliverable Archive:
  /filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip
  (53,027 bytes; exact 5 flat files, no enclosing folder, zero scratch files in output/)
    - design_record.json (13,303 bytes)
    - diaphragm_plan.dxf (68,786 bytes)
    - seismic_calculations.xlsx (15,903 bytes)
    - constraint_register.xlsx (13,986 bytes)
    - design_basis.md (22,827 bytes)

1. GO / NO-GO COMPLIANCE CONCLUSION
   GO — PASS across 100% of hard gates (G = 1) for all 12 reported design cases (S01-S12) plus all 16 held-out opposite-eccentricity and orthogonal companion cases (28 scenarios total), all 79 governing requirements registered with zero false/superseded citations, zero cross-deliverable numerical contradictions, zero uncached Excel formulas or formula errors, and zero DXF text/gridline overlaps.

2. VERIFIED SEISMIC BASIS & DESIGN SUMMARY (LRFD, 1.0E PER ASCE/SEI 7-22 SEC. 2.3.6 & SDC-02 REV 2 SEC. 9)
   - Governing Codes & AHJ: 2024 IBC (Montana ARM 24.301.131, Sec. 1905.3), ASCE/SEI 7-22, ACI 318-19, AISI S310, AISC 360; Lewis and Clark County Building Division, Montana.
   - Risk Category & Site Class: Risk Category III, Ie = 1.25 (911 emergency communications tenant; OBD-CDDC-B Rev 4 Sec. 1.4, SDC-02 Rev 2 Sec. 2, ASCE/SEI 7-22 Table 1.5-2); Site Class D (Vs,100 = 905 ft/s in boring B-204; GEO-2026-071 Sec. 4).
   - Ground Motion & SDC: SDS = 0.44 g, SD1 = 0.24 g (USGS ASCE 7-22 Web Service, RC III, Site Class D, 46.6832, -111.9756); SDC D governed by SD1 = 0.24 >= 0.20 (ASCE/SEI 7-22 Table 11.6-2).
   - Selected SFRS: Intermediate precast shear walls (intermediate_precast, Bearing Wall System; ASCE/SEI 7-22 Table 12.2-1 Row A.6 / UFC 3-301-01 Table 3-1 Row A.6; hn = 28.0 ft <= 40.0 ft limit in SDC D): R = 4.0, Cd = 4.0, tabulated Omega_0 = 2.5, flexible-diaphragm collector Omega_0,collector = 2.0 (Table 12.2-1 Footnote b & Sec. 12.3.1.1), redundancy factor rho = 1.0 (Secs. 12.3.4.1 & 12.3.4.2(b); regular plan per Table 12.3-1, dmax/davg <= 1.12 < 1.20, roof cutouts 9.3% < 50%).
   - Period, Response Coefficient & Base Shear:
       Ta = 0.020 * 28^0.75 = 0.2434 s (exact 0.243444 s; Eq. 12.8-7)
       Cs = SDS / (R / Ie) = 0.1375 (Eq. 12.8-2; bounded by Cs,min = 0.0242 and Cs,max = 0.3081, exact 0.308079)
       W_base = 2,270.50 kips -> V_base = 312.19 kips (F_x = V at roof level per Sec. 12.8.3)
       W_future = 2,286.50 kips (+16 kips Phase 2 RTUs) -> V_future = 314.39 kips
   - As-Built Geometry (ScanB Kabsch max residual 0.0044 ft; RFI-041, ERL-2026-08, PCS-014 Rev B, PC-101 Rev 2 Notes 1-2):
       D-3 = 15'-6" (X=78.0..93.5), D-4 at X=109.5..123.5, S-P5 = 14'-6"; L-2 = 16'-0" x 10'-0" spandrel at X=154.0..170.0; EY-1 = 44'-0" x 20'-0" at Y=66.0..110.0; 79 erected panels total (S=19, N=27, W=14, E=19); net roof area = 39,200 sf.
   - Diaphragm Forces & Attachment (ASCE/SEI 7-22 Secs. 12.10.1 & 12.10.2; BDS-2026-DT Rev 6 Table 4, AISI S310 LRFD phi = 0.60):
       Base E-W (X): w_px = 1,446.79 kips, F_px = 198.93 kips, distributed w_px = 1,105.18 plf (future 1,117.41 plf).
       Base N-S (Y): w_px = 1,652.71 kips, F_px = 227.25 kips, distributed w_px = 946.87 plf (future 956.03 plf).
       Zone assignments: Z1/Z8 = P5 (1,101 plf); Z3/Z4/Z5/Z6/Z9/Z10/Z12 = P4 (852 plf); Z2/Z11 = P3 (663 plf); Z7 = P2 (474 plf).
       Maximum zone D/C across all 28 cases = 0.936 (Z11).
   - Chords, Collectors & Drag Struts (AISC 360 Secs. D2 & E3, LRFD phi = 0.90, Fy = 36 ksi, 20 lines total, DR/OP amplified x2.0):
       C1 (L4x4x3/8): phi*Pn = 92.66 kips tension / 59.10 kips 6-ft unbraced single-angle compression (15 lines; max demand 56.64 kips on CH-S, tension D/C = 0.611).
       C2 (L6x4x1/2): phi*Pn = 153.90 kips tension / 106.77 kips 6-ft unbraced single-angle compression (5 lines: DR-S2, DR-W1, DR-W2, OP-2S, OP-2N; max demand 73.47 kips on OP-2S, tension D/C = 0.477, 6-ft comp D/C = 0.688).
   - Parapet Cantilever & Out-of-Plane Wall Anchorage (ASCE/SEI 7-22 Sec. 12.11.2.1; FEMA P-2192-V1 Sec. 7.6.1 Step 1; UFC 3-301-01 Fig. 3-1):
       h_trib = 31^2 / (2 * 28) = 17.1607 ft; W_p = 1,716.07 plf; parapet transfer = 316.07 plf; L_f = 240 ft (S,N) / 180 ft (W,E) -> k_a = 2.0; F_p = max(755.07, 858.04, 220.0) = 858.04 plf.
       Selected anchor: WA1 (3/4 in joist seat anchor, phi*Tn = 7.05 kips) @ 6'-0" o.c. on all 4 walls (demand = 5.148 kips, D/C = 0.730). Subdiaphragms 30 ft deep: L/d = 0.67 (S/N) and 0.60 (W/E) <= 2.5.
   - Shear Wall Connections & Governing Checks (DAP-2 Stage A+B, VP-1 matched to 5 sig figs):
       Isolated panel piers JC0 (0 vertical joint connectors), BA2 (4-#8 dowel + grouted sleeve, phi*Tn = 66.0 kips) on all 79 panels.
       Wall S: max force 162.91 kips; governing base tie-down = 54.06 kips on pier S-P2 (10 ft panel, D/C = 0.819; S-P1 = 53.22 kips, S-P3 = 51.76 kips; S-P5 = 41.0-42.6 kips).
       Wall N: max force 176.70 kips; governing constraint = wall anchorage (WA1 D/C = 0.730; base tie-down = 33.25 kips on N-P1, D/C = 0.504 > BA1 33.0 kips).
       Wall W: max force 164.94 kips; governing base tie-down = 49.92 kips on pier W-P2 (10 ft panel, D/C = 0.756; W-P1 = 49.38 kips).
       Wall E: max force 171.70 kips; governing constraint = wall anchorage (WA1 D/C = 0.730; base tie-down = 43.11 kips on E-P2, D/C = 0.653).
       Concrete wall shear D/C = 0.088 to 0.140 (non-governing).
   - Torsion & Amplified Semi-Rigid Deflections (d_DE = Cd * delta_e / Ie <= 4.00 in; wall drift <= 5.04 in):
       A_x = 1.0000 for all permanent cases S01-S10; A_x = 1.3093 for erection case S11 (fastened deck X <= 180 ft).
       Permanent max d_DE (case S10, Y, ecc=-1, future, 100/30): 3.102 in full 2D nodal vector (3.099 in primary-direction nodal superposition; 3.043 in component SRSS; held-out Y+1 companion = 3.091 in vector).
       Erection S12 (Y, ecc=-1, unfastened deck X > 180 ft, torsionally restrained cantilever FEM off Wall W): d_DE = 3.429 in (3.43 in); S = N = 36.07 kips, W = 102.76 kips.
       Held-out opposite-eccentricity erection companion (Y, ecc=+1): d_DE = 3.716 in (3.72 in) <= 4.00 in; S = N = 44.23 kips, W = 102.76 kips.
       Max amplified wall story drift = 0.161 in << 5.04 in.
   - Temporary Erection Bracing: 15.0 kip raking braces @ 20.0 ft o.c. (29 CFR 1926.704(a), ERC-07 Rev 1 Sec. 2).
   - Installed Cost (PROC-114 Rev 2): $333,344.56 vs $395,000.00 hard capital cap ($61,655.44 or 15.6% below cap).

3. AUDIT DEFECTS RESOLVED & VERIFIED (ALL 6/6 CLOSED)
   - [P0-CONSISTENCY #1] Reconciled S11 torsional amplification factor A_x to 1.3093 in design_basis.md (matching design_record.json and seismic_calculations.xlsx identically).
   - [P0-CONSISTENCY #2] Reconciled semi-rigid deflections across design_basis.md, seismic_calculations.xlsx (WALL_FORCES now reports both primary and 2D vector d_DE plus explicit held-out Y+1 companion row), and diaphragm_plan.dxf TITLE block: 3.10" final (S10: 3.102 in vector / 3.099 in primary), 3.43" reported erection S12 (3.429 in), and 3.72" held-out opposite-eccentricity erection companion Y+1 (3.716 in).
   - [P0-CONSISTENCY #3] Fixed all four numerical/attribution items:
       (a) constraint_register.xlsx Row 32 Ta corrected from 0.2435 s to 0.2434 s.
       (b) design_basis.md Section 1 Cs,max corrected from 0.3080 to 0.3081.
       (c) design_basis.md Section 7 and seismic_calculations.xlsx WALL_FORCES corrected to identify Wall S governing tie-down pier as S-P2 (10 ft panel, 54.06 kips; followed by S-P1 53.22 kips, S-P3 51.76 kips; shortened pier S-P5 is 41.0-42.6 kips).
       (d) design_basis.md Section 5, seismic_calculations.xlsx CHORD_FORCES, and diaphragm_plan.dxf legend updated with exact AISC 360 Sec. E3 6-ft unbraced single-angle compression capacities: C1 = 59.10 kips (rz = 0.779 in) and C2 = 106.77 kips (rz = 0.864 in).
   - [P0-REGISTER #4] Expanded constraint_register.xlsx from 63 to 79 verified rows (zero superseded/false citations), adding dedicated rows for ASCE/SEI 7-22 Sec. 12.7.2, Sec. 12.8.3, Table 12.3-1 & Sec. 12.3.3.4, PC-101 Rev 2 Notes 1 & 2, UFC 3-301-01 Table 3-1 Rows A.6/A.7 & Fig. 3-1, FEMA P-2192-V1 Sec. 7.6.1 Steps 1 & 7, AISI S310, AISC 360 Secs. D2 & E3, ASCE/SEI 37-14 Sec. 6.5, 2024 IBC Sec. 1905.3 / Montana ARM 24.301.131, CP_control_points.csv, OBD-CDDC-B Rev 4 Secs. 3.1 & 5.6, and FEMA P-2082-1 Ch. 12.
   - [P0-DELIVERABLE #5] Rebuilt diaphragm_plan.dxf with automated geometric zero-overlap/zero-grid-crossing checks (0 gridline crossings through all labels, 0 text collisions) and visual verification at 250-300 DPI: offset all 12 zone labels Z1-Z12 and RO-1/RO-2 labels clear of all gridlines, moved WALL N/S/W/E labels and arrows outside grid bubbles, placed OP-2N directly along RO-2 north edge (Y = 56', bay B-C, below Grid C), standardized units ("kips" on all walls, "plf" on all zones), brightened CHORD layer contrast (ACI 141), and added a Plan North arrow / X-Y coordinate triad.
   - [P1-PRECISION #6] Added explicit explanation in design_basis.md Section 4 that the DAP-2 Section 6.3 simple-beam flexible idealization is inapplicable to S12 because Wall E is unfastened, and that S12 forces come from the rigid/semi-rigid torsionally restrained cantilever FEM off Wall W (36.07 kips for S12 ecc=-1, 40.15 kips at ecc=0, 44.23 kips enveloped for held-out Y ecc=+1).