TRANSMITTAL MEMO — TULL CREEK DATA HALL PCW CLEANING, FLUSHING, PASSIVATION & TURNOVER PACKAGE

Deliverable: /filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip (31,074 bytes, 7 root files: flush_plan.csv, chemistry_plan.csv, acceptance_matrix.csv, schedule.csv, resources.json, constraint_register.csv, MOP.md)

1. PROGRAMME COST & RESOURCE SUMMARY (23 25 16 cl.3.10)
   Total Programme Cost: $46,313.50
     - Flush Skid Rental:       $8,540.00  (7 FS-600-A days @ $430 + 7 FS-1200-A days @ $790; 0 FS-600-B days)
     - Commissioning Crews:    $16,400.00  (20 shifts @ $820: CREW-1 13 shifts, CREW-2 7 shifts; theoretical floor)
     - Water Supply:            $5,200.08  (501,739.1 gal metered @ $6.20/kgal + 105,520.3 gal trucked @ $19.80/kgal; avg $8.5632/kgal)
     - Effluent Disposal:       $9,111.41  (496,284.1 gal sewered to MH-14 @ $9.40/kgal + 26,466.3 gal hauled @ $168.00/kgal)
     - Chemicals:               $7,062.00  (whole packages rounded up per dosing row; no pooling)

2. ENGINEERING BASIS & CIRCUIT SUMMARY (M-PID-101..104 Rev C, M-601..603 Rev C, M-ISO-201..204 Rev C)
   - Hydrostatic Testing (23 21 16 cl.3.3, 01 91 13 cl.1.3, CX-02):
     Accepted on file (do not retest): C1 (TR-0412), C2 (TR-0413), C4 (TR-0415), C8 (TR-0419).
     Missing cited chart evidence (scheduled for HYDRO at 127.5 psig, 120 min, Contractor hydro pump): C3 (TR-0414), C5 (TR-0416), C6 (TR-0417), C7 (TR-0418).
   - Uniform Skid Assignment & Hydraulics (DOE-HDBK-1012/3-92, 23 25 16 cl.3.2-3.3):
     C1: FS-1200-A, 1220 gpm, gov line 1043 (6.065 in., 3.387 fps >= 3.28), H_req 92.33 / H_avail 113.50 ft (+18.7%)
     C2: FS-1200-A, 1050 gpm, gov line 2011 (7.981 in., 6.734 fps >= 4.00), H_req 95.92 / H_avail 138.00 ft (+30.5%)
     C3: FS-1200-A, 1080 gpm, gov line 2023 (6.065 in., 5.997 fps >= 4.00), H_req 98.48 / H_avail 133.80 ft (+26.4%)
     C4: FS-600-A,   460 gpm, gov line 4021 (6.065 in., 5.108 fps >= 4.00), H_req 130.15 / H_avail 138.67 ft (+6.1%)
     C5: FS-600-A,   477 gpm, gov line 4033 (4.026 in., 4.007 fps >= 4.00), H_req 130.17 / H_avail 134.70 ft (+3.4%)
     C6: FS-600-A,   455 gpm, gov line 4041 (6.065 in., 5.053 fps >= 4.00), H_req 133.17 / H_avail 139.83 ft (+4.8%)
     C7: FS-600-A,   395 gpm, gov line 5011 (6.065 in., 4.387 fps >= 3.28), H_req 133.66 / H_avail 149.07 ft (+10.3%); 30 kW <= 45 kW TP-ROOF
     C8: FS-600-A,   235 gpm, gov line 6013 (3.068 in., 5.099 fps >= 3.28), H_req 139.27 / H_avail 168.63 ft (+17.4%); ST-601 dP 23.01 <= 25.0 ft
   - Water Chemistry, Cleaning, Passivation & Softening (UFC 3-230-13, SW-02, VD-06 Rev B, C-101 Rev B):
     SW-02 makeup Cl + SO4 = 860 mg/L > 800 mg/L disqualifies Nitrite-Azole (NB-700, 6-2.2.2) and Molybdate-Nitrite-Azole (6-2.2.4).
     Polysilicate (PS-330) selected across all 8 circuits (with TA-90 >= 10 ppm on Cu-wetted C4-C7), required on C6 (Al) and C8 (galv, RFI-022) and cheaper/cleaner than MO-500 on C1-C5,C7 (saves $806, avoids Mo 0.5 mg/L local limit, no SA-100 pH adjustment needed).
     Cleaners: CL-100 (1.5 gal/kgal Vs) on C1-C5,C7; neutral CL-210 (2.0 gal/kgal Vs, pH <= 8.5) on C6 (Al) and C8 (galv), plus PD-45 polyacrylate dispersant at 5.0 ppm active (UFC 5-3.7) for 24.0 occupied hours.
     Passivation: 40 ppm SiO2 (+ 10 ppm TTA on Cu) on Vs, pH 7.5-7.9 on Cu (intersection of Tables 5-14 & 5-15) / 7.5-8.5 non-Cu, 14-day (336 h) unattended hold, followed by RETAIN_AND_TOP_UP turnover (80 ppm SiO2, 12 ppm TTA on Cu, 30 min recirculation).
     Softening: SW-02 hardness (288 mg/L > 250 mg/L Table 6-1) mitigated by sequential partial softening via SV-2/SF-1 (88,000 gr/day = 5,231.1 gal/day per UFC 3-2.5.1.3), <= 5,000 gal/day on every active day, bringing all 8 circuits to 211-247 mg/L CaCO3.
   - Rinse Cascades & Discharge (SW-03 Rev B, RFI-031, 40 CFR 403):
     Mandatory tanker haul-off of CHEM_CLEAN spent charges on C4-C7 (Cu 1.6-3.4 > 1.0 mg/L) and C8 (Zn 5.5 > 1.0 mg/L): 26,466.3 gal hauled from Yard Pad.
     Unique 7-link cascade chain C1 -> C5 -> C3 -> C4 -> C8 -> C2 -> C6 -> C7 saves 38,265.5 gal of water and effluent, holding MH-14 sewer total at 496,284.1 gal <= 500,000 gal SW-03 Rev B cap (margin 0.0074).
   - Schedule, SI-04/SI-05 & Milestones (CX-01 Rev B):
     Days 2-3 (SI-04 31k metered) and Day 6 (SI-04 0k metered) scheduled idle; FS-1200-A first used at h=96 (>= h=48 SI-05); peak daily water draw 90,898 gal <= 92,000 gal cap.
     TM-1 (144 h): 32.0 h | TM-2 (528 h): 309.0 h | TM-3 (1056 h): 647.8 h | TM-4 contractual (1128 h): 652.8 h (Day 27).

3. GOVERNING CONSTRAINTS (23 25 16 cl.1.6)
   GOVERNING CONSTRAINT C1 through C8: authorised programme discharge volume (margin 0.0074)
   (All five candidate constraint families and both rinse margin forms are tabulated in MOP.md Section 3.)

4. VERIFICATION COMPLETED
   - Independent Python audit of output/submission.zip passed with 0 failures and 0 warnings across all 7 files: exact mass balance (607,259.4 = 522,750.4 + 84,508.9 gal), exact cost reconciliation ($46,313.50 across schedule, flush_plan, chemistry_plan, resources.json, circuit apportionment, and MOP.md), zero fatal placeholder tokens, zero skid/crew/power/daily-water/milestone violations, 151 atomic rows in constraint_register.csv with zero superseded/cancelled/non-adopted document citations (rejected docs documented solely in MOP.md Section 6.2), and visual QA of the campaign Gantt, daily water profile, and hydraulic head margins.