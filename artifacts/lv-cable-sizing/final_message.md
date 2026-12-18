ENGINEERING TRANSMITTAL — PROJECT P-4210 (BUILDING 4210 CONSOLIDATED SUPPORT FACILITY)
Low-Voltage Wire Schedule Package — Round 1 Remediation & Reconciliation Complete
Deliverable Package: /filesystem/electrical__lv_cable_sizing__blind/output/submission.zip (58,032 bytes; 5 top-level files; zero scratch files in output/)

OVERALL COMPLIANCE VERDICT: PASS (GO — 100% hard gates satisfied across all 32 circuits and all conservative sensitivity variants; G = 1)


1. DELIVERABLE PACKAGE CONTENTS (5 FILES IN output/submission.zip)
   - wire_schedule.csv          32 circuits x 27 exact required columns (B-01..B-18, F-01..F-13, SE-1)
   - E-621_wire_schedule.dxf    IFC Contract Sheet E-621 (title block P-4210 / E-621, 32x27 schedule text entities, complete ABBREVIATIONS, General Notes 1-7; visually verified via rendered PNG)
   - calc_book.xlsx             3 exact sheets (front_sheet: 40 params, duct_assignment: 11 rows, cost_ledger: 8 rows); 0 formulas, 0 uncached None values, 0 formula errors
   - design_basis.md            Opening fenced JSON block + full engineering narrative, 100% reconciled with CSV, DXF, and Excel
   - constraint_register.xlsx   111 single-requirement rows across exact 9 required columns; 0 formulas; 0 multi-value list hazards


2. RESOLVED AUDIT DEFECTS (ALL 4 DEFECTS CLOSED & VERIFIED)

   Defect 1 [P0-MARGIN-RISK] — Circuit F-10 Neher-McGrath Cliff Eliminated
   - Change: Upsized F-10 (MSB-1 to ATS-1, DB-1 ducts D4, D8) from 2x 500 kcmil AL to 2x 350 kcmil CU (#1 CU EGC per Table 250.122).
   - Verified F-10 Performance:
       Base (L=44.8 in, Dc=OD-2*t_ins, Ta_e=27.4464 C): I_nm(D8)=332.90 A, capped at 75 C termination = 332.00 A/set -> 664.00 A total >= 600.0 A (D/C = 0.9036, +10.7% margin).
       Conservative Variant (L=y_i, Dc=sqrt(cmil)/1000, Ta_e=27.4642 C): 331.02 A/set -> 662.04 A total (D/C = 0.9063).
       Worst-Case Rounding (L=y_i, Dc=sqrt(cmil)/1000, Ta_e=28.0 C): 328.78 A/set -> 657.57 A total (D/C = 0.9125).
       Voltage Drop: drop_v = 7.243 V (1.509%), cumulative VD = 2.552% <= 3.0% feeder limit.
       Hardware/Fill/Jam: Fits ATS-1 2x 500 kcmil 75 C lugs; 5 in EPC-40 fill = 6.95% <= 40%; jam ratio = 6.89 (outside 2.8-3.2).
   - Coupled SE-1 Improvement (6x 500 kcmil CU in D1, D2, D5, D6, D9, D10):
       DB-1 max mutual heating rise drops from 31.09 K to 29.98 K (at D6).
       SE-1 Base ampacity rises from 348.11 A/set (2088.67 A, D/C=0.9575) to 354.21 A/set (2125.28 A total >= 2000 A, D/C=0.9411, +6.26% margin).
       SE-1 Worst-Case Rounding (Ta_e=28.0 C, L=y_i, Dc=cmil): 349.33 A/set (2095.96 A total, D/C=0.9542).
   - Standardization Check (EDS-26 Rev 4 Section 3.4.2):
       5 distinct phase sizes > #1 AWG (4/0, 300 kcmil, 350 kcmil, 500 kcmil, 600 kcmil) <= 5 limit.

   Defect 2 [P0-CONSISTENCY] — Exact DB-1/DB-2 Heat Loss (W_j) and Per-Duct dT_m Reconciled
   - Corrected all stale heat-loss and mutual-heating figures in design_basis.md, calc_book.xlsx, E-621 General Note 3, and constraint_register.xlsx from the verified Neher-McGrath solver (Rac at Tc = 90 C, LF = 1.0, rho_e = 0.60 K.m/W, rho_c = 0.55 K.m/W, Ta_e = 27.4464 C):
       DB-1 SE-1 (6x 500 kcmil CU, I_op = 288.67 A/set): W_j = 23.91 W/m per duct
         D1: 24.85 K (381.08 A) | D2: 26.05 K (374.99 A) | D5: 28.77 K (360.77 A)
         D6: 29.98 K (354.21 A, governing DB-1 max) | D9: 27.03 K (369.92 A) | D10: 27.98 K (364.95 A)
       DB-1 F-10 (2x 350 kcmil CU, I_op = 216.00 A/set): W_j = 18.20 W/m per duct
         D4: 20.54 K (I_nm = 341.93 A -> 332.00 A) | D8: 22.73 K (I_nm = 332.90 A -> 332.00 A)
       DB-1 Vacant Thermal Firebreak: D3, D7 empty; Reserved D11, D12 empty (zero load).
       DB-2 F-05 (3x 600 kcmil AL in E1, E2, E3; E4 reserved; I_op = 93.67 A/set): W_j = 3.59 W/m per duct; dT_m = 1.54 K (E1), 1.42 K (E2), 1.45 K (E3); capped at 75 C = 336 A/set (1008 A total).

   Defect 3 [P1-REGISTER] — Constraint Register Cleaned & Completed
   - Removed multi-value precision hazard CR-093 (which packed 9 OCPD-to-EGC pairs and duplicated CR-092).
   - Added 9 dedicated single-requirement rows (renumbered cleanly CR-001 through CR-111):
       UFC 1-200-01 clause 1-6.1 (adopts 2024 IBC)
       UFC 1-200-01 clause 2-27 (Chapter 27 Electrical directs to UFC 3-501-01 & UFC 3-520-01)
       WRPU-2026-0412 Service Availability (T-1 1500 kVA ownership at secondary lugs)
       WRPU-2026-0412 Voltage and Taps (nominal 480Y/277 V; taps fixed, not adjusted for VD)
       UFC 3-501-01 clause 3-2.7.4.4.2 (End-of-Line feeder length method)
       UFC 3-501-01 clause 3-2.7.4.4.3 (End-of-Line branch/receptacle length method)
       EDS-26 Rev 4 clause 5.3.3 (Db = sqrt(4/pi * W * H))
       Section 26 05 33 clause 3.5 (single-layer cable tray installation maintaining spacing)
       Section 26 24 16 clause 2.2 (procured equipment listed lug ratings and max terminal sizes are fixed)
   - Updated all resolution entries to match the final design (SE-1 2125.3 A, DB-1 max dT_m 29.98 K, 5 large sizes, max feeder chain 2.75%, Total $154,393.19).

   Defect 4 [P2-RUBRIC] — Sheet E-621 Abbreviations & IFC General Notes Updated
   - Added VOLT=System Voltage (V) and GOVERNING=Governing Constraint to the ABBREVIATIONS block (all 27 table headers now explicitly defined).
   - Updated rows F-10 and SE-1, General Note 3 (29.98 K, SE-1 W=23.91 W/m, F-10 W=18.20 W/m), and General Note 5 (5 large sizes <= 5).
   - Removed dollar pricing from IFC General Note 7, replacing it with Spec 26 05 19 §2.3 color coding and AL/CU lug execution notes.
   - Visually verified full sheet and zoomed bottom crop via rendered PNG: zero text overlaps, clipping, or right-edge overflow.


3. KEY DESIGN BASIS & RECONCILED COST SUMMARY
   - Codes of Record (G-001; UFC 1-200-01 Ch 4): IBC 2024, NFPA 70 2023 (via UFC 3-501-01), UFC 3-520-01, NSA-WR EDS-26 Rev 4 (most restrictive governs; Rev 2, E-601 Rev A, Meridian Cable, and E-401 excluded).
   - Environment & Provenance: Ta_out = 42 C (NOAA USW00003145), Ta_roof = 46 C (S = 1030 W/m2, alpha_s = 0.6, h = 14.0 W/(m2.K)), Ta_e = 27.45 C (366-day NOAA + 3 K; Apr-Jun field readings rejected), rho_e = 0.60 K.m/W (fluidized thermal backfill; native 0.95 K.m/W rejected), rho_c = 0.55 K.m/W, interior Ta = 45 C (Mech 121/FP 105) / 40 C (plenum/Bldg 4212).
   - Voltage Drop: Start point = T-1 secondary lugs (480 V nominal, no tap credit); transformer_reset = false (no reset at K-13 or DP-3 integral transformer); SE-1 VD load = 1600 A main OCPD per EDS-26 §2.3; max feeder chain = 2.749% <= 3.0% (LP-1 chain; F-10 chain = 2.552%); max branch = 2.347% <= 3.0% (B-17); max cumulative load VD = 4.928% <= 5.0% (B-17); Fire Pump F-03 = 1.339% running <= 5.0% and 2.71% (3.12% worst-case Z) locked rotor <= 15.0%.
   - Roof Tray CT-R1: N = 18 CCC (k_t = 1.90), single-layer sum OD = 12.206 in incl. EGCs (10.404 in phase-only) <= 16.20 in (90% of 18 in).
   - Reconciled Installed Cost Ledger (40,888 ft >= 38,000 ft -> -6% campus quantity break applied):
       Phase conductors (30,251 ft, gross):     Material  $64,805.29 | Labor $19,988.79 | Amount  $84,794.08
       Copper EGCs (10,637 ft, gross):          Material  $14,493.26 | Labor  $4,133.82 | Amount  $18,627.08
       Campus quantity break (-6%, 40,888 ft):  Material  -$4,757.91 | Labor -$1,447.36 | Amount  -$6,205.27
       Subtotal Conductors (net):               Material  $74,540.64 | Labor $22,675.25 | Amount  $97,215.89
       Terminations (90 set-ends):              Material   $5,020.92 | Labor  $4,440.78 | Amount   $9,461.70
       Interior RSC Raceway (4,257 ft):         Material  $21,462.60 | Labor $26,253.00 | Amount  $47,715.60
       Existing DB-1/DB-2 & CT-R1 (0 ft):       Material       $0.00 | Labor      $0.00 | Amount       $0.00
       TOTAL INSTALLED PACKAGE COST:            Material $101,024.16 | Labor $53,369.03 | Amount $154,393.19

4. REMAINING OPEN ITEMS: None. All verification checks, cross-deliverable reconciliations, and visual QA checks passed 100%.