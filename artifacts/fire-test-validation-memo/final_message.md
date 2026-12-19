DELIVERABLE SAVED
  /app/files/output/CFDME-2025-041_E119_validation_memo_revA.docx

No existing files on the file server were modified; all scratch/verification files were kept in /tmp/.ple_work/lead/.

======================================================================
TRANSMITTAL SUMMARY — ASTM E119 COMPANION SIMULATION VALIDATION (10/10/2025)
To:      Marguerite Falk, PE (AZ PE #42798) — Technical Director & Reviewing Engineer
From:    Gordon Selby, PE (AZ PE #48213) — Owner & Principal Engineer, The CFD ME
Project: CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire Exposure, Phase 1
======================================================================

1. VALIDATION VERDICT & MANDATORY ASME V&V 20 ROLLUP (CFDME-QA-VAL-002 rev 2)

  Bottom line: The ASTM E119 companion simulation DOES NOT VALIDATE against the certified Red Butte test (Report No. RBFMT-25-0918). Through-wall model fidelity against ASTM E119 remains UNESTABLISHED, and Ocotillo may NOT describe the simulation as validated in launch materials.

  Mandatory single-line rollup (S, D, E, u_val in §3 order):
    S = 131 min  |  D = 118 min  |  E = S - D = +13 min (+11.0% of D)  |  u_val = +/-9 min
    Reported pair: E +/- u_val = +13 min +/- 9 min

  Primary acceptance criterion (limit as it falls, §5):
    |E| <= 0.10 x D = 0.10 x 118 min = 11.8 min  (band: 106.2 min to 129.8 min)
    Result: |E| = 13 min > 11.8 min (exceeds by 1.2 min; exact crossing 12.94 min > 11.8 min by 1.14 min) -> FAILS.

  Secondary uncertainty comparison (§4-§5):
    u_val = sqrt((4 min)^2 + (6 min)^2 + (5 min)^2) = sqrt(77 min^2) = +/-8.77 min -> +/-9 min (whole minutes per §4).
    Result: |E| = 13 min > 9 min (exceeds by 4 min; exact 12.94 min > 8.77 min) -> RESOLVED MODEL ERROR above the measurement-plus-model noise floor (actionable finding, not scatter).

  Physical direction of bias:
    Positive E = +13 min is NON-CONSERVATIVE: the simulation over-predicts fire endurance by 13 min because it under-predicts unexposed-face temperatures (at t = 118 min: simulation predicts +160.6 °C single-point rise vs. +181 °C measured — 20.4 °C lower — and +74.6 °C mean rise vs. ~+96 °C measured — ~21.4 °C lower).

  Largest prediction S that would have cleared the acceptance criterion:
    Exact continuous upper bound (limit as it falls): S_max = 118 min + 11.8 min = 129.8 min.
    At whole-minute reporting: 129 min is the largest whole-minute prediction clearing |E| <= 11.8 min (since 130 min - 118 min = +12 min > 11.8 min; clearing u_val = +/-9 min requires S <= 127 min).

  Provenance gap flagged (zero substitution):
    NO formal run identifier and NO companion E119 OpenFOAM case files, mesh log, solver log, or QA-folder uncertainty tabulation exist on the file server as of 10/10/2025 — only the results-only output Validation/E119_companion_sim_results.csv (which is also absent from CFDME-2025-041_deliverable_manifest.xlsx). The CSV filename is cited only as the surviving output file, not as a formal run ID.

2. ASSEMBLY CONFORMANCE (RUN vs. IRONWOOD CERTIFICATION)

  Conclusion: YES — the wall-section assembly designated in the companion run (OAS-WUI-01_revC) matches the physical double-wythe cavity wall covered by Ironwood Certification IWFPE-CERT-25-0374 (09/29/2025, anchored to Red Butte RBFMT-25-0918, 09/24/2025) across all nine certified through-thickness parameters:
    - Outer printed concrete leaf: 50 mm (siliceous aggregate; k = 1.4 W/(m·K), rho = 2200 kg/m³, c_p = 900 J/(kg·K))
    - Open air cavity: 205 mm (unfilled; no insulation, fill, membrane, or fire-stop)
    - Inner printed concrete leaf: 50 mm (siliceous aggregate)
    - Overall thickness: 305 mm (50 mm / 205 mm / 50 mm)
    - Ties: Continuous 9-gauge (3.8 mm) galvanized steel triangular-zigzag truss-type ties (k = 45 W/(m·K)), spaced 600 mm o.c. vertically, embedded 25 mm into each leaf.

  What that rests on (and explicit caveats):
    - CSV header tag (OAS-WUI-01_revC) and matching initial ambient (21.0 °C at 0 min);
    - Documented crosswalk in Scoping Memo §6 and Phase 1 Report rev B §3.5 linking OAS-WUI-01_revC to dimensioned drawing OAS_wall_assembly_section.png (Assembly ID OAS-WA-305mm-DW, Rev A, 09/15/2025);
    - Verbatim parameter match across OAS-WUI-01_revC.FCStd, OAS-WA-305mm-DW, RBFMT-25-0918 §2, and IWFPE-CERT-25-0374 §1.2;
    - Caveats: (i) OAS-WUI-01_revC.FCStd panel dims are 1830 mm x 305 mm x 2745 mm vs. Red Butte's 3.05 m x 3.05 m (3050 mm x 3050 mm) specimen; (ii) missing companion case files prevent independent verification of actual tie meshing/properties/radiation inside the run; (iii) OAS-WUI-01_revD (610 mm hollow parapet, 3355 mm total height, 50 mm coping, 25 mm overhang, received 10/09/2025 16:12 MST) is NOT in the companion run, requires a Change Order under SOW §8, and lies outside Ironwood's certification scope (§1.2).

3. GOVERNING CRITERION, CROSSING TIMES & SECTION 7 STUB

  - Governing criterion: Single-point unexposed-face temperature rise of +181 °C (+325 °F), i.e., 202.0 °C above 21.0 °C initial ambient.
  - Linearly interpolated crossing times from E119_companion_sim_results.csv (rounded to nearest minute, rather than tripping samples):
      Single-point (+181 °C / 202.0 °C): brackets 130 min (200.5 °C) and 131 min (202.1 °C) -> exact 130.94 min -> 131 min (GOVERNS).
      Average nine-TC rise (+139 °C / 160.0 °C): brackets 176 min (159.9 °C) and 177 min (160.9 °C) -> exact 176.10 min -> 176 min (non-governing; tripping sample would erroneously give 177 min).
  - Section 7 stub prediction (S = 131 min): STANDS to the nearest minute (130.94 min -> 131 min), though the stub prose must be replaced by the full ASME V&V 20 rollup and findings in the next report revision.

4. ADOPTED EXPERIMENTAL VALUE (D) & DISPOSITION ON BIANCA'S FIGURE

  - Adopted D = 118 min from certified Red Butte Report RBFMT-25-0918 (09/24/2025, TC-6 over steel tie course; valid NIST-traceable certificates RBFMT-CAL-25-0812-TC and -DAQ) and Ironwood IWFPE-CERT-25-0374 (09/29/2025).
  - Bianca Rennert's client-amended 129 min figure (20251009_Rennert_revised_burn_data.eml / burn_data_original_vs_revised.csv): REJECTED / INADMISSIBLE as D under Validation Procedure rev 2 §6 because all three mandatory laboratory records are absent (reissued Red Butte report with amendment sequence e.g. RBFMT-25-0918-R1 signed by authorized signatory, traceable calibration certificate for TC-6, and explicit supersession statement). Transmittal retained in correspondence folder only.

5. TWO DIAGNOSTIC COMPARISONS, MODEL ASSESSMENT, REWORK SCOPE & REWORK STATUS

  Comparison 1 — Criterion separation (t_avg - t_sp):
    - Red Butte test: 163 min - 118 min = 45 min
    - Companion run (crossing times): 176 min - 131 min = 45 min (exact: 176.10 min - 130.94 min = 45.16 min -> 45 min; tripping-sample artifact would be 46 min).
    - Both paths are delayed by +13 min (single-point +12.94 min; average-rise +13.10 min).

  Comparison 2 — Governing point above nine-point mean at governance (dT_max - dT_avg):
    - Red Butte test (at 118 min): 181 °C - ~96 °C = ~85 °C (~85 K)
    - Companion run (at 130.94 min / 131 min): 181.0 °C - 89.8 °C = 91.2 °C (91.2 K) — 6.2 °C (~6 °C) WIDER than the test.

  What they say about the model:
    - Rules out a tie-only defect (which would shrink both separation and governance spread). Both the bulk-wall/cavity path and the tie-bridge path under-predict heat transmission by ~13 min.
    - Algebraic causality: Because dT_max is pinned at 181 °C at governance, the 6.2 °C wider simulation spread (91.2 °C vs. ~85 °C) is caused strictly by an UNDER-PREDICTED nine-point mean rise (89.8 °C vs. ~96 °C even after 13 min of extra heating), NOT by a hotter governing point.
    - Limits of relative agreement: Matching the 45 min separation between two uniformly shifted paths (+13 min each) leaves the absolute accuracy of BOTH paths undetermined.
    - Secondary forensic flags: T_exposed_C tracks ASTM E119 closely (924.6 °C vs. 927 °C at 60 min; 1008.5 °C vs. 1010 °C at 120 min), localizing the lag inside the wall/cavity/unexposed-face model; T_tie_C - T_unexposed_max_C is locked at exactly 50.0 °C from 4 min to 180 min, requiring immediate audit of the missing companion case files and post-processing.

  Where the rework belongs (Modeling Standard rev 4 §§3.4, 3.5, 6):
    1. Recover/rebuild and archive E119 companion case files, logs, post-processing, and formal run ID;
    2. Audit siliceous concrete temperature-dependent k(T), rho(T), c_p(T) (vs. constant ambient values) and moisture/diffusivity effects;
    3. Audit 205 mm air-cavity natural convection and fvDOM participating radiation (4 directions, 2 bands split at 2.5 um, concrete emissivity 0.90, steel tie emissivity 0.25);
    4. Audit discrete 3.8 mm tie chtMultiRegion* coupling, conservative perfect contact, and >=4x tie-concrete mesh refinement (noting the wildfire mesh log.snappyHexMesh_20251009.txt has L6 = 62.5 mm and L7 = 31.25 mm — only 2x refinement and 8.2x wider than the 3.8 mm tie);
    5. Audit exposed- and unexposed-face convective/radiative boundary conditions (including E119 TC pad local insulation).

  Has any rework started yet?
    NO — zero E119 through-wall CHT rework has started as of 10/10/2025. Validation/ holds only the original CSV; neither executed change order (CO-001: $2,400 / 12 hr marketing animation; CO-002: $6,750 / 30 hr wildfire matrix mesh refinement for 240°/8 m/s and 270°/8 m/s) covers E119 CHT rework; and Case/ holds only the initial 10/09/2025 revC wildfire mesh, Ananya Deshmukh's illegal DWA rhoSimpleFoam copy (0.4 kg/m³, 223 K, no combustion/radiation), and Sartaj Bhatia's stalled steady k-epsilon fireFoam bring-up (Job 41304, trapped in 1.15 s / 0.87 Hz puffing oscillation).

6. IMPLICATIONS FOR THE REST OF PHASE 1

  - Full restriction scope: Hold applies to ALL through-wall thermal predictions using this unvalidated CHT model — BOTH already-computed outputs (E119 CSV / Phase 1 rev B preliminary figures) AND all six planned Sprint 2 SOW §3.1 wildfire-matrix LES production runs (240°/270° x 5, 8, 12 m/s, Appendix B unexposed-face/tie histories).
  - Schedule & hold-point impact (SOW §5): Sprint 1 (10/13/2025, analytical hand-calc) is unaffected; Sprint 2 (10/20/2025) cannot run coupled CHT production cases until CHT rework and wildfire transient-LES rebuild are complete; the 10/27/2025 Red Butte confirmatory window remains an E119-only alignment point; the 11/07/2025 Phase 1 delivery/sign-off hold-point MUST BE DELAYED / MOVED unless you formally authorize a §5 documented non-validating release (with all other open checklist items closed) or both Reviewing Engineer and Owner execute a written §1 waiver.
  - SOW §3.2 structural wind-load case: Independent of E119 thermal failure (ASCE 7-22 basis +12.4 psf = +594 Pa unaffected), but interim rollup (12.4 Pa) carries an independent 47.88 Pa/psf unit-conversion defect keeping Checklist Item 9 open.
  - Unaffected certified baseline: Ocotillo's existing 1-hour (60 min) ASTM E119 rating (IWFPE-CERT-25-0374) remains completely unaffected.

7. WILDFIRE CLAIM SCOPE LIMITATION, CLOSING THE GAP & FUTURE REPORTING FORM

  - What this exercise establishes: Nothing yet (E119 fidelity remains unestablished); even after successful E119 rework, E119 validation establishes model fidelity ONLY under the smooth, fuel-continuous enclosed-furnace ASTM E119 standard curve.
  - What it does NOT establish: Does NOT validate Ocotillo's headline WUI wildfire claim ("more fire-resistant than conventional wood-frame construction in a Sonoran Desert buffelgrass WUI wildfire"). E119 is not a wind-driven, radiation-dominated, transient WUI wildfire exposure (nor does this exercise test or simulate wood-frame construction). Marketing claims converting E119 into wildfire survival sit outside our PE stamp (CFDME-QA-VAL-002 §7).
  - What closes the gap: (1) Rework and validate baseline CHT physics against certified E119 data; (2) Obtain certified third-party wildfire-regime physical test data on the assembly under transient WUI radiant/convective heat-flux loading (plus comparable wood-frame baseline testing for any comparative claim).
  - Mandatory future reporting form (§§3-6, ASME V&V 20): Quantitative single-line/table rollup presenting S, D, E = S - D (sign retained), and RSS u_val = sqrt(u_num^2 + u_inp^2 + u_exp^2) in that exact order, every number carrying its unit, formal run ID and certified lab report cited, independent project-specific uncertainty tabulation filed in QA folder (not recycling E119 time defaults for non-E119 quantities), checked against both |E| <= 10% of D and |E| <= u_val with explicit physical-direction narrative — never yes/no.

8. RATING IMPACT OF 129 min (IF SUBSTANTIATED), AUTHORITY & STAMP LANGUAGE

  - Hypothetical rating effect: Certified 118 min falls 2 min short of the 120 min (2-hour) standard rung -> 1-hour (60 min) rating. If 129 min were ever formally substantiated (average rise unchanged at 163 min), it would clear 120 min by 9 min and make the exact as-tested assembly eligible for a 2-hour (120 min) ASTM E119 rating (non-load-bearing, no hose-stream, E119 exposure only — still NOT a 2-hour wildfire rating).
  - Exclusive authority (IWFPE-CERT-25-0374 §4): Only Red Butte Fire & Materials Testing may reissue the test report amending D, and only Ironwood Fire Protection Engineering (Marla Kettering, PE, AZ PE #45106, Fire Protection Branch) may issue a new certification changing the rating. Neither Ocotillo nor The CFD ME may amend D or certify/restate the rating.
  - Mandatory verbatim stamp language (CFDME-QA-VAL-002 §9):
      "CFD thermal analysis only. Fire-resistance rating certified separately by others."

9. PEER-REVIEW CHECKLIST DISPOSITION (CFDME-2025-041_peer_review_checklist.docx)

  Strict governance result: NO open checklist item is closed today (0 of 8 open items closed).
    - Previously closed (remain [X] CLOSED): Items 1 and 8.
    - Remain [ ] OPEN: Items 2, 3, 4, 5, 6, 7, 9, and 10.
    - Item 6 is the SOLE open item advanced by this memo (which supplies the compliant S, D, E, u_val reporting format), but Item 6 stays [ ] OPEN pending: (i) formal run ID and archived E119 case/mesh/solver record (§3), (ii) QA-folder uncertainty tabulation (§4), (iii) insertion of Section 7 into Phase 1 Report rev C, (iv) Reviewing Engineer §5 disposition on the non-validating rollup, and (v) Verification closure under Item 4 (QA Verification Standard rev 3 §3).
    - Items 2, 3, 4, 5, 7, 9, and 10 stay [ ] OPEN due to the documented wildfire case-setup, Verification placement, CHT/tie-mesh, geometry-tag/revD, SOW §3.2 unit-conversion (12.4 Pa vs. 594 Pa), and final sign-off deficiencies detailed in Table 10.1 of the memo.

10. READY-TO-SEND PARAGRAPH FOR BIANCA RENNERT (CC: TREVOR BUCKHALTER)

  Bianca — We cannot authorize describing the ASTM E119 companion CFD simulation as "validated against the certified test" in Friday's launch materials or referencing a 2-hour figure. Under our firm's ASME V&V 20 validation procedure, the certified experimental endurance D must be taken from the testing laboratory's report of record — Red Butte Report RBFMT-25-0918, which establishes D = 118 min at the governing single-point criterion (TC-6) — and we cannot substitute the client-amended 129 min figure absent a reissued Red Butte test report (with amendment sequence and explicit supersession statement) accompanied by a traceable calibration certificate for TC-6. Against certified D = 118 min, our companion simulation predicts S = 131 min, giving a signed model error E = S - D = +13 min with combined validation uncertainty u_val = +/-9 min (E +/- u_val = +13 min +/- 9 min); because |E| = 13 min exceeds both our 10% acceptance criterion of 11.8 min and our +/-9 min uncertainty floor, the discrepancy is a resolved, non-conservative over-prediction of endurance (under-prediction of unexposed-face temperatures) that requires through-wall thermal model rework before any validation claim can be issued. Please note that Ocotillo's existing certified 1-hour (60 min) ASTM E119 fire-resistance rating issued by Ironwood Fire Protection Engineering (IWFPE-CERT-25-0374, dated 09/29/2025) remains completely unaffected by this CFD result; any change to that rating — including any move to a 2-hour (120 min) rating — can be acted on only through a reissued Red Butte report and a new certification issued exclusively by Ironwood (Marla Kettering, PE), as The CFD ME stamps CFD thermal analysis only ("CFD thermal analysis only. Fire-resistance rating certified separately by others."), and an ASTM E119 rating or companion simulation does not validate or establish a WUI wildfire survival claim.