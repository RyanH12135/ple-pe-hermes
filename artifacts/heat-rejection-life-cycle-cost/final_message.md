TRANSMITTAL MEMORANDUM — CONDENSER WATER HEAT REJECTION REPLACEMENT (95% CD)
Papago Federal Center, Phoenix, Arizona

Deliverable Package:
  /filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip

Contents (8 files at archive root):
  - CT_SCHEDULE_CUP.dxf, CT_SCHEDULE_ANNEX.dxf, CT_SCHEDULE_LAB.dxf
  - CT_CALC_CUP.xlsx, CT_CALC_ANNEX.xlsx, CT_CALC_LAB.xlsx
  - constraint_register.csv (102 atomic source-cited rows; zero superseded/cancelled authorities)
  - design_basis.md

1. Selected Plant Designs and Federal LCC Results (10 CFR Part 436 Subpart A / EC-01)
   Economic basis: FY2026 base date (1 Oct 2025), 1-year construction period (occupancy 1 Oct 2026),
   25-year service period (StudyPeriod_yr = 26), DOE 3.0% real discount rate (4.5% nominal, 1.5% implied
   inflation) from the 2025 NIST Annual Supplement (NISTIR 85-3273-40), Arizona (West / Mountain)
   Commercial Electricity UPV* = 15.335223, Water UPV* = 21.777005, Non-Fuel UPV = 16.905969.
   Evaporation formulation declared and applied consistently: SATURATED-EXIT.
   Freeze protection (DC-02 5.4): Phoenix 2022-2024 POR 99.6% annual DB = 41.0 deg F (> 32 deg F) -> BASINHEATER = NO.

   CUP (Courthouse Central Utility Plant):
     Cells / Model:      4 x CTX-0600-S (SS-304, DE-2 0.002%, 20 hp 6-pole TEFC Premium 91.7%, 94 dBA)
     Flow / WFR:         1,800 gpm (450 gpm/cell, 900 gpm/chiller, WFR = 0.7500)
     Reset Schedule:     CWSMIN = 65.5 deg F, CWSOFFSET = 11.3 deg F
     Design Point:       80.0 deg F WB; achieved CWS 85.36 / CWR 98.02 / Approach 5.36 deg F (scheduled CWSDESIGN 86.0 / APPROACHDESIGN 6.0 deg F)
     Redundancy (N-1):   81.0 deg F WB; 917.8 tons available (>= 820 tons), CWS 87.85 deg F (<= 95.0 deg F)
     Water Balance:      COC = 4.14 (MaxAllowableCOC = 4.1421, PSI = 5.600); Annual Makeup = 9,614.3 / 10,300 kgal/yr; Peak Day MU = 49,283 / 58,000 gpd; Peak Day BD = 11,875 / 14,500 gpd
     Electrical:         Annual Energy = 2,127,546 kWh/yr; Peak Coincident Demand = 514.23 / 528.00 kW (MCC-R1)
     LCC / Net Savings:  Investment = $786,200; LCC = $5,645,698 vs. Basic LCC = $5,891,408; Net Savings = $245,710
     Governing Margin:   GOVERNING CONSTRAINT CUP: structural capacity (relative margin 0.0250)

   ANNEX (Data Annex Condenser Water Plant):
     Cells / Model:      4 x CTX-0600-S (SS-304, DE-2 0.002%, 20 hp 6-pole TEFC Premium 91.7%, 94 dBA)
     Flow / WFR:         1,800 gpm (450 gpm/cell, 900 gpm/chiller, WFR = 0.7500)
     Reset Schedule:     CWSMIN = 79.5 deg F, CWSOFFSET = 11.6 deg F
     Design Point:       80.0 deg F WB; achieved CWS 85.69 / CWR 99.38 / Approach 5.69 deg F (scheduled CWSDESIGN 86.5 / APPROACHDESIGN 6.5 deg F)
     Redundancy (N-1):   81.0 deg F WB; 945.9 tons available (>= 880 tons), CWS 88.34 deg F (<= 95.0 deg F)
     Water Balance:      COC = 4.00 (MaxAllowableCOC = 4.0009, PSI = 5.600); Annual Makeup = 12,568.3 / 12,600 kgal/yr (amended per PW-LTR-019); Peak Day MU = 52,844 / 62,000 gpd; Peak Day BD = 13,181 / 15,800 gpd
     Electrical:         Annual Energy = 3,598,143 kWh/yr; Peak Coincident Demand = 571.10 / 590.00 kW (MCC-R2)
     LCC / Net Savings:  Investment = $786,200; LCC = $7,640,576 vs. Basic LCC = $7,900,808; Net Savings = $260,232
     Governing Margin:   GOVERNING CONSTRAINT ANNEX: water allocation (relative margin 0.0025)

   LAB (Laboratory Wing Condenser Water Plant):
     Cells / Model:      3 x CTX-0900-H (SS-304, DE-2 0.002%, 20 hp 6-pole TEFC Premium 91.7%, 93 dBA)
     Flow / WFR:         2,028 gpm (676 gpm/cell, 676 gpm/chiller, WFR = 0.7511)
     Reset Schedule:     CWSMIN = 58.0 deg F, CWSOFFSET = 8.6 deg F
     Design Point:       80.0 deg F WB; achieved CWS 85.99 / CWR 100.57 / Approach 5.99 deg F (scheduled CWSDESIGN 86.5 / APPROACHDESIGN 6.5 deg F)
     Redundancy (N-1):   81.0 deg F WB; 1,233.7 tons available (>= 1,070 tons), CWS 90.19 deg F (<= 95.0 deg F)
     Water Balance:      COC = 3.88 (MaxAllowableCOC = 3.8810, PSI = 5.600); Annual Makeup = 16,960.1 / 17,400 kgal/yr; Peak Day MU = 73,923 / 80,000 gpd; Peak Day BD = 19,008 / 20,800 gpd
     Electrical:         Annual Energy = 3,172,482 kWh/yr; Peak Coincident Demand = 633.59 / 641.14 kW (MCC-R3 reduced by 18.863 kW per RFI-034)
     LCC / Net Savings:  Investment = $926,220; LCC = $7,768,359 vs. Basic LCC = $8,064,176; Net Savings = $295,817
     Governing Margin:   GOVERNING CONSTRAINT LAB: electrical capacity (relative margin 0.0118)

2. Documented Conflict Resolutions Recorded in design_basis.md
   - CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1
   - CONFLICT 2: ADOPTED UFM 3-230-13 (5 February 2026) 1-2 | SET ASIDE UFC 3-230-13 (1 March 2023)
   - CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B

3. Verification Performed
   - Unzipped submission.zip and verified all 8 files programmatically from scratch:
     - All 3 DXF schedules verified on layers M-CTWR-SCHD (exact tag/key/value schema), M-CTWR-PLAN (exact cell counts, dimensions, M-401 Rev C zone and VD-01 >= 6 ft clearances, >= 25 ft OAI separation, single S-401 Rev C framing zone containment and psf limits), and G-TBLK (Revision C). Visually inspected rendered PNGs of all 3 DXF sheets.
     - All 3 XLSX workbooks verified under openpyxl(data_only=True): zero None cells, zero uncached formulas, 5 required sheets, 180 OffDesign scenario bins summing to 8,760.0 hours, exact energy/water/LCC identities, and 100% numeric reconciliation with DXFs and design_basis.md.
     - constraint_register.csv verified for 102 atomic rows and zero superseded/cancelled documents cited as authority.