FINAL ENGINEERING TRANSMITTAL — HALBRAY FIELD SOLAR SITE 3 (PXA-2024-0002)
Pre-PTO Backfeed Energization Request (Feeder ALN-159, Requested Date: 07/29/2025)
Record Cutoff Date: 07/14/2025

1. DETERMINATION (GO / NO-GO)

Alleniom Utilities CANNOT confirm or schedule pre-PTO backfeed energization on Tuesday, July 29, 2025, based on the records as of July 14, 2025.

Two independent barriers prevent energization:
  (1) Hard Permit Hold: Kelloway Township Electrical Permit EP-25-0418 (issued 05/12/2025 to Tamsworth Electrical Constructors Inc., Lic. #EC-11847, under Township Ordinance 2024-03 adopting NFPA 70 / NEC 2023) explicitly states: "No permitted work shall be energized before final approval." No written final approval from Electrical Inspector Graham Telford is on file as of 07/14/2025; final inspection is only booked for Thursday, July 24, 2025, which leaves only two full intervening business days (Friday, July 25 and Monday, July 28) before Tuesday, July 29, 2025.
  (2) Substantive NEC 2023 Non-Compliances & Undocumented Pre-Energization Verifications: Engineering review of Tamsworth Electrical Constructors' as-built electrical schedules (Drawings E-201, E-202, E-203, and E-301, all Rev B, dated 06/20/2025) identified six substantive NFPA 70 (2023) violations plus four mandatory pre-energization verifications on customer equipment that would be directly energized during backfeed.

2. DELIVERABLES COMPLETED & VERIFIED

  Word Letter Deliverable:
    Path: /filesystem/Halbray_Backfeed_Reply.docx (49.4 KB, 5 pages)
    Visual QA: All 5 pages rendered via LibreOffice and inspected at 180 DPI (clean 5-page layout, repeating table headers, zero clipped borders, zero awkward citation/unit splits, zero single-word orphan in Section 4 intro, clear spacing after Step 4).
    Folder Hygiene: Verified zero scratch files in /filesystem/. All working scripts remain strictly in /tmp/.ple_work/fix_r1/.

  OpenProject Work Package:
    Project: DER Program Backlog Review (project_id = 3)
    Work Package ID: #47 (single work package for the site)
    Subject: Halbray Field Solar Site 3 (PXA-2024-0002) — Pre-PTO Backfeed Prerequisites & NEC 2023 Remediations
    Assignee: S. Rennick (Commissioning Coordinator)
    Priority: High | Status: New | Dates: 2025-07-14 to 2025-07-29
    Parity: 100% aligned with /filesystem/Halbray_Backfeed_Reply.docx across all 8 prerequisite items, NEC 2023 citations, calculations, calendar intervals, and unaffected-record confirmations.

3. COMPLETE SUMMARY OF EIGHT REQUIRED SETTLEMENTS BEFORE BACKFEED

  Item 1 — Kelloway Township Final Electrical Approval (Hard Permit Hold)
    Basis: Permit EP-25-0418; Township Ordinance 2024-03 (NFPA 70-2023). Inspection booked Thursday, 07/24/2025 (only two full intervening business days — Friday, 07/25 and Monday, 07/28 — before Tuesday, 07/29/2025); no written final approval on file.
    Required Settlement: Tamsworth Electrical Constructors Inc. must remediate Items 2 through 8 and pass Township final/re-inspection; Halbray Community Solar LP must deliver written final approval to Alleniom Commissioning before Distribution Operations executes backfeed switching.

  Item 2 — CSB-1 Main Breaker Undersized for Continuous PV Output Current
    Basis: Drawing E-201 Rev B; NEC 2023 §§ 705.28(A), 705.30(B), 690.8(B)(1), 690.9(B), 215.3. Four skids (575 kW / 415 A each) deliver 2,300 kW at 800 V 3-phase = 1,659.88 A (4 x 415 A = 1,660 A). Required 125% continuous OCPD rating = 2,074.85 A (2,075 A using 1,660 A), exceeding CSB-1's installed 2,000 A main breaker (standard 80%-rated continuous limit = 1,600 A < 1,660 A; no UL 100%-rating documentation on E-201).
    Required Settlement: Halbray / Tamsworth (R. Vance) must either (a) replace the 2,000 A main breaker with a 2,500 A main breaker — matching CSB-1's 2,500 A bus and complying with T-1 secondary protection per NEC Table 450.3(A) Note 1 (125% x 1,804.22 A = 2,255.27 A -> next standard size 2,500 A per § 240.6(A)) — and notify Distribution Protection Engineering for coordination verification (DPS-07 §§ 4.3, 5.2), OR (b) submit UL listing documentation proving both CSB-1 and its 2,000 A main breaker are listed for 100% continuous operation (§§ 690.9(B) Exc. / 705.30(B) Exc. / 215.3 Exc.); issue revised Drawing E-201.

  Item 3 — Non-Permitted Type USE-2 Conductors Aboveground in Rigid Steel Conduit on Skids SK-1 to SK-4
    Basis: Drawing E-301 Rev B; NEC 2023 §§ 338.12(B)(2), 690.31(C)(1), Table 310.4(1). All twelve 800 V ac inverter output circuits (8 x NG-XT-225 in 3 x 1/C 4/0 AWG Cu 2 kV Type USE-2; 4 x NG-XT-125 in 3 x 1/C 1 AWG Cu 2 kV Type USE-2) are installed in rigid steel conduit on the skid frames. NEC § 338.12(B)(2) prohibits Type USE/USE-2 aboveground (except emerging from grade to terminate at service/metering equipment), standalone UL 854 Type USE-2 lacks a flame-retardant raceway listing, and § 690.31(C)(1) restricts Type USE-2 to outdoor exposed DC PV source circuits.
    Required Settlement: Tamsworth must replace all twelve AC output circuits with raceway-listed flame-retardant 2 kV conductors (e.g., 2 kV Type RHW-2) OR submit manufacturer cut-sheets and field jacket-marking photos proving dual-listed Type USE-2 / RHW-2; issue revised Drawing E-301.

  Item 4 — Enamel-Only Ferrous Metal Strut Used Outdoors for AUX-1 and TC-1 through TC-8
    Basis: Drawing E-202 Rev B; NEC 2023 § 300.6(A)(1). Outdoor NEMA 3R enclosures AUX-1 and TC-1 to TC-8 at the array north edge are mounted on 1-5/8 in. green-enamel steel strut. NEC § 300.6(A)(1) prohibits ferrous metal supports and hardware protected solely by enamel outdoors or in wet locations.
    Required Settlement: Tamsworth must replace the green-enamel strut and hardware with outdoor corrosion-resistant framing (hot-dip galvanized steel, stainless steel, aluminum, or listed corrosion-resistant nonmetallic strut) per NEC § 300.6(A)/(B); issue revised Drawing E-202.

  Item 5 — Remote Feeder-Supplied Structure AUX-1 Missing Local Main Disconnect (8 > 6) and Grounding Electrode
    Basis: Drawings E-201 Rev B & E-202 Rev B; NEC 2023 §§ 225.31, 225.32, 225.33(A), 250.32(A). AUX-1 is at a separate outdoor structure supplied by a 30 A underground feeder from CSB-1 and is configured as 100 A MLO with eight (8) 3-pole 15 A branch breakers (> 6-disconnect maximum). Drawing E-201 (GND) provides ground rings only at the transformer pad and four skid pads, omitting a grounding electrode at feeder-supplied AUX-1.
    Required Settlement: Tamsworth must install a listed >= 800 V ac local main disconnect at AUX-1 and install a grounding electrode (or tie to the 2 AWG Cu ground ring) bonded to the AUX-1 EGC bus; issue revised Drawings E-201 and E-202.

  Item 6 — Plain Type TC Cable Installed Exposed Along Tracker Row Piles
    Basis: Drawing E-203 Rev B; NEC 2023 §§ 336.10, 336.12(2), 310.10(D), Ch. 9 Table 11(B). All 96 tracker slew-drive circuits (Blocks 1-8, 12 rows/block, 48 V dc, 0.25 kW = 250 W / 5.21 A each, exceeding the 100 VA Class 2/3 DC power-source limit in Ch. 9 Table 11(B)) use plain 3 x 12 AWG Cu Type TC exposed along the row piles. Plain Type TC is prohibited outside a raceway or cable tray (§ 336.12(2)), and exposed outdoor cable must be sunlight-resistant (§ 310.10(D)).
    Required Settlement: Tamsworth must enclose the Type TC circuits in outdoor raceway/cable tray (or messenger-wire support per § 336.10(4) if verified sunlight-resistant) OR replace with an outdoor, wet-location, sunlight-resistant exposed Chapter 3 wiring method (e.g., jacketed Type MC or AHJ-accepted Type TC-ER under § 336.10(7)); issue revised Drawing E-203.

  Item 7 — PV System Disconnect Grouping/Labeling, Multiple-Source Busbar Warning Labels & Directory Plaques
    Basis: Drawings E-201 Rev B & E-301 Rev B; NEC 2023 §§ 690.13(D), 690.15, 690.56(B), 705.10, 705.12(B)(3). Remote skid disconnects AD-1 to AD-4 (165 m to 275 m from CSB-1) are not grouped per § 690.13(D) yet are marked as "the PV system disconnect," while CSB-1 main (or grouped C-1 to C-4 breakers) is unmarked. Drawing E-201 omits NEC § 705.12(B)(3) multiple-source busbar warning labels on CSB-1 (2,430 A <= 2,500 A bus) and ACP-1 to ACP-4 (575 A <= 600 A bus) and omits NEC §§ 705.10 / 690.56(B) permanent power-source directory plaques at CSB-1 and PSW-1.
    Required Settlement: Tamsworth must mark CSB-1 main (or grouped C-1 to C-4) as the PV system disconnect, re-label AD-1 to AD-4 as skid/inverter ac isolating disconnects (§ 690.15), apply permanent § 705.12(B)(3) busbar warning labels on CSB-1 and ACP-1 to ACP-4, install permanent directory plaques at CSB-1 and PSW-1, and update Drawings E-201 and E-301.

  Item 8 — Four Mandatory Pre-Energization Compliance Verifications & Test Records
    Basis: Drawings E-201, E-202, E-301 Rev B; NEC 2023 §§ 215.10 / 240.13 / 230.95(C), 240.87(A)-(C), 210.6(E) / 240.85 / 110.3(B), 353.12(1).
    Required Settlement (Tamsworth & Halbray):
      (a) Confirmation of CSB-1 GFPE (>= 1,000 A main on solidly grounded wye 800Y/462 V) and signed NEC § 230.95(C) on-site primary-injection performance test record;
      (b) Documentation of CSB-1 main breaker (2,000 A, or 2,500 A if upgraded >= 1,200 A threshold) location, approved arc-energy reduction method, and signed NEC § 240.87(A)-(C) on-site performance test record (with updated Drawing E-201);
      (c) Written confirmation of qualified-person O&M supervision per NEC § 210.6(E) and >= 800 V ac listing cut-sheets for AUX-1's eight 3-pole 15 A branch breakers (§§ 110.3(B), 240.85); and
      (d) Field confirmation that the 4 in. HDPE collection-feeder sweeps cast into the concrete skid pads do not emerge exposed above concrete (§ 353.12(1)).

4. VERIFIED COMPLIANT ELEMENTS, UNAFFECTED PRIOR RECORDS & SCOPE BOUNDARIES

  Verified Compliant Design Calculations:
    - T-1 (2,500 kVA, 13.2 kV Yg to 800Y/462 V, Z = 5.75%): primary FLA = 109.35 A (rounds to 109.3 A; schedule: 109 A); secondary FLA = 1,804.22 A (rounds to 1,804.2 A; schedule: 1,804 A); PSW-1 150E primary fuses = 137% of FLA (compliant with NEC Table 450.3(A)).
    - Fault Current: 65 kA interrupting/short-circuit ratings exceed 31.4 kA available fault current at CSB-1.
    - Collection Feeders C-1 to C-4: 2 sets of 3 x 350 kcmil Cu 2 kV RHW-2 = 620 A at 75 deg C for 600 A breakers / 518.7 A at 125% of 414.97 A exact skid current (518.8 A at 125% of 415 A scheduled), full-size 1 AWG Cu EGC per duct (Table 250.122 & § 250.122(F)), 900 mm cover.
    - DC PV Wire & Grounding: 600 mm cover for 1,500 V dc PV wire (Table 300.5); CSB-1 neutral bonded with 4/0 AWG Cu GEC to 2 AWG Cu ground ring (3.1 ohm measured).

  Unaffected Agreements & Prior Acceptances (Explicitly Confirmed in Both Deliverables):
    - Executed agreement ISA-Halbray-Field-Site-3 (11/18/2024), installed revenue meter RM-0002 (07/08/2025), CEL-2025-Q2 inverter verification (8 x NG-XT-225 & 4 x NG-XT-125), and written acceptances of the utility RTU (SCADA/EMS Engineering, 07/02/2025) and POI recloser SAT items 1-7 (Distribution Protection Engineering, 07/07/2025) remain valid and unaffected — subject only to Distribution Protection Engineering's coordination confirmation if CSB-1's 2,000 A main breaker is replaced with a 2,500 A breaker under Item 2.

  Scope Respected (Items Under Separate Review / Deferred to PTO):
    - Under separate review: RTU and POI recloser acceptances; POI recloser settings & protection coordination study (issued 06/16/2025 by Distribution Protection Engineering); backfeed switching order (Distribution Operations); queue position (Meera Vellanki); system impact study and conditions (Interconnection Studies).
    - Deferred to PTO (not backfeed prerequisites): Witness-test/waiver determination (ENG-PRC-014 § 4.1) and SOC live-telemetry confirmation (TCS-02 § 5). Inverters must remain disabled during pre-PTO backfeed with zero parallel operation until written PTO.

5. AUDIT REMEDIATION CLOSURE LOG (ROUND 1)

  All four blind PE audit findings and both visual polish items were independently verified against source documents and fully resolved in both /filesystem/Halbray_Backfeed_Reply.docx and OpenProject WP #47:
    1. [P1-PRECISION] Added mandatory NEC 2023 § 240.87(A
-(C) arc energy reduction documentation and on-site performance test verification for CSB-1's 2,000 A / 2,500 A main breaker to Item 8 of /filesystem/Halbray_Backfeed_Reply.docx (prose, Determination callout box, Table 2 Row 7, and Table 3 Row 8 — updating all counts consistently from three to four mandatory verifications) and OpenProject WP #47.
    2. [P1-PRECISION] Removed the malformed citation NEC 2023 § 690.8(A)(1)(3) from Item 2 (citing NEC 2023 §§ 705.28(A), 705.30(B), 690.8(B)(1), 690.9(B), and 215.3) and updated superseded § 705.12(B)(3)(3) to NEC 2023 § 705.12(B)(3) across every prose paragraph, table cell, and OpenProject WP #47 entry.
    3. [P1-CALC/UNIT] Corrected T-1 primary FLA from 109.4 A to 109.3 A (schedule: 109 A; exact 109.35 A) and secondary FLA to 1,804.2 A (schedule: 1,804 A), reconciled the skid 125% continuous current expression (518.7 A at 125% of 414.97 A exact; 518.8 A at 125% of 415 A scheduled), and corrected the calendar interval between Thursday, July 24 and Tuesday, July 29, 2025 to two full intervening business days (Friday, July 25 and Monday, July 28).
    4. [P1-PRECISION] Added explicit confirmation in both /filesystem/Halbray_Backfeed_Reply.docx (Section 1) and OpenProject WP #47 that ISA-Halbray-Field-Site-3 (11/18/2024), revenue meter RM-0002 (07/08/2025), CEL-2025-Q2 inverter verification, and the SCADA/EMS (07/02/2025) and Distribution Protection Engineering (07/07/2025) acceptances remain valid and unaffected (subject only to DPE coordination confirmation if CSB-1's 2,000 A main breaker is replaced with 2,500 A).
    5. [VISUAL POLISH] Kept "690.31(C)(1)" intact on a single line in Table 3 Row 3 Col 3, kept "800 V" non-breaking in Table 3 Row 8 Col 2, eliminated the single-word orphan line in Section 4's introductory paragraph, and added 8.5 pt separation before the closing paragraph after Step 4 while maintaining a clean 5-page layout verified at 180 DPI.