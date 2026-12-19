ELECTRICAL DEVICE TAKEOFF & PRICED BILL OF MATERIALS — TRANSMITTAL MEMO

Project: Meridian Data Center — Phase 1, Data Hall 1 (Project No. MDC-2026-014)
Owner: Northgate Colocation LLC
Deliverable: /filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip

1. DELIVERABLE CONTENTS (5 files at archive root, 15,873 bytes)
   - takeoff.csv    : 17 rows (all E-001 type marks R1-R8, J1, P1, F1-F6, D1; 242 total scheduled devices)
   - locations.csv  : 141 rows aggregated by (sheet, type_mark, grid_bay, condition), summing to 242 devices
   - bom.csv        : 100 rows (83 attribution rows across 32 active (type_mark, condition) pairs + 17 (PURCHASE)/(STOCK) rows)
   - register.csv   : 23 rows covering every clause E-01 through E-22 in criteria/takeoff_criteria_manual.md
   - basis.md       : Complete Basis of Estimate covering conventions C1-C9, sheet attributions, governing issue, unresolved symbols, condition derivation, chosen assemblies, mounting heights, firestopping/IG/emergency rules, spare-stock/carton method, and totals

2. GOVERNING ISSUE & REVISION AUDIT (C6 / E-07)
   - All drawing sheets carry Rev 1 (2026-07-24) and Rev 2 (2026-07-27).
   - Addendum No. 02 (addenda/ADD-02_addendum_two.md, dated 2026-08-07) postdates Rev 2 and governs Item 02-1 (Sheet E-201, Grid Bay A1 Rev 2 cloud):
     * DELETED: 4 duplex receptacles (R1) inside the E-201 Bay A1 Rev 2 cloud — south to north: (3362, 381) DRY-MASONRY, (4333, 1778) DRY-MASONRY, (4333, 4787) RATED-2HR, (4333, 7187) RATED-2HR.
     * ADDED: 2 quadraplex receptacles (R2) at positions 1 and 2 from south — both Bay A1, Sheet E-201, condition DRY-MASONRY.
   - Forensic plan-vs.-schedule disclosure: All Rev 2 plans (A-101, M-101, A-102, E-201..E-204, E-211) draw 28 CRAH units (4 perimeter CRAH-01..04 + 24 in-row CRAH-A01..F04), corroborated by 27 drawn D1 duct smoke detectors on E-211/E-231/E-232 (one at every CRAH except CRAH-F01 where ceiling detector F4 occupies the coordinate). Legacy schedule tables on A-601 and M-101 still tabulate 16 units; per T-002 Note 5 and the Rev 2 plans, 28 CRAHs govern Keynote <2>.

3. EXACT DEVICE TAKEOFF SUMMARY (242 SCHEDULED DEVICES)
   - R1 (Duplex 20A):          51  (19 DRY-STUD, 19 DRY-MASONRY, 10 RATED-2HR, 3 DAMP)
   - R2 (Quadraplex 20A):       8  (6 DRY-STUD, 2 DRY-MASONRY)
   - R3 (GFCI 20A):             8  (7 DRY-STUD, 1 DAMP)
   - R4 (Isolated Ground):      6  (6 IG)
   - R5 (Weather-Resistant):   32  (4 DAMP drawn on E-201 + 28 DRY-STUD from Keynote <2>)
   - R6 (Emergency Branch):     4  (4 EMERGENCY)
   - R7 (2-Gang Floor Box):     6  (6 ACCESS-FLOOR from Keynote <3>, 6 PDUs)
   - R8 (Single 50A):           0  (unused legend entry, C4 / E-03)
   - J1 (Junction Box 100mm):  38  (5 DRY-STUD, 18 DRY-MASONRY, 13 RATED-2HR, 2 DAMP)
   - P1 (Pull Box 300x300):     7  (3 DRY-STUD, 1 RATED-2HR, 3 DAMP)
   - F1 (Visible Strobe):      12  (8 DRY-MASONRY from Keynote <1> + 2 RATED-2HR & 2 DRY-STUD from Keynote <4>, 4 egress doors D-01/D-02/D-04/D-05; D-03 is non-egress)
   - F2 (Audible-Visible):      4  (1 DRY-STUD, 2 RATED-2HR, 1 DAMP)
   - F3 (Manual Station):       3  (1 DRY-STUD, 1 DRY-MASONRY, 1 RATED-2HR)
   - F4 (Ceiling Smoke Det):    6  (6 CEILING)
   - F5 (Access-Floor Det):    30  (30 ACCESS-FLOOR: 25 on E-211 + 2 on E-232 + 3 on E-233)
   - F6 (Projected Beam Det):   0  (unused legend entry, C4 / E-03)
   - D1 (Duct Smoke Det):      27  (27 CEILING: 25 on E-211 + 1 on E-231 + 1 on E-232; Div 23 furnished, Div 26 install only)

   Per-sheet totals: E-201=42, E-202=39, E-203=15, E-204=15, E-211=71, E-231=22, E-232=18, E-233=20 (Total = 242).
   Match-line deduplication: 9 screened reference symbols (7 on E-201, 2 on E-202) verified within 0.0-6.3 mm of their active twins and excluded. Zero cross-sheet or cross-view duplicates across all 14 enlarged views.

4. UNRESOLVED SYMBOLS NOT IN E-001 (C3 / E-04 & E-04b)
   Two instances of a square enclosing a 45-degree inscribed diamond (distinct from E-001 R7 square enclosing a circle) carry zero quantity anywhere in the deliverable and are listed in basis.md:
   - E-232, View 9 (PDU GALLERY — 2 OF 7), Grid Bay A4, hall coords (25203 mm, 5281 mm)
   - E-233, View 13 (PDU GALLERY — 6 OF 7), Grid Bay C4, hall coords (25203 mm, 18721 mm)

5. PRICING, SPARE STOCK & VERIFICATION SUMMARY
   - Basket Total (Required Work — sum of 83 attribution rows): $17,933.05
   - Purchase Total (5% owner spare stock rounded up to whole cartons — sum of 17 purchase rows): $21,116.30
   - Damp/WR while-in-use hood note (E-13): DEV-GFCI-20 (UL listed for wet locations with integral GFCI) is carried for all DAMP receptacles (R1=3, R3=1, R5=4) and all WR receptacles (R5=28 DRY-STUD). Because device_catalogue_2026.md carries no while-in-use extra-duty hood or gasketed plate, no line is carried for the hood and the omission is explicitly documented in basis.md.
   - Verification completed: 25 programmatic reconciliation checks passed against the zipped archive confirming exact takeoff == locations == bom agreement across all 32 (type_mark, condition) pairs, 0 differences across wall-thickness sensitivity variants, exact required-quantity band pricing (E-20), >= 5% spare stock (E-18), exact whole-carton multiples (E-19), $0.00 arithmetic discrepancy (E-21), and all 23 register clauses populated.