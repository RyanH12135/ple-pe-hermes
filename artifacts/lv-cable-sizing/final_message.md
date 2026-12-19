FINAL ENGINEERING TRANSMITTAL — PROJECT P-4210, BUILDING 4210 CONSOLIDATED SUPPORT FACILITY
Low-Voltage Wire Schedule Package (Sheet E-621) — Round 2 Remediation Complete

Deliverable Archive (Verified Clean, 5 Top-Level Files, Zero Scratch Files in output/):
  /filesystem/electrical__lv_cable_sizing__blind/output/submission.zip (50,477 bytes)
    1. wire_schedule.csv         (8,864 bytes; 32 circuits x 27 required columns)
    2. E-621_wire_schedule.dxf   (36,651 bytes; contract schedule sheet E-621, Rev C)
    3. calc_book.xlsx            (9,168 bytes; front_sheet 28x5, duct_assignment 12x3, cost_ledger 7x6; 0 formulas)
    4. design_basis.md           (18,955 bytes; opening JSON block + full engineering Basis of Design)
    5. constraint_register.xlsx  (22,684 bytes; 139 atomic one-requirement rows across 18 source document families; 0 formulas)

1. ROUND 2 AUDIT DEFECTS RESOLVED AND VERIFIED

  [P0-DELIVERABLE] E-621_wire_schedule.dxf visual layout, font resolution, border containment, and layer contrast:
    - Changed text style MONO font from unavailable cour.ttf to DejaVuSansMono.ttf (verified true monospace: identical character advance 0.82585*h across digits and letters, zero proportional fallback).
    - Rebuilt the 27-column fixed-width single-line TEXT schedule (1 header row on E-HDR + 32 circuit rows on E-TEXT, 261 characters per row, height = 1.56, starting at x = 5.50). Verified via ezdxf.fonts.fonts.make_font("DejaVuSansMono.ttf", 1.56) that every single line has exact width 336.25 units, ending at x = 341.75 inside the x = 356.00 right table border (14.25 units clean right margin) and x = 360.00 outer sheet border.
    - Changed layer G-NOTE color from ACI 5 (dark blue) to ACI 7 (white/black adaptive, matching project drawings G-001 and E-601).
    - Rendered the final unmodified E-621_wire_schedule.dxf directly through ezdxf PyMuPdfBackend (white and dark CAD backgrounds, zero font overrides) and visually verified via inspect_image across full-sheet and zoomed left/right/bottom crops: exact vertical alignment across all 27 columns from header through SE-1, strict right-border containment with clear whitespace margin, crisp legibility, and high-contrast ACI 7 abbreviations and notes.

  [P1-PRECISION] Numerical and XML precision fixes:
    - design_basis.md (Section 4, line 130): Clarified SE-1 heat-loss reduction for 6 x 500 kcmil CU vs 5 x 600 kcmil CU as -30.5% in I^2 and -19.6% net I^2*R heat loss per duct (from 29.72 W/m to 23.91 W/m at 90 C, accounting for higher Rac of 500 kcmil CU at 0.0278 vs 0.0240 ohm/kft).
    - constraint_register.xlsx (REQ-126, Row 127): Updated resolution to exact verified conduit fills: "(max 19.2% in DB-2, 16.0% in interior RSC, 9.8% in DB-1; B-07 = 10.2%)" (removing stale 17.8%).
    - calc_book.xlsx (cost_ledger, xl/worksheets/sheet3.xml): Eliminated IEEE-754 XML float artifacts in cells F2 and F5 (80949.46000000001 -> 80949.46; 9671.700000000001 -> 9671.7). Verified zero IEEE-754 float artifacts and zero formulas across all sheets in both workbooks.

2. VERIFIED ENGINEERING DESIGN BASIS AND COMPLIANCE SUMMARY (32/32 CIRCUITS PASS)

  Codes of Record & Precedence:
    - Adopted by: UFC 1-200-01 DoD Building Code (1 Sep 2022, Change 4, 17 Dec 2024).
    - IBC 2024 Edition (UFC 1-200-01 1-6.1); NFPA 70 (NEC) 2023 Edition (UFC 3-501-01 1-9, Sheet G-001 Note 3).
    - Governing criteria: UFC 3-501-01 (27 Nov 2024), UFC 3-520-01 (16 Jan 2025), NSA-WR EDS-26 Rev 4 (12 Jun 2026), Contract Specs 26 05 19 / 26 05 33 / 26 24 16. Most restrictive requirement governs; where EDS-26 Rev 4 is silent, UFC governs.
    - Superseded / non-BOD explicitly excluded: EDS-26 Rev 2, E-601 Rev A, Meridian Cable MC-BW-2025, E-401 power-limited fire alarm circuits.

  Environmental Basis & Provenance:
    - Outdoor design dry-bulb: 42 C (NOAA USW00003145 peak DLY-TMAX-NORMAL 106.8 F = 41.56 C rounded up per EDS-26 5.4).
    - Roof cable tray CT-R1 ambient: 46 C (42 C + 4 K per EDS-26 5.4 and M-501-C Note 2), solar irradiance S = 1030 W/m2, alpha_s = 0.6, h = 14.0 W/(m2.K).
    - Earth ambient at duct-bank depth: 27.45 C (NOAA annual mean DLY-TAVG-NORMAL 76.00 F = 24.45 C + 3 K per EDS-26 5.3.2; incomplete Apr-Jun probe log 22.1-28.4 C in GEO-4210-T 2.4 rejected).
    - Thermal resistivities: 0.60 K.m/W fluidised thermal backfill surrounding both duct banks (GEO-4210-T 2.2; native SP-SM 0.95 K.m/W in 2.1 rejected); 0.55 K.m/W red-dyed encasement concrete (GEO-4210-T 2.3).
    - Interior space ambients (M-501-C): 45 C in Mechanical Room 121 and Fire Pump Room 105; 40 C in ceiling return plenum and Building 4212 shop.

  Ampacity, Duct-Bank Thermal Design, and Cable Tray:
    - Basis: Calculated under engineering supervision per NFPA 70 (2023) Article 310 (310.14(B)), EDS-26 5.1: Cascadia Wire 2026-1 Section 4.1 heat balance for raceway and roof tray, and Neher-McGrath per EDS-26 5.3 at 100% load factor (UFC 3-501-01 3-2.3.3) for duct banks.
    - DB-1 assignment (10 of 12 ducts available; D11 owner reserve and D12 existing site lighting untouched): SE-1 (6 x 500 kcmil CU, 4/0 CU EGC) in D1, D2, D5, D6, D9, D10; F-10 (2 x 500 kcmil AL, #1 CU EGC) in D4, D8; empty buffer ducts D3, D7. Max mutual heating rise dT_m = 31.09 K at D6 -> SE-1 ampacity = 348.11 A/set (2,088.7 A >= 2,000 A bus); F-10 = 302.25 A/set at D8 (604.5 A >= 600 A).
    - DB-2 assignment (3 of 4 ducts available; E4 communications reserve untouched): F-05 (3 x 600 kcmil AL, 250 kcmil CU EGC) in E1, E2, E3; max dT_m = 1.54 K at E1; 75 C lug-capped ampacity = 336.0 A/set (1,008.0 A >= 400 A).
    - Roof tray CT-R1 (F-04, F-12, F-08, F-13): All 4/0 AL (171.93 A/set at 46 C, 1030 W/m2, N = 18 CCC); single-layer OD sum = 12.206 in incl. 6 EGCs (10.404 in phase-only) <= 16.200 in (90% of 18 in usable width).
    - Termination temperature limits: 60 C for OCPD <= 100 A, 75 C for OCPD > 100 A, and 60 C listed lug rating at LP-1 governing F-07 (3 x 500 kcmil AL at 263.0 A/set = 789 A >= 781.25 A).

  Voltage Drop Allocation:
    - Start point: T-1 secondary lugs (WRPU-2026-0412; UFC 3-501-01 3-2.7.4.2); transformer_reset = false across K-13 and DP-3 (UFC 3-501-01 3-2.7.4.5.3).
    - SE-1 VD load: 1,600 A main service OCPD rating per EDS-26 2.3 (1.043% VD).
    - Maximum feeder chain VD: 2.777% at ATS-1 (<= 3.0% limit); LP-1 chain = 2.749%; DP-3 chain = 2.581%; MCC-1 chain = 2.575%.
    - Maximum branch circuit VD: 2.347% at B-17 (<= 3.0% limit).
    - Maximum total cumulative VD: 4.928% at B-17 (<= 5.0% limit); all 32 circuits comply.
    - Fire pump F-03 (NFPA 70 Art. 695): 1.339% cumulative at 96 A FLA (<= 5.0%); 2.713% cumulative at 543 A LRA (3.067% adding LRA onto SE-1; <= 15.0%).

  Raceways, EGC, and Standardisation:
    - Conduit/duct fill: max 19.15% in DB-2 (F-05), 15.99% in interior RSC (F-09), 9.80% in DB-1 (SE-1), B-07 = 10.24% (all <= 40%). Minimum 3-phase jam ratio = 4.247 (outside 2.8-3.2).
    - EGC compliance: 32/32 circuits pass NFPA 70 Table 250.122, 250.122(B) proportional upsizing (including #6 CU on B-07 and 250 kcmil CU on F-05), and 250.122(A) under both Cascadia PDF and CSV cmil tables.
    - Large conductor standardisation (EDS-26 3.4.2): 4 distinct phase sizes > #1 AWG (4/0, 300, 500, 600 kcmil) and 5 size-material pairs (<= 5 limit).

3. RECONCILED INSTALLED COST LEDGER (100% EXACT PENNY AGREEMENT ACROSS ALL FILES)

  Line                                       Qty     Unit      Material (USD)   Labour (USD)   Total (USD)
  Phase conductors (before -6% break)     30,251       ft           60,617.23      20,332.23     80,949.46
  Copper EGCs (before -6% break)          10,637       ft           14,486.94       4,133.08     18,620.02
  Campus quantity break (-6%, >=38k ft)   40,888       ft           -4,506.25      -1,467.92     -5,974.17
  Terminations (both ends)                    90  set-end            5,140.92       4,530.78      9,671.70
  Interior raceway (RSC)                   4,257       ft           21,462.60      26,253.00     47,715.60
  TOTAL INSTALLED PACKAGE                                           97,201.44      53,781.17    150,982.61

4. GO / NO-GO CONCLUSION

  GO — RELEASE FOR FINAL SUBMISSION. All Round 1 and Round 2 audit defects are resolved and independently verified via deterministic Python checks and visual CAD inspection. Every hard gate passes across 100% of the 32 circuits with exact cross-deliverable numeric reconciliation.