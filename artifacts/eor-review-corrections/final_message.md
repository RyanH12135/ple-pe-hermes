ENGINEERING TRANSMITTAL MEMO
Work Order 74213 — Fleet Data Center Increment 2, NSA Ventura Bay, CA
Deliverable: /filesystem/dc_structural__eor_revision__blind/output/submission.zip

1. DELIVERABLE SUMMARY
   Archive: /filesystem/dc_structural__eor_revision__blind/output/submission.zip
   Size: 27,378 bytes compressed (53,424 bytes uncompressed); 7 top-level files:
   - disposition_register.csv (34 EOR review comments: 16 BP-2, 18 BP-3)
   - sheet_index.csv (56 total sheets: 31 BP-2, 25 BP-3, ordered per ERDC/ITL SR-24-3 Table 2-3 and Section 2.4.4.2)
   - revision_log.csv (33 issued sheets: 16 BP-2 Amendment 0003 rows, 17 BP-3 pre-advertisement no-entry rows)
   - issue_plan.csv (33 issued sheets packaged into 3 BP-2 bundles and 2 BP-3 bundles)
   - continuation_sheet.md (BP-2 Amendment 0003 Continuation Sheet per FC 1-300-09N Figure 18-1 including GI-001 Drawing Index and Document 00 01 15 List of Drawings; no-amendment statement for BP-3)
   - constraint_register.xlsx (62 atomic governing requirement rows, zero uncached formulas, zero non-governing standards)
   - design_basis.md (single fenced JSON block plus narrative resolutions)

2. ISSUE STATES, SCHEDULE, AND BACKCHECK WINDOWS
   Production start: 2026-08-31 (CO Memorandum dated 26 August 2026, paragraph 5).
   - BP-2 (Solicitation N40085-26-R-2041, advertised 2026-07-06, bid opening 2026-09-28):
     Issue state: AMENDMENT, Change Number 0003 (sequential mark 3).
     Backcheck window: 15 calendar days prior to bid opening (ER 415-1-11 paragraphs 6.e.(4) and 6.g), giving 13 available production days (deadline 2026-09-13).
     Production duration: ceil(16/4) + 3*3 + 1 = 14 calendar days -> delay_days = 1 (extension charge $2,740).
   - BP-3 (Solicitation N40085-26-R-3018, scheduled advertisement 2026-11-09 per controlling CO Memo paragraph 3, bid opening 2026-11-12):
     Issue state: PRE_ADVERTISEMENT_REISSUE, Change Number "" (no Continuation Sheet).
     Backcheck window: 30 calendar days prior to advertisement (ER 415-1-11 paragraph 6.g), giving 40 available production days (deadline 2026-10-10).
     Production duration: ceil(17/4) + 2*3 + 1 = 12 calendar days -> delay_days = 0 ($0 extension charge), avoiding $4,080 in revision marks, >=$1,560 in overflow charges, and >=$51,360 in bid-opening delay under post-advertisement Amendment.

3. MARKUP SCREENING, NON-CONCURRENCE OPTIMIZATION, AND TRANSITIVE SWEEP
   - Void markups (10 total: 5 BP-2, 5 BP-3; closed as VOID, NOT_APPLICABLE):
     * Out-of-discipline PE registration (FAR 52.236-25, FC 1-300-09N para 2-5): EOR-2-015 (Electrical PE on M-301), EOR-3-016 (Electrical PE on A-501), EOR-3-018 (Civil PE on A-502).
     * Author absent from reviewer roster / unverified registration (FAR 52.236-25, FC 1-300-09N para 2-5): EOR-2-017 (G. Halvorsen on S-201), EOR-3-022 (C. Ballantyne on E-102).
     * Unregistered Construction Representative (FAR 52.236-25, FC 1-300-09N para 2-5): EOR-2-027 (K. Aoyama on M-501).
     * Undated markup annotations lacking creation/modification timestamps (ER 1165-2-217 para 4.7.1.5): EOR-2-019 (S-501), EOR-3-020 (S-501).
     * Markups placed on superseded 90%/60% submittal prints (ERDC/ITL SR-21-6 Section 2): EOR-2-021 (S-102 90% print), EOR-3-012 (T-501 60% print).
   - Prior 60% elevated closures (2 total; closed as CLOSED_ELEVATED per ER 1165-2-217 para 5.9.1.2 and review checklists dated 2026-03-27, not reopened): EOR-2-033 (S-002), EOR-3-036 (A-301).
   - Valid directive comments (14 total; all CONCUR and INCORPORATED):
     * BP-2: EOR-2-001, EOR-2-004 (deletion on S-502 View A sweeping E-101, E-501, M-101, M-401, M-501, M-502, S-102, S-301), EOR-2-006, EOR-2-009, EOR-2-023 (adds M-502A, sweeps E-101, M-101), EOR-2-025 (adds S-201A).
     * BP-3: EOR-3-002 (sweeps A-101, A-301), EOR-3-004 (deletion on S-501 View A sweeping A-101, A-301, A-501, E-102, E-501, S-101), EOR-3-006 (sweeps A-102), EOR-3-008, EOR-3-010 (sweeps E-102), EOR-3-014, EOR-3-024 (adds A-402), EOR-3-026 (adds M-502).
   - Preferential comments (8 valid non-directive Blue clarifications, ER 1165-2-217 para 5.8.5):
     * BP-2: NON_CONCUR on EOR-2-011 (saves $556.80 vs re-issuing C-501 and impacted C-301 at identical 14-day schedule); CONCUR on EOR-2-013, EOR-2-029, EOR-2-031.
     * BP-3: NON_CONCUR on EOR-3-030 (avoids adding S-301 + S-102 and avoids forcing a 3rd PDF bundle, saving >$4,900); CONCUR on EOR-3-028, EOR-3-032, EOR-3-034.
   - Drawing Index GI-001 is re-issued in both packages; out-of-scope Fire Protection log and all 4 non-amendment PPIs/RFIs are excluded.

4. LAYER PRECEDENCE, OVERFLOW OPTION, PACKAGING, AND TITLE BLOCK DEFECTS
   - Revision-graphics layers: Per FC 1-300-09N paragraph 12-3.3.4 (Chapter 12 > DoD A/E/C CAD/Graphics Standards > NCS), Chapter 12's Z-ANNO-REVC/Z-ANNO-REVS requirement in paragraph 12-3.6.1 governs post-construction Record Drawings only (as seen in record_fy23/). For pre-award Amendment drawings, precedence steps down to ERDC/ITL SR-24-3 Section 4.2.1 and Appendix A (matching active bp2_current PDF layers): BP-2 uses ["G-ANNO-REVC", "G-ANNO-REVS"]; BP-3 uses [].
   - BP-2 Revision (Issue) block overflow (8-row capacity, ERDC/ITL SR-23-1 Section 7.3, applied set-wide): Selected Option 2 (spill to ROW_POSITION 9 on the 6 full re-issued sheets: C-101, M-101, S-101, S-102 have 1 block -> $0; M-501 [3 blocks] and S-502 [4 blocks] -> 2 * $880 = $1,760), saving $1,360 over Option 1 (6 * $520 = $3,120). BP-3 overflow is NONE.
   - Packaging (FC 1-300-09N paras 12-3.5.1 and 12-3.5.2.1; <=50 MB, <=50 sheets, zero split disciplines):
     * BP-2 (3 bundles): 74213Amend0003dwg1of3.pdf (GI + M-, 7 sheets, 48.6 MB); 74213Amend0003dwg2of3.pdf (C- + E-, 4 sheets, 32.6 MB); 74213Amend0003dwg3of3.pdf (S-, 5 sheets, 38.3 MB).
     * BP-3 (2 bundles): 74213dwg1of2.pdf (GI + A- + T-, 10 sheets, 48.7 MB); 74213dwg2of2.pdf (S- + M- + E-, 7 sheets, 42.5 MB).
   - Title block defects on re-issued sheets (FC 1-300-09N paras 2-5 and 12-4.1):
     * BP-2: S-301 (CHK_EQUALS_DRW: DRW=CHK=RCM), E-501 (SEAL_DISCIPLINE_MISMATCH: MECHANICAL seal on electrical sheet). Unchanged C-102 (CHK=DES=PDN) is outside re-issue scope.
     * BP-3: A-501 (CHK_EQUALS_DES: DES=CHK=HGB), M-101 (SEAL_DISCIPLINE_MISMATCH: ELECTRICAL seal on mechanical sheet). Unchanged T-101 (CHK=DRW=TDM) is outside re-issue scope.

5. VERIFIED COST LEDGERS (USD)
   BP-2 (AMENDMENT 0003):
     bundles_usd:          $14,400.00  (3 * $4,800)
     sheets_usd:           $19,678.64  (14 * $1,150 + 137.64 in2 * $26/in2)
     added_sheets_usd:     $12,800.00  (2 * $6,400: S-201A, M-502A)
     revision_marks_usd:    $3,840.00  (16 * $240)
     overflow_option_usd:   $1,760.00  (Option 2 set-wide: M-501, S-502)
     non_concurrence_usd:   $2,400.00  (1 * $2,400: EOR-2-011)
     delay_usd:             $2,740.00  (D=1: 2,600*1 + 140*1^2)
     TOTAL BP-2:           $57,618.64

   BP-3 (PRE_ADVERTISEMENT_REISSUE):
     bundles_usd:           $9,600.00  (2 * $4,800)
     sheets_usd:           $21,203.04  (15 * $1,150 + 152.04 in2 * $26/in2)
     added_sheets_usd:     $12,800.00  (2 * $6,400: A-402, M-502)
     revision_marks_usd:        $0.00
     overflow_option_usd:       $0.00
     non_concurrence_usd:   $2,400.00  (1 * $2,400: EOR-3-030)
     delay_usd:                 $0.00  (D=0)
     TOTAL BP-3:           $46,003.04

6. INDEPENDENT VERIFICATION STATUS
   - ZIP archive structure, exact 7 filenames, and size caps: PASS.
   - Schema validation across all 4 CSVs, constraint_register.xlsx (0 formulas), and design_basis.md JSON: PASS.
   - Cross-file sheet/comment/bundle/void reconciliation and area sensitivity (inner vs bbox <=0.24% vs 0.50% tolerance): PASS.
   - Licensing check against all 10 standards PDFs and 2 CFR XMLs: PASS (zero >=10-word verbatim runs vs 16-word hard limit).
   - Citation check of all authority-introduced clauses against shipped governing documents: PASS.