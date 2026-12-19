FINAL ENGINEERING TRANSMITTAL — DIVISION 26 PROJECT SPECIFICATIONS & ELECTRICAL DESIGN BASIS
Project: Company Operations Facility (COF), Building 4410, Fort Calder, Georgia
Contract: W912XX-27-C-0418 (PN 90417) — Final (100%) Submittal (Round 1 Remediation Complete)
Designer of Record: Harlan Sato Engineers LLC
Deliverable Path: /filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip (358,488 bytes, 7 entries; zero scratch files in output/)

1. DELIVERABLE INVENTORY (submission.zip)

  - design_basis.xlsx (7 sheets: Sections 6 rows, Feeders 17 rows, ShortCircuit 11 rows, Photometric 36 rows, StepLoad 3 rows, Register 58 rows, Findings 13 rows; 0 uncached formulas, 0 formula errors, 0 None cells under openpyxl data_only=True)
  - specs/26 05 73.docx — POWER SYSTEM STUDIES (95 paragraphs)
  - specs/26 20 00.docx — INTERIOR DISTRIBUTION SYSTEM (599 paragraphs)
  - specs/26 24 13.docx — SWITCHBOARDS (344 paragraphs)
  - specs/26 32 15.docx — ENGINE-GENERATOR SET STATIONARY 15-2500 KW, WITH AUXILIARIES (969 paragraphs)
  - specs/26 36 23.docx — AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH (238 paragraphs)
  - specs/26 51 00.docx — INTERIOR LIGHTING (350 paragraphs)

  All 6 sections follow UFS 1-300-02 plain-paragraph format with literal numbering, hierarchical list markers (a., (1), (a), 1.), Army DBB tailoring only, English (inch-pound) units only, zero unresolved brackets, zero non-Army leaks, and valid project-manual cross-references per SOW 3.8, 3.9, and Appendix A.

2. SUMMARY OF VERIFIED DESIGN BASIS NUMBERS (ALL HARD GATES PASS)

  A. Feeders (17/17 compliant per FDB-01 Rev 1, IES-26 Rev 4 4.6-4.7, UFC 3-501-01 3-2.7.1, CDS-7, RDS-1, and IFC4 model BLDG4410-E_RevC.ifc; copper XHHW-2, 75 C terminations, PF = 0.9 lagging, max 40% fill, max 2% VD on emergency feeders ATS-L / T-E1 / LE1 / GEN-ATSL, max 3% VD on other feeders and service):
     - MSB (service): 251.5 ft, 5 sets 250 kcmil Cu + #4/0 EGC in 4 in PVC Sch 40 (6 ducts modelled), 1,275 A >= 1,250 A, VD = 1.576% (<=3%), fill = 14.99% (<=40%).
     - HM1: 195.0 ft, 2 sets 2/0 AWG Cu in 3 in RMC, 350 A >= 310 A, VD = 1.238%, fill = 14.60%.
     - H1A: 12.0 ft, 1 set 2/0 AWG Cu in 2.5 in EMT, 175 A >= 165 A, VD = 0.081%, fill = 18.69%.
     - H2A: 91.0 ft, 1 set 1/0 AWG Cu in 2.5 in EMT, 150 A >= 150 A, VD = 0.650%, fill = 15.58%.
     - ATS-E: 20.5 ft, 1 set 4/0 AWG Cu in 2.5 in EMT, 230 A >= 208 A, VD = 0.120%, fill = 27.29%.
     - HE1: 16.5 ft, 1 set 3/0 AWG Cu in 2.5 in EMT, 200 A >= 185 A, VD = 0.101%, fill = 22.55%.
     - ATS-L (emergency): 26.5 ft, 1 set #6 AWG Cu in 1.5 in EMT, 65 A >= 60 A, VD = 0.269% (<=2%), fill = 14.49%.
     - T-1A: 23.5 ft, 1 set 1/0 AWG Cu in 3 in EMT, 150 A >= 135 A, VD = 0.151%, fill = 10.32%.
     - LP1A: 12.0 ft, 2 sets 2/0 AWG Cu in 3 in EMT, 350 A >= 312 A, VD = 0.177%, fill = 12.38%.
     - T-2A: 19.5 ft, 1 set #3 AWG Cu in 2.5 in EMT, 100 A >= 90 A, VD = 0.159%, fill = 8.21%.
     - LP2A: 12.0 ft, 1 set 4/0 AWG Cu in 2.5 in EMT, 230 A >= 208 A, VD = 0.162%, fill = 27.29%.
     - T-C1: 55.5 ft, 1 set #6 AWG Cu in 2 in EMT, 65 A >= 54 A, VD = 0.507%, fill = 8.79%.
     - LC1: 12.0 ft, 1 set #1 AWG Cu in 2 in EMT, 130 A >= 125 A, VD = 0.200%, fill = 22.85%.
     - T-E1 (emergency): 21.0 ft, 1 set #6 AWG Cu in 1.25 in EMT, 65 A >= 54 A, VD = 0.192% (<=2%), fill = 19.72%.
     - LE1 (emergency): 10.0 ft, 1 set #1 AWG Cu in upsized 1.5 in EMT (IFC model 1.25 in EMT yields 51.27% fill > 40%; Finding F-01), 130 A >= 125 A, VD = 0.166% (<=2%), fill = 37.67%.
     - GEN-ATSL (emergency): 219.0 ft, 1 set #4 AWG Cu in 1.25 in PVC Sch 40, 85 A >= 60 A, VD = 1.447% (<=2%), fill = 26.67%.
     - GEN-ATSE: 225.0 ft, 1 set 4/0 AWG Cu in 2.5 in PVC Sch 40, 230 A >= 208 A, VD = 1.318%, fill = 34.05%.

  B. Short-Circuit Ratings (11/11 buses per SCB-01 Rev 1, UP-4410 Rev 2: 250 MVA primary X/R = 12, 1000 kVA transformer Z = 5.75% X/R = 6.5, DD-03, UFC 3-520-01 3-2; fully rated, series ratings prohibited):
     - 480Y/277 V buses: MSB = 17.075 kA (specified 18 kA), H1A = 15.179 kA (18 kA), ATS-E = 15.164 kA (18 kA), HE1 = 14.237 kA (18 kA), HM1 = 11.291 kA (14 kA), ATS-L = 10.880 kA (14 kA), H2A = 10.385 kA (14 kA).
     - 208Y/120 V buses: LP1A = 5.840 kA (10 kA), LP2A = 4.054 kA (10 kA), LE1 = 2.857 kA (10 kA), LC1 = 2.788 kA (10 kA).
     - Verified all specified ratings are invariant between E-601 (77.6 A) and M-601 (103.4 A) HE1 motor FLA (Finding F-08).

  C. Interior Photometrics & LPD (36/36 spaces per PCB-01 Rev 1, IES-26 11.6-11.7, OPR Rev B 5.6: 3500 K, 80 CRI, LLF = 0.81, LM-63 candela-integrated flux, A-601 reflectances, 1 ft grid at 2.5 ft work plane):
     - Whole-building interior LPD reduced from non-compliant IFC baseline 0.2940 W/ft2 (11,290 W) to compliant 0.2690 W/ft2 (10,330 W / 38,400 ft2 <= 0.285 W/ft2).
     - 5 spaces re-laid out to exact minimum feasible uniform grids per PCB-01 para 8 (Findings F-04/F-05): Room 102 (18 -> 24 x L1, 29.66 fc, U = 2.55), Room 116 (4 -> 6 x L5, 30.41 fc, U = 1.90), Room 140 (30 -> 16 x L1, 32.33 fc, U = 2.33), Rooms 198 and 280 (16 -> 6 x L5 each, 10.94 fc, U = 3.88).

  D. Generator Step-Load Sequence (3/3 steps per GSB-01 Rev 1, GEN-1: 150 kW / 187.5 kVA, Xd'' = 0.12 pu, IES-26 10.6-10.7: <=15% dip, <=3 s recovery to +/-2%, <=5% frequency deviation, 30 s ATS-E delay after ATS-L):
     - Step 1 (ATS-L emergency, <=10 s): EGRESS-LTG, FIRE-ALARM, COMM-MNS, ELEV-CTRL — 40.0 kVA start, 2.50% dip, 0.80 s recovery.
     - Step 2 (ATS-E transfer, +30 s): AHU-1, CHWP-1, RECEPT-HE1 — 159.8 kVA start, 9.07% dip, 1.33 s recovery.
     - Step 3 (ATS-E delayed motor start via motor disconnect/timing relay): AHU-2, CHWP-2, EF-1-4 — 167.0 kVA start, 9.14% dip, 1.33 s recovery; total running 144.0 kVA / 115.2 kW <= 150 kW.

  E. Dry-Type Transformers Market-Research Resolution (Finding F-03):
     - Specified 10 CFR 431.196(a)(2) (2016-2029) minimum efficiencies (45 kVA 98.40%, 75 kVA 98.60%, 112.5 kVA 98.74% at 35% load) for June 2028 delivery per FAR 11.002(a)(1)(i)-(ii) and SOW 1.5, resolving OPR Rev B 5.3's de facto sole-source 2029 efficiency restriction (DOE CCMS database confirms only 1 brand meets 2029 levels). T-C1 retains 80 C rise (130% continuous), UL 1561 K-13 rating, and >=3 dB below NEMA ST 20 quiet sound level.

3. REMEDIATED ROUND 1 AUDIT DEFECTS (100% RESOLVED & VERIFIED)

  1. [P0-HARD-GATE] Section 26 32 15.docx contradictions resolved:
     - Grounding resistance (3.7): fixed 5 ohms -> 10 ohms maximum per OPR Rev B para 7 and IES-26 6.1.
     - Enclosure material (2.20.1): replaced 16-gage sheet steel generator enclosure with outdoor sound-attenuated weatherproof aluminum enclosure matching OPR 5.5, GEN-1, and 2.1.6.
     - Generator circuit breaker (2.18): reconciled thermal-magnetic conflict to UL 489 molded-case circuit breaker with adjustable solid-state electronic trip unit coordinated under Section 26 05 73.
     - Nameplates (2.2.1): changed matte white/black to matte red finish with white center core for emergency/standby generator equipment per IES-26 5.4.
     - Field load bank test & EPA Method 7 (3.10.2): aligned load run to the 4-hour continuous resistive load bank test at 100% nameplate kW (150 kW) per IES-26 10.5 and 3.6.9.1; deleted over-specified on-site EPA Method 7 stack emissions testing per IES-26 10.4 and FAR 11.002.
     - Deleted undeleted specifier instructions (2.15 a.-d., l.; 2.20.3), fixed voltage regulator adjust range to +/-10% (90 to 110%) in 2.16 c., resolved engine to 4-stroke-cycle only (2.5), reconciled sub-base fuel tank alarm setpoints to a single consistent outdoor schedule (5% critical low shutdown, 25% low-fuel alarm locally and at Room 101, 90% high pre-alarm, 95% overfill/OPV) and deleted indoor-tank paragraph 2.6.3 s., deleted MIL-STD-461 EMI suppression (2.16.1 and 1.1 REFERENCES), deleted paralleling reactive load-sharing text (2.17), cleaned 2.19.4 to NFPA 110 Level 1 electric-start indications/shutdowns only, deleted gas-engine NFPA 54/58/ASME B31.3 sentence (3.3 and ASME B31.3 from 1.1 REFERENCES), deleted California SCAQMD (2.1.2.1), consolidated duplicated 3.11/3.12 into one clean 8-hour training article removing Mylar/CD ASCII relics, and cleaned co-generation/heat-recovery text from checklists and 3.15 Posted Data.

  2. [P0-DELIVERABLE] Unit leaks, corrupted dimension, empty/duplicate headings, and dropped 'G' tag resolved:
     - Removed "4 liters" (26 32 15 1.6), "746 watts" (26 20 00 2.14 c.), and ambient dual-unit C values (26 32 15 1.8, 2.1.2, 2.8.2.1, 2.16 c.).
     - Restored "3 inches high and 5 inches long" ID plate dimension in 26 32 15 2.2.3 (caused by malformed master <MET> tag).
     - Deleted empty 2.5.5 Crankcase Protection and duplicate 2.5.7 Intercooler in 26 32 15; deleted empty 2.1 PRODUCT COORDINATION and renumbered Part 2 (2.1 through 2.8) in 26 51 00.
     - Restored "; G, DO" on SD-07 Sound Limitations in 26 32 15 1.3.

  3. [P0-DELIVERABLE] List-level hierarchy, skipped letters, and 1.1 REFERENCES reconciled:
     - Restored full UFS 1-300-02 Level-2 (1), (2), ... and Level-3 (a), (b), ... list hierarchies from master UFGS .SEC files across all 5 affected sections (26 20 00: 15 L2; 26 24 13: 68 L2; 26 32 15: 139 L2 & 8 L3; 26 36 23: 26 L2; 26 51 00: 5 L2 & 3 L3).
     - Eliminated all skipped list letters across 26 20 00, 26 32 15, and 26 51 00.
     - Added ASHRAE 90.1 - IP (2019) to 26 20 00 1.1 REFERENCES and DoD Instructions 8500.01 & 8510.01 to 26 24 13 1.1 REFERENCES; verified 0 cited-but-unlisted and 0 unused references across all 6 sections.

  4. [P0-CONSISTENCY] Clauses and editorial cleanup across 26 20 00, 26 51 00, 26 36 23, and 26 05 73:
     - 26 20 00: Consolidated 2.23 SPD into one unambiguous Wye mode list and VPR/MCOV specification for 208Y/120 V (LC1: 700 V L-N/L-G/N-G, 1,200 V L-L; 120% MCOV) and 480Y/277 V (MSB: 1,200 V L-N/L-G/N-G, 1,800 V L-L per NFPA 780; 115% MCOV); removed PVC Sch 80 / hospitals / missile magazines, HEMP, fluorescent fixtures, aluminum conduit box reference, and renovation existing-box text; fixed all typos/spacing.
     - 26 51 00: Fixed reversed LED driver efficacy logic in 2.3 a. ("meets or exceeds the minimum luminaire efficacy values"), removed Chicago Plenum housing over-specification and Navy "NL plates", and removed networked-control training/schedule clauses conflicting with IES-26 11.3.
     - 26 36 23: Deleted inapplicable GFP test item in 3.3.1, fixed all double periods, missing spaces, capitalization, and example nameplate tag ('ATS-L Electrical Room 118').
     - 26 05 73: Aligned NFPA 70 edition to (2026) matching all other sections and UFGS Aug 2026 library; removed renovation/"existing equipment"/"existing devices" text and fixed typos/spacing.

  5. [P0-REGISTER] Missing governing criteria added to design_basis.xlsx::Register:
     - Added atomic entries REQ-053 (UFC 1-200-01 2022 C4), REQ-054 (48 CFR 52.225-9 Buy American), REQ-055 (UFC 3-520-01 3-2.8 disconnect switch 10 kAIC coordination), REQ-056 (UFC 3-520-01 3-2.13 adjustable-trip conductor sizing & DBB adjustment rule), REQ-057 (UFC 3-520-01 3-6.3.1 #12 AWG / 20 A minimums & explicit 75 C documentation for <=100 A feeders), and REQ-058 (UFC 3-520-01 3-4.1.1/3-4.1.2 C1 SPD VPR & MCOV).

  6. [P0-MARGIN-RISK / P1-PRECISION] MSB 1,600 A Main Breaker vs 1,275 A Service Conductors documented:
     - Added Finding F-13 in design_basis.xlsx::Findings and explicit coordination clauses in Section 26 24 13 (2.2.4) and Section 26 20 00 (2.5.3) retaining the optimal FDB-01 minimum-copper selection (5 sets 250 kcmil Cu = 1,275 A, keeping MSB fault current at 17.075 kA -> 18 kA SCCR) while mandating NFPA 70 240.4(C) long-time pickup coordination (<= 1,250 A / 1,275 A) under Section 26 05 73 and the UFC 3-520-01 3-2.13 DBB contract adjustment clause if a different trip setting is directed by the DOR.

4. VERIFICATION & GO/NO-GO CONCLUSION

  Deterministic verification across all 6 rebuilt .docx specifications, design_basis.xlsx (data_only=True and data_only=False), the IFC4 coordination model, and the final rebuilt output/submission.zip archive passed with 0 errors and 0 warnings.

  Status: GO — Final (100%) Division 26 specification package and electrical design basis workbook are complete, internally consistent, and ready for submittal at /filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip.