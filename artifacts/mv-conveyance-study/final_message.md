FINAL ENGINEERING TRANSMITTAL — ROUND 1 REMEDIATION & OPTIMIZATION
Project: PCSFA 24-0117 (Solicitation FA4610-26-R-0031) — Pacific Crest Space Force Annex, 13.8 kV Site Distribution Conveyance Study
Deliverable Package: /filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip (73,046 bytes)
Archive Contents (zip root):
  - conveyance_study.xlsx (64,241 bytes; 11 template-compliant sheets; 574 live Excel formulas; 0 uncached formula cells; 0 formula errors)
  - conveyance_study_report.md (31,644 bytes; 100% numerically reconciled against evaluated workbook cells across all 34 alternatives and 7 recommended items)

VERDICT: PASS (All verified P0, P1, and P2 audit defects resolved; all hard gates G = 1 with D/C <= 0.95 across all 7 items)

1. SUMMARY OF RESOLVED AUDIT DEFECTS & PROACTIVE HARDENING

  (1) [P0-MARGIN-RISK] Manhole-to-Pavement 50-ft Exterior Wall Clearance (UFC 3-550-01 3-11.5.5 AF Note; PCSFA-IEDS 4.10; RFP 3.7):
      - Item C01: Consolidated from 2 manholes to 1 precast manhole C01-MH1 at (695.0, 708.0), eliminating the old C01-MH1 at (460.0, 708.0) that sat only 47.34 ft (exterior wall) from parking lot P-1. New C01-MH1 has 65.00 ft centerline / 60.34 ft exterior wall clearance to Mission Drive (D/C = 0.829), 75.69 ft centerline to P-1, 248.17 ft to fueling point FP-1 (>= 200 ft), and sits in dry Type B lean clay (B-3).
      - Item C03: Eliminated C03-MH1 entirely by routing (240.0, 700.0) -> (295.0, 932.0) -> (442.0, 932.0) -> (442.0, 960.0) (413.43 ft <= 600 ft) in 6 in Type EB-20 PVC concrete-encased ducts (1x2). Per literal UFC 3-550-01 3-11.6, neither SS-1 (Site Substation) nor CUP-1 SWG-C1 (13.8 kV switchgear) triggers the 200-ft limit; both 25-ft radius field long-sweep bends (76.66 deg and 90.00 deg) have tangents (19.77 ft, 25.00 ft) fully accommodated by straight legs (238.43 ft, 147.00 ft, 28.00 ft); single pull passes with T = 2,594.60 lb <= 4,200 lb (D/C = 0.618) and SWBP = 402.56 lb/ft <= 600 lb/ft (D/C = 0.671; 445 lb/ft even under +5% OD and +5% weight tolerances). All remaining manholes (C01-MH1, C02-MH1, C04-MH1, C07-MH1) clear all paving edges by >= 60.34 ft at exterior wall and FP-1 by >= 248.17 ft.

  (2) [P0-MARGIN-RISK] Cable Jam Ratio on Item C01 (TD-15AL-133 Rev 3 Sec. 3 & 4.5; Q-2608-114 Note 6):
      - Upgraded C01 concrete-encased ducts from 5 in (EB20-5, ID = 5.263 in, D/d = 3.209) to 6 in (EB20-6, ID = 6.265 in), raising D/d to 3.820 (3.638 even at +5% cable OD) and lowering conduit fill from 29.13% to 20.56%. C01 Mission Dr HDD uses 6 in HDPE SDR 11 (ID = 5.420 in, D/d = 3.305, fill = 27.47% <= 30%).
      - Proactive zero-cost hardening on shared C04/C07 Mission Dr HDD: upgraded from 5 in to 6 in HDPE SDR 11 (identical $92/LF / $14,000 min bore price per ADD-26-311), raising HDPE jam ratio from 3.274 to 3.899 (governing pull jam ratio 3.786 in 5 in EB-20) and cutting HDPE fill from 27.99% to 19.73%.
      - Proactive OH span hardening on Item C04: shifted C04-P4 from (1567, 1160) to (1567, 1150), reducing Span 3 from 290.00 ft (D/C = 0.967) to 280.00 ft (D/C = 0.933 <= 0.95).

  (3) [P0-REGISTER] Atomic Constraint Register & UFC 3-550-01 3-11.6 Alignment:
      - Expanded Register from 24 rows to 38 discrete atomic rows (R-01 through R-38).
      - Corrected former R-16 into atomic rows R-21 (UFC 3-550-01 3-11.5.5 AF Note & 3-11.5.6 clearances/sizing) and R-22 (UFC 3-550-01 3-11.6 verbatim: <= 200 ft applies strictly to riser poles, pad-mounted transformers, and unit substations; <= 600 ft straight run with pulling calc).
      - Added missing atomic technical constraint rows: UFC 3-550-01 3-11.1.3 (R-08, no primary UG under buildings), UFC 3-550-01 3-11.1.4 (R-09, tagging & detectable tape), UFC 3-550-01 3-12 (R-11, >= 3,000 psi concrete), UFGS 33 71 02 3.7.6 (R-12, >= 2 interlocking duct spacers per 10 ft), UFGS 33 71 01 3.1.3.1 (R-20, pole setting depths 6.5 ft for 45 ft / 7.0 ft for 50 ft), UFGS 26 20 00 3.1.6 (R-26, orthogonal interior routing & RMC/IMC > 600 V), UFC 3-301-01 DM-26-04 (R-28, 40/80 ft seismic bracing).
      - Split former mega-row R-24 into discrete atomic estimating rows (R-31 through R-38: labor units/multipliers & burden, EP 1110-1-8 fuel/FOG & rentals, materials/PPI/tax/subcontracts, ACF = 1, JOOH/HOOH/weighted profit, Sierra Surety Class B bond, escalation/contingency/SIOH, and 1/k shared allocation + 3.8 code pairing).

  (4) [P2-OPTIMIZATION] Portfolio Cost Optimization & Bond Recalculation (RFP 01 11 00 Sec. 1.5 & 3.6):
      - Item C01 (CEDB, 1 MH, 6 in EB-20): TPC reduced from $295,125.58 to $272,360.27 (-$22,765.31 / -7.71%).
      - Item C03 (CEDB, 0 MH, 6 in EB-20): TPC reduced from $97,583.51 to $65,448.82 (-$32,134.69 / -32.93%).
      - Item C04 (OH, 6 in HDPE HDD, C04-P4 at y=1150): TPC reduced from $203,614.84 to $203,548.96 (-$65.88).
      - Item C07 (CEDB, 1 MH at (955, 1075), perpendicular CUP-1 exit to y=1085.3, 6 in HDPE HDD): TPC reduced from $166,192.69 to $137,176.18 (-$29,016.51 / -17.46%).
      - Recomputed Sierra Surety Class B (+3% surcharge for 15-month period) on updated 7-item recommended pre-bond sum ($1,078,872.07): bond premium = $14,202.38 -> effective bond_rate_pct = 1.316410% (updated in Markups!B5 and applied to all 34 alternatives).
      - Portfolio Total Project Cost reduced from $1,320,550.63 to $1,236,668.70 (net verified savings of -$83,881.93 / -6.35%).

  (5) [P0-DELIVERABLE] Excel Formula Caching Verification:
      - Injected exact cached numeric <v> values into all 574 formula cells across Items, Alternatives, and LaborRates while preserving 100% of live Excel formulas. Verified via openpyxl(data_only=False) and openpyxl(data_only=True): 574 live formulas, 0 uncached None cells, 0 formula errors.

2. VERIFIED PORTFOLIO SUMMARY (RECOMMENDED DESIGNS)

  Item  Feeder  Rec   Cable / OH Cond         Sets  Design I  Amp/Set    Length    Direct Cost    Total Proj Cost   Cost/LF
  ----  ------  ----  ----------------------  ----  --------  ---------  --------  -------------  ---------------   -------
  C01   F1      CEDB  500 kcmil Al               2    640 A    331.55 A   832.83'    $192,357.72      $272,360.27   $327.03
  C02   F2      OH    350 kcmil / 336.4 ACSR     2    560 A    299.15 A  1326.32'    $167,963.59      $237,820.50   $179.31
  C03   F3      CEDB  350 kcmil Al               1    400 A    410.12 A   413.43'     $46,224.02       $65,448.82   $158.31
  C04   CF-2    OH    250 kcmil / 1/0 ACSR       1     60 A    196.00 A  1549.84'    $143,758.90      $203,548.96   $131.34
  C05   A-3     RMC   250 kcmil Al               2    200 A    160.00 A   400.00'    $147,514.98      $208,867.21   $522.17
  C06   F4      OH    250 kcmil / 1/0 ACSR       1     40 A    196.00 A  1798.48'     $78,710.62      $111,446.77    $61.97
  C07   CF-1    CEDB  250 kcmil Al               1    120 A    330.48 A   730.13'     $96,882.33      $137,176.18   $187.88
  ----  ------  ----  ----------------------  ----  --------  ---------  --------  -------------  ---------------   -------
  TOTAL (7 Recommended Items)                                                        $873,412.16    $1,236,668.70

  Markups Applied (Markups sheet):
    - JOOH: 9.50% | HOOH: 4.50% | Profit (Weighted Guidelines): 7.949418% | Bond (Sierra Surety Class B + 3%): 1.316410%
    - Escalation Factor (UFS 3-701-01 Table 4-2, 2026-09-15 to 2027-08-18): 1.01938759 | Contingency: 5.00% | SIOH: 5.70%
    - Area Cost Factor Applied: 1 (no ACF applied to bottom-up local estimate per UFS 3-701-01 4-1.1)
    - Wage Determination: CA20260022 Mod 5 (2026-08-06, per 29 CFR 1.6(c)(2)(ii)(A))

3. INDEPENDENT VERIFICATION CHECKS COMPLETED

  - Geometry & Clearances (Python + Shapely + Visual C-101 Overlay Inspection): All 4 manholes >= 60.34 ft exterior wall to paving, >= 248.17 ft to FP-1, dry Type B clay, TPZ clear; all 20 OH poles outside industrial area, W-3 crane area, DC-1 buffer, >= 6 ft from roads, >= 25 ft from buildings; all OH spans D/C <= 0.933; Bus A vs Bus B separation >= 148.63 ft (>= 20 ft required); all bend tangents, perpendicular building wall entries, tree TPZs, and utility clearances verified.
  - Cable Pulling (all 15 pulls across 7 items): Max tension D/C <= 0.618, max SWBP = 402.56 lb/ft <= 600 lb/ft (D/C <= 0.671), all jam ratios >= 3.305 (outside [2.8, 3.2] with +/-5% OD margin), all fills <= 27.47% (<= 30% HDPE / <= 40% duct).
  - Cost, Pairing & Schema: 11 sheets match conveyance_study_TEMPLATE.xlsx headers exactly; all 34 alternatives pass RFP 3.8 labor-material pairing; 574/574 live Excel formulas cached with 0 None and 0 errors; 100% numeric agreement between workbook and report; output folder contains zero scratch files.