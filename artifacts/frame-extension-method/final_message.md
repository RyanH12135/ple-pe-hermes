ENGINEERING TRANSMITTAL — THREE-LIFT RC FRAME EXTENSION METHOD PACKAGE

1. Deliverable Archive & Files Issued
Packaged archive (graded artifact):
  /filesystem/field_eng__constructability_4d__blind/output/submission.zip (17,214 bytes)

Loose constituent files in /filesystem/field_eng__constructability_4d__blind/output/:
  - construction_sequence.csv   (294 activities, exact issued IDs/durations/crane hours/logic + Clause 7.2 exclusivity)
  - stability_check.csv         (42 zone-lifts, lateral demand/capacity, all verdict=pass)
  - occupancy_report.csv        (42 zone-lifts, exact day-level and crane-hour reconciliation)
  - temporary_works.json        (designer, drawing_reference TWP-09-TW-REV-C-001, full design for all 42 zone-lifts)
  - constraint_register.csv     (94 verified rows across TWP-09 Rev C and all five adopted 29 CFR 1926 standards)
  - method_note.md              (1,433 words, includes precedence, striking/reshoring, governing constraints, margins, and LivingBIM CC BY 4.0 attribution)

All scratch and verification scripts were kept strictly in /tmp/.ple_work/lead/.

2. Governing Document Precedence
  - TWP-09 Revision C (rules/TWP-09_temporary_works_procedure.md + rules/TWP-09_parameters.csv) governs and supersedes TWP-09 Revision B (rules/TWP-09_rev_B_SUPERSEDED.md). No Rev B limits (310 d, 4,500 sf, 160 ft, 10 gangs, 12 hr, 10 ft reshores, 21 d cure, unreshored early strike) are used or registered.
  - Issued programme/activity_list.csv and programme/precedence_index.csv govern and supersede programme/SUPERSEDED_baseline_programme_revA.csv (which had 4-day SHOR durations and omitted L2/L3 vertical SCST->SCAF links).
  - method_statements/MS-14_facade_replacement_OTHER_SCOPE.md is excluded as a separate future facade scope and is not cited in constraint_register.csv.
  - Adopted OSHA standards in force: 29 CFR 1926.451 (and .450 definitions), 1926.703, 1926.250, 1926.34, and 1926.1408 (Option 3 / Table A).

3. Verified Engineering & 4D Schedule Summary (Independent Re-Simulation: 0 Failures)
  - Programme completion:          Day 199 / 250 days (51-day schedule margin; final L4 reshore removal on Day 218)
  - Mean zone-lift finish day:     93.55 days (sum of finish days = 3,929; mean programme cost = 374.2 units)
  - Mean temporary-works cost:     603.1 units (mean total zone-lift price = 977.3 units; min 530, max 1,610)
  - Peak tower crane usage:        9.87 / 10.00 hr/day (single standing position CP-C for all 42 zone-lifts)
  - Peak concurrent gangs:         7 / 8 activities per day
  - Peak shoring yard stock:       3,589.3 / 3,600.0 sf (3,595.0 / 3,600.0 sf under conservative 100%+25% striking-day overlap)
  - Peak scaffold face stock:      111.06 / 120.00 ft (112.0 ft even on gross bay length)
  - Peak laydown occupancy:        16 / 16 units
  - Peak stair cores shored:       1 / 1 per day (Z-A-N, Z-B-S, Z-E-S; two egress cores continuously open per TWP-09 7.3 & 29 CFR 1926.34)
  - Vertical zone exclusivity:     0 overlaps across L2/L3/L4 in all 14 zones (TWP-09 7.2)

4. Temporary-Works Design Basis & Margins
  - Primary shoring: SP-16 posts (16.0 ft max extension >= 13.836 ft required; 6,000 lb rated capacity) at 4.0 ft grid on pump-placed unoccupied zone-lifts (372.6 psf -> 5,961.6 lb/post <= 6,000 lb) and 3.5 ft grid on occupied L2 bands A-C (387.6 psf with 15 psf protective deck -> 4,748.1 lb/post) and crane-and-bucket bands E-G (397.6 psf with 75 psf live load -> 4,870.6 lb/post). Full orthogonal bay post counts ceil(Lx/s)*ceil(Ly/s) satisfy both area and directional grid spacing.
  - Striking & reshoring: All 42 zone-lifts strike at early-strike age (7 d M40-PUMP; 4 d M50-HE) with simultaneous RS-16 reshoring on an 8.0 ft x 8.0 ft grid (install_day = STRK.start_day, remove_day = POUR.finish_day + 28).
  - Scaffolds: SF-3 with 3 PL-95 planks (28.5 in >= 18 in; 4,500 lb >= 4*MIL + plank weight) on light (750 lb) and medium (1,000 lb) zones; SF-5 with 5 PL-95 planks (47.5 in <= 60 in; 7,500 lb >= 4*1,750 + 225 lb) on heavy-duty bands E-G. Rest platforms provided on L3 (35.42 ft) and L4 (52.08 ft) (platform_levels = 2) with hook_on_ladder access. Guardrails at 42 in on all open sides/ends; front edge gap 12 in <= 14 in; ties per 29 CFR 1926.451(c)(1)(ii) ([13.0], [13.0, 32.5], [13.0, 32.5, 52.0] for SF-3; [], [19.5], [19.5, 45.5] for SF-5; 3 tie columns on 30 ft Band B, 2 elsewhere); 2x10 x 24 in timber mud sills keeping bearing pressure <= 970 psf (<= 2,000 psf).
  - Lateral stability: 2% notional vertical load (6,026–9,512 lb) governs over 12 psf wind in all 42 zone-lifts. 31 zone-lifts use adjacent_diaphragm (braced_bays = 0, each verified with >= 1 full day slack past adjacent slab early-strike age prior to SHOR.start_day); 11 starter/unbraced zone-lifts use XB-1 temporary cross-bracing (2 bays = 8,000 lb, or 3 bays = 12,000 lb on Band B).
  - Tower crane & OHL-1: Single position CP-C (98.0, 118.0) reaches every zone centroid within 105.14 ft <= 140 ft with >= 7.4% rated capacity margin across all picks (including 13,674 lb 30"x30" columns in Band D). Option 3 adopted for the 34.5 kV uninsulated north line (155.0 ft away; Table A min_approach_ft = 10.0 ft); demarcated_radius_ft = 135.0 ft encloses every zone corner while maintaining 20.0 ft clearance from the line.

5. Attribution
Building geometry, elevations, column grid/sections, slab thickness, and stair cores are derived from the LivingBIM Dataset (DOI 10.5281/zenodo.17934615, licensed CC BY 4.0).

6. Engineering Conclusion
GO FOR ISSUE: All 42 zone-lifts, 294 activities, temporary-works checks, site-wide daily resource limits, cross-file reconciliations, and constraint-register provenance checks pass with zero failures.