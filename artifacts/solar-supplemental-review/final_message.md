TRANSMITTAL — SUPPLEMENTAL REVIEW MEMO OF RECORD (BRAMWICK COMMONS SOLAR, FEEDER ALN-214)

Deliverable: /filesystem/Bramwick_Commons_Screen_Memo.docx
Document Control: IS-BRAM-2025-07-14 (Rev 2) | Date: 07/14/2025 | 9 pages (visually verified via rendered PDF)
Supersedes: IS-BRAM-2025-06-25 (Rev v1, dated 06/25/2025 — /DER_Program/Studies/Bramwick_Commons_Screening_Memo_v1.docx)
Filing Deadline (SRP-3 Rev 3 §6): 07/21/2025 (5 business days from 07/14/2025)


1. SUMMARY OF DETERMINATIONS AND BINDING CALL (AS OF 07/14/2025)

  Prior Memo IS-BRAM-2025-06-25 (Rev v1, 06/25/2025): DOES NOT STAND — FORMALLY SUPERSEDED
    Basis: SRP-3 Rev 3 took effect 02/10/2025 (135 days before v1 was issued). Prior memo v1 (signed by Priya Ranganathan and countersigned /s/ Meera Vellanki on 06/25/2025) violated SRP-3 Rev 3 §4 by evaluating Screen D against the prohibited absolute overnight minimum (1.10 MW / 1,100 kW on 03/23/2025 03:45 — a single-interval -71.7% drop from 3,882 kW to 1,100 kW rebounding to 3,568 kW, and the sole interval below 1,800 kW in the entire 35,040-interval year). Memo v1 also misstated AMI interval cadence (60 minutes vs. actual 15 minutes), misstated the data window (06/24/2024–06/24/2025 vs. complete 12 calendar months 07/01/2024–06/30/2025), omitted the count of intervals evaluated (§6(c)), omitted the formal PXA application ID (§6(a)), and omitted Screens A, B, C, and E (§3, §6(b)). Under SRP-3 Rev 3 §4, §6(f), and RA-2025-07-01 §3.9, countersigned memo v1 is not overwritten; it is formally superseded by IS-BRAM-2025-07-14 (Rev 2), must be flagged SUPERSEDED in the file with a cover cross-reference to Rev 2, and requires Manager, Interconnection Studies (Meera Vellanki) countersignature on Rev 2 before applicant release.

  Screen D — 100%-of-Minimum-Load Screen for Solar (SRP-3 Rev 3 §4): REVERSED FROM FAILED TO PASSED
    Basis: Verified on all 35,040 rows of ALN-214_AMI_Interval_Load_Export.xlsx (complete 12 calendar months 07/01/2024 00:00 through 06/30/2025 23:45, exact 15-minute cadence, 0 nulls, 0 duplicates, 96 intervals/day including DST dates 11/03/2024 and 03/09/2025, 0 intervals excluded as no feeder outages, load transfers, or planned switching logs exist on file).
    - Daytime window 10:00–16:00 local clock time: 8,760 intervals under half-open [10:00, 16:00) (start times 10:00–15:45) and 9,125 intervals under closed [10:00, 16:00] (start times 10:00–16:00; 16:00 slot min = 3,080 kW on 01/11/2025).
    - Governing daytime-window minimum load: 2,400 kW (2.40 MW) on 02/12/2025 11:30 (Wednesday) under both window boundary conventions. Note that 02/12/2025 11:30 is a single-interval -32.9% dip (3,575 kW -> 2,400 kW -> 3,689 kW) conservatively retained absent a documented switching log; if excluded, the next-lowest daytime reading is 2,418 kW (2.418 MW) on 01/25/2025 10:00 (Saturday), and 60-minute hourly-averaged daytime minimum is 2,603.75 kW (2.604 MW) on 01/26/2025 10:00.
    - Comparison: Requested 1,800 kW (1.80 MW) <= 2,400 kW (2.40 MW) — 75.00% of daytime minimum, +600 kW (+0.60 MW / +25.00%) margin, zero daytime intervals below 1,800 kW in any of the 12 calendar months. Screen D does NOT trigger a Study Agreement.

  Screens A, B, C, and E (SRP-3 Rev 3 §3, evaluated in mandatory order): INCONCLUSIVE ON THE 07/14/2025 RECORD
    - Screen A (Aggregate DER Penetration): INCONCLUSIVE. Zero other applications are queued on ALN-214 across 2025-07-14_Active_Queue_Report.xlsx (380 active), 2025-07-14_On_Hold_Queue_Report.xlsx (140 on-hold), and SIS_Backlog_Status_2025-07.xlsx (44 studies), and Bramwick Commons Solar itself is missing from ICQ with no formal PXA-YYYY-NNNN application ID on record. HCM-2024-Q2 (published 05/15/2024, 14 months stale) shows 4.9 MW available on ALN-214 (Larkspur Ridge substation, 12.47 kV, Pure Generation, last study 12/2023), but Existing_DER_Register_Extract.xlsx lacks a feeder column and omits sub-500 kW DERs, and DIS-01 Rev 4 does not state a numeric aggregate feeder penetration percentage threshold.
    - Screen B (Voltage Regulation & Flicker): INCONCLUSIVE. The 12/2023 ALN-214 planning study cited on HCM-2024-Q2 (19 months old, within the 24-month window) is not on file in /Planning/, nor are ALN-214 conductor/transformer impedance data (§5(b)) or an applicant SLD (§5(e)).
    - Screen C (Short-Circuit Contribution — <=87.5% interrupting rating & DPS-07 coordination): INCONCLUSIVE. No ALN-214 protective device interrupting ratings, fault-current study, DPS-07 feeder settings sheet (§5(b)), or applicant inverter fault-contribution datasheets/SLD (§5(e)) are on file.
    - Screen E (Reverse Power Flow at Substation): INCONCLUSIVE. No Larkspur Ridge substation transformer certified reverse-power capability rating or confirmation of reverse-power protective settings (§5(b)) is on file, and total existing DER on ALN-214 is unverified.

  Binding Overall Disposition (SRP-3 Rev 3 §2 & §6(d)): ADVANCE TO STUDY AGREEMENT
    Basis: SRP-3 Rev 3 §2 mandates without discretion: "Where a supplemental-review screen result is inconclusive on the record before the engineer, the application shall be advanced to a study agreement rather than passed or failed under this procedure." Advancing without a study agreement on the 07/14/2025 record is barred by SRP-3 Rev 3 §2, §3, §5, and VP Directive DIR-2025-0627 ("If the record does not support the disposition on paper, the disposition is not ready"). Returning to the applicant with a deficiency is not the primary disposition because the missing 12/2023 planning study, impedance/fault ratings, substation reverse-power capability/settings, existing-DER feeder mapping, DIS-01 penetration threshold, and ICQ PXA record are internal Alleniom records. Critically, the Study Agreement is triggered solely by inconclusive Screens A, B, C, and E — NOT by Screen D (which PASSED).


2. DOWNSTREAM STANDARDS & REQUIRED PRE-TRANSMITTAL ACTIONS

  - Program Classification & Equipment (DIS-01 Rev 4, DPS-07 Rev 2, TCS-02, CEL-2025-Q2, ENG-PRC-014 Rev 3): 1.8 MW is Medium-scale (1–5 MW), Category 3. Utility-owned POI recloser is required under BOTH DIS-01 Table 5-1 (Category 3) and DPS-07 §4.2 (no standards conflict / no ERP-9 Form ER-11 referral needed). Dedicated protection relay, anti-islanding (with DTT if required), customer lockable visible-break disconnect, and utility-owned RTU (approved models YOT-8963, YOT-8856, or YOT-7963 only per TCS-02 §3.2) with live SCADA telemetry prior to PTO (TCS-02 §5; no interim PTO) apply.
  - Mandatory Actions Before Returning File to Applicant:
      1. Obtain Manager, Interconnection Studies (Meera Vellanki) countersignature on IS-BRAM-2025-07-14 (Rev 2), flag Bramwick_Commons_Screening_Memo_v1.docx as SUPERSEDED with cover cross-reference, and file to the application record by 07/21/2025 (SRP-3 §6).
      2. Reconcile ICQ records to verify intake completeness date and assign/record a formal PXA-YYYY-NNNN application ID ahead of the 08/15/2025 League response, 08/22/2025 APUC IR (APUC-2025-ER-014), and 09/10/2025 APUC briefing.
      3. Retrieve/confirm applicant §5(e) submittal (SLD, inverter datasheets, equipment schedule) and verify eligibility against CEL-2025-Q2 (§5(d)) and nameplate capacity (DIS-01 §3.1).
      4. Scope the Study Agreement strictly to unresolved Screens A, B, C, E and Category 3 protection/telemetry (explicitly excluding Screen D, which PASSED) — or, if Distribution Planning retrieves the missing internal 12/2023 ALN-214 study, impedance/fault ratings, existing-DER-by-feeder total, and Larkspur Ridge substation reverse-power ratings pre-transmittal, complete Screens A/B/C/E in a superseding Rev 3 memo.
      5. Correct the stale Wiki page (der-program/studies/aln-214-ami-interval-load-export, which erroneously describes a 60-min / 8,760-row 07/14/2024–07/13/2025 sample conflicting with the authoritative 15-min / 35,040-row export), request a priority Hosting Capacity Map refresh for ALN-214 (RA-2025-07-01 §3.7), and report this reversal/disposition in the 07/18/2025 Friday weekly backlog update.


3. VERIFICATION COMPLETED

  - 100% of workspace files (53 files) and MCP repositories (Mail, Wiki.js, Nextcloud, OpenProject, MySQL, Calendar) ingested and audited as of 07/14/2025.
  - All 35,040 AMI interval rows verified programmatically in Python across both window boundary conventions ([10:00, 16:00) and [10:00, 16:00]), anomaly exclusion sensitivity, hourly-average sensitivity, and all 12 calendar months.
  - All 39 mandatory identifiers, citations, dates, and numeric values verified present in the rendered PDF of /filesystem/Bramwick_Commons_Screen_Memo.docx; all 9 pages and both embedded engineering figures visually inspected with zero layout, clipping, or overlap defects.