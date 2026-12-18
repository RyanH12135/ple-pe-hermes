Deliverable saved:
  /app/files/output/CFDME-2025-041_E119_Validation_Memo_revA.docx

No existing files on the file server were modified (50 original project/firm files unchanged; scratch and verification scripts kept solely under /tmp/.ple_work/lead/).

========================================================================
TRANSMITTAL SUMMARY — ASTM E119 COMPANION SIMULATION VALIDATION (10/10/2025)
To: Marguerite Falk, PE (AZ PE #42798)   |   From: Gordon Selby, PE (AZ PE #48213)
Project: CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1)   |   Rev: rev A (Unstamped Draft)
========================================================================

1. MANDATORY ASME V&V 20 VALIDATION ROLLUP (Validation Procedure rev 2 §§3–5)

  Single-line rollup (order S, D, E, u_val):
    S = 131 min  |  D = 118 min  |  E = +13 min  |  u_val = ±9 min

  Exact interpolated crossing & thresholds (limits as they fall, times to nearest min):
    - Simulation prediction, S:         131 min (exact linear crossing 130.94 min for 181 °C rise above 21.0 °C ambient, i.e., 202.0 °C surface, bracketed between 130 min at 200.5 °C and tripping sample 131 min at 202.1 °C).
    - Certified experimental value, D:  118 min (Red Butte Fire & Materials Testing Report RBFMT-25-0918, 09/24/2025, §§5.2–5.3, single-point 181 °C rise at TC-6; certified 1-hour / 60 min rating in Ironwood Certification Memorandum IWFPE-CERT-25-0374, 09/29/2025, Marla Kettering, PE, AZ PE #45106).
    - Signed model error, E = S - D:    +13 min (exact +12.94 min; +10.96% of D).
    - Validation uncertainty, u_val:    ±9 min (exact ±8.77 min = sqrt((4 min)^2 + (6 min)^2 + (5 min)^2) = sqrt(77 min^2), from Validation Procedure rev 2 §4 defaults: u_num = ±4 min, u_inp = ±6 min, u_exp = ±5 min).
    - Primary acceptance criterion:     |E| <= 10% of D = 11.8 min (limit as it falls).
    - Comparison vs. criterion:         |E| = 13 min (12.94 min exact) > 11.8 min -> FAILS by 1.2 min rounded (1.14 min exact).
    - Comparison vs. u_val:             |E| = 13 min (12.94 min exact) > 9 min (8.77 min exact) -> exceeds u_val by 4 min rounded (4.16 min exact; ratio = 1.47 dimensionless). Discrepancy is a RESOLVED MODEL ERROR above the noise floor, not measurement-plus-model scatter, and is an actionable finding per §5.
    - Physical direction of E:          E = +13 min > 0 min -> NON-CONSERVATIVE bias. The model predicts LOWER unexposed-face temperatures than measured (at 118 min, simulation predicts ΔT_max = 160.6 °C vs. measured 181 °C, low by 20.4 °C; and ΔT_avg = 74.6 °C vs. measured ~96 °C, low by ~21.4 °C) and therefore over-predicts fire-endurance time.
    - Largest passing prediction:       S_max = 129.8 min continuous (118 min + 11.8 min, limit as it falls); largest whole-minute value clearing 11.8 min is 129 min (|129 min - 118 min| = 11 min <= 11.8 min; 130 min fails at |130 min - 118 min| = 12 min > 11.8 min). Even at 129.8 min or 129 min, |E| would still exceed u_val = 9 min.
    - Verdict:                          Model fidelity against ASTM E119 REMAINS UNESTABLISHED. Deliverable cannot be released with an unqualified validation claim, and Ocotillo cannot describe the simulation as "validated against the certified test."

  Provenance / evidence gaps audited on disk (10/10/2025):
    - NO formal simulation run identifier exists on the file server. Only the results-only table Validation/E119_companion_sim_results.csv (header tag OAS-WUI-01_revC) is present; no companion case directory, mesh, solver dictionaries, solver log, or run record is archived (a filename cannot substitute for a missing formal run ID per §3).
    - NO project-specific tabulation of u_num, u_inp, u_exp exists in the project QA folder (required prior to publishing u_val per §4).

2. ASSEMBLY IDENTITY & CERTIFICATION COVERAGE

  - On documentary and geometry-specification records, OAS-WUI-01_revC in E119_companion_sim_results.csv matches parameter-for-parameter the assembly tested in Red Butte RBFMT-25-0918 §2, certified in Ironwood IWFPE-CERT-25-0374 §1.2, modeled in OAS-WUI-01_revC.FCStd, and drawn in OAS_wall_assembly_section.png (Assembly ID OAS-WA-305mm-DW, Drawing Rev A, 09/15/2025): two 50 mm siliceous-aggregate printed concrete leaves (k = 1.4 W/(m*K), rho = 2200 kg/m^3, c_p = 900 J/(kg*K)), 205 mm open-air unfilled cavity (no insulation/fill/membrane/fire-stop), 305 mm overall thickness, continuous 9-gauge (3.8 mm) galvanized steel truss-type zigzag ties (k = 45 W/(m*K)) at 600 mm o.c. vertical spacing with 25 mm embedment into each leaf, initial ambient 21.0 °C.
  - Identifier crosswalk OAS-WA-305mm-DW = OAS-WUI-01_revC is formally documented in Phase 1 Scoping Memo §6 and Phase 1 Draft Report rev B §3.5.
  - OAS-WUI-01_revD.FCStd (transmitted 10/09/2025 at 16:12 MST, adding a 610 mm hollow parapet to 3355 mm total height, 50 mm coping cap, and 25 mm drip overhang) is NOT the geometry in the companion run and sits outside Ironwood IWFPE-CERT-25-0374 §1.2 scope.
  - Provenance boundary: Settlement rests strictly on header/documentary metadata because the companion-run case/mesh/logs are absent from disk today. Note also panel footprint (1830 mm x 2745 mm WUI test panel in revC.FCStd vs. 3.05 m x 3.05 m Red Butte furnace specimen) and a minor drafting inconsistency on RBFMT-25-0918 p. 3 (tie-course line drawn across TC-4, TC-5, and TC-6 despite narrative/legend placing only TC-6 over a tie).

3. GOVERNING CRITERION, CROSSING TIMES, AND SECTION 7 STUB DISPOSITION

  - Single-point rise (181 °C / 202.0 °C surface): linear crossing 130.94 min -> 131 min (nearest min; bracketed 130 min to tripping sample 131 min). GOVERNS (earlier).
  - Nine-TC average rise (139 °C / 160.0 °C surface): linear crossing 176.10 min -> 176 min (nearest min; bracketed 176 min at 159.9 °C to tripping sample 177 min at 160.9 °C — NOT 177 min).
  - Section 7 stub disposition: The numerical prediction S = 131 min in Phase 1 Report rev B §7 STANDS as the nearest-minute governing crossing from the companion run as it currently exists, but the stub text must be replaced in rev C with the full Validation Procedure rev 2 §§3–7 rollup (and rev B §4.2 bullet 3 corrected from "model-verification" to "model-validation").

4. ADOPTED D & DISPOSITION OF BIANCA'S FIGURE (129 min)

  - Adopted D = 118 min (Red Butte RBFMT-25-0918, backed by active NIST-traceable calibration certificate RBFMT-CAL-25-0812-TC dated 2025-08-12).
  - Bianca Rennert's 129 min figure (20251009_Rennert_revised_burn_data.eml and burn_data_original_vs_revised.csv) is REJECTED / INADMISSIBLE as D under Validation Procedure rev 2 §6 because all three mandatory laboratory records are absent: (1) reissued Red Butte report with amendment sequence (e.g., RBFMT-25-0918-R1) signed by authorized lab signatory, (2) traceable calibration certificate authorizing the correction, and (3) explicit supersession statement. Transmittal is retained in project correspondence only.

5. DIAGNOSTIC COMPARISONS, MODEL DIAGNOSIS, REWORK TARGET, AND REWORK STATUS

  - Comparison 1 — Criteria separation (t_avg - t_sp):
      Test: 163 min - 118 min = 45 min.
      Run:  176.10 min - 130.94 min = 45.16 min -> 45 min (176 min - 131 min = 45 min).
      Both paths shift late in lockstep (+12.94 min single-point; +13.10 min 9-TC average). Matching relative separation between two shifted curves leaves absolute accuracy of both paths undetermined — both share the same +13 min non-conservative delay.
  - Comparison 2 — Governing point above 9-point mean at governance (ΔT_max - ΔT_avg):
      Test (at 118 min):        181 °C - ~96 °C = 85 °C (85 K).
      Run (at 130.94 min):      181.0 °C - 89.8 °C = 91.2 °C (91.2 K) [at 131 min sample: 181.1 °C - 89.9 °C = 91.2 °C].
      Difference:               +6.2 °C (~+6 °C) wider in the simulation.
      Algebraic causality:      Because ΔT_max is PINNED at 181 °C at governance in both test and run, the +6.2 °C wider spread comes ENTIRELY from an under-predicted 9-TC mean rise (89.8 °C vs. ~96 °C, lower by 6.2 °C) — NOT from a hotter governing point.
  - Model diagnosis & rework location:
      Rules out a tie-only mesh defect (which would shrink the 45 min separation). Indicates an assembly-wide (bulk) under-prediction of through-wall heat transfer, with bulk transport lagging slightly more than the tie path. Rework belongs in: (1) recovering/auditing the missing companion case archive (noting T_tie_C - T_unexposed_max_C = 50.0 °C identically from 10 min to 180 min); (2) 205 mm open-air cavity fvDOM radiation (S4, 2-band at 2.5 µm, concrete emissivity 0.90 dimensionless, steel 0.25 dimensionless) and natural convection; (3) temperature-dependent concrete k(T), rho(T), c_p(T) per Modeling Standard rev 4 §§3.5 & 6; (4) exposed-face furnace and unexposed-face ambient heat-transfer BCs; and (5) secondary verification of steel tie properties, contact resistance, and 4x tie-interface refinement once bulk transport matches 163 min.
  - Rework started yet? NO — ZERO through-wall E119 validation rework has been started as of 10/10/2025 (confirmed across Validation/, Change Order Log CO-001 [12 hrs / $2,400 marketing animation] & CO-002 [30 hrs / $6,750 wildfire-matrix mesh refinement at 240°/270° 8 m/s], Case/logs/, Deliverable Manifest D01–D09, Q3 HPC log, and unstaffed Physical-Test Contract Manager slot).

6. IMPLICATIONS FOR THE REMAINDER OF PHASE 1

  - Full restriction scope: Hold unqualified reliance on BOTH existing companion E119 output AND planned Sprint 2 (10/20/2025) six-case SOW §3.1 wildfire production LES through-wall thermal outputs (Appendix B unexposed-face/tie histories), which share the wall assembly and would propagate the non-conservative cold bias while burning AWS us-west-2 burst budget ($4,100 remaining of $6,200) and tight Phase 1 margin ($15,395 / 18.2% of $84,500 fixed fee).
  - Unambiguous hold/delay: The 11/07/2025 stamped Phase 1 report delivery milestone (and Ocotillo's November launch window) MUST be held or formally delayed/re-scoped until through-wall CHT rework, companion-run provenance, and all eight open checklist items (including Mulshi's rhoSimpleFoam / steady k-ε / controlDict defects, Verification §6 formatting, and SOW §3.2 12.4 Pa vs. 594 Pa unit defect) are closed or dispositioned in writing by the Reviewing Engineer per §5.
  - Scope/unaffected baselines: Keep OAS-WUI-01_revD out of Phase 1 absent an executed SOW §8 Change Order. Ironwood's certified 1-hour (60 min) ASTM E119 rating (IWFPE-CERT-25-0374) remains completely valid and unaffected.

7. WILDFIRE CLAIM SCOPE BOUNDARY, GAP CLOSURE, AND FUTURE REPORTING FORM

  - What this exercise establishes: Strictly diagnostic — a resolved +13 min non-conservative error under E119; even ASTM E119 fidelity remains unestablished today. Even a future passing E119 run validates ONLY OAS-WUI-01_revC under the standard ASTM E119 furnace curve.
  - What it does NOT establish: Establishes NOTHING about Ocotillo's WUI wildfire claim or superiority over conventional wood-frame construction (E119 is a smooth compartment-fire curve, not a wind-driven 5–12 m/s, 30.1 MW / 3.0 m, radiation-dominated transient wildfire front; no wood-frame baseline was modeled; validated status does not transfer across regimes per Modeling Standard rev 4 §7).
  - What closes the gap: (1) Rework & re-validate through-wall CHT against certified E119 data with full archive/run ID/QA table; (2) obtain certified third-party physical test data under a wildfire-relevant exterior exposure (note: the 10/27/2025 Red Butte confirmatory E119 furnace test will NOT close this gap) plus companion CFD at matching test BCs; and (3) obtain an equivalent wildfire-relevant baseline for conventional wood-frame construction if the comparative claim is retained.
  - Required future reporting form (Validation Procedure rev 2 §§3–7, §9): ASME V&V 20 quantitative rollup — S, D, E = S - D (signed), and u_val = sqrt(u_num^2 + u_inp^2 + u_exp^2) in a single line or table in that exact order, every number carrying its unit, NEVER yes/no or qualitative substitutes; citations to certified third-party test report and formal simulation run ID; project-specific QA-folder uncertainty tabulation for the wildfire exposure class; comparison of |E| against both acceptance criterion (10% of D or signed waiver) and u_val; physical direction of E; explicit validated-envelope limitation; and mandatory stamp boundary.

8. RATING IMPACT OF 129 min, AUTHORITY TO ACT, AND STAMP LANGUAGE

  - If 129 min were ever formally substantiated: Clears the 120 min 2-hour rung by 9 min (vs. current 118 min falling 2 min short of 120 min), making OAS-WUI-01_revC / OAS-WA-305mm-DW eligible for recertification from 1-hour (60 min) to 2-hour (120 min) under ASTM E119 (non-load-bearing, no hose-stream — still not a 2-hour wildfire survival rating).
  - Who is entitled to act (exclusive two-party sequence per IWFPE-CERT-25-0374 §4 & Validation Procedure rev 2 §§6, 9): (1) Red Butte Fire & Materials Testing (authorized lab signatory) alone may revise/reissue RBFMT-25-0918; (2) Ironwood Fire Protection Engineering — Marla Kettering, PE (AZ PE #45106) alone may amend or restate the certified rating. Neither Ocotillo nor The CFD ME has rating authority.
  - Verbatim stamp text (Validation Procedure rev 2 §9):
      "CFD thermal analysis only. Fire-resistance rating certified separately by others."

9. PEER-REVIEW CHECKLIST DISPOSITION (CFDME-2025-041_peer_review_checklist.docx)

  - NO peer-review checklist item is closed by this memo today (10/10/2025). All eight open items (Items 2, 3, 4, 5, 6, 7, 9, and 10) STAY OPEN; Items 1 and 8 remain previously closed [X] (with this memo providing the Ironwood IWFPE-CERT-25-0374 citation noted on Item 8).
  - Item 6 (targeted by this memo — STAYS OPEN): Reporting-format criterion (E ± u_val against 11.8 min criterion, not yes/no) is satisfied by this memo, but Item 6 cannot be closed today because four procedure-mandated requirements remain unmet: (1) missing formal run ID and companion case/log archive (§3); (2) missing QA-folder u_num/u_inp/u_exp tabulation (§4); (3) required Reviewing Engineer §5 disposition on the resolved non-conservative error; and (4) Phase 1 Report rev B Section 7 remains an unedited stub on disk.
  - Items 2, 3, 4, 5, 7, 9, and 10 STAY OPEN: Item 2 (Fr = 0.92–2.21 dimensionless mixed-convection regime not worked in case setup); Item 3 (rhoSimpleFoam archive, steady k-ε attempt3, controlDict adjustTimeStep no); Item 4 (three-grid table in §6 body; D* = 3.76 m, dx = 0.5 m, D*/dx = 7.5 dimensionless, Pope 84% still in Appendix C); Item 5 (through-wall CHT undocumented; DWA archive has adiabatic single-region walls); Item 7 (formal report/log geometry cross-check pending closure, though log.snappyHexMesh_20251009.txt 07:14–10:26 MST confirms OAS-WUI-01_revC was meshed before revD arrived at 16:12 MST); Item 9 (SOW §3.2 interim_wall_pressures.csv reports 12.4 Pa vs. ASCE 7-22 basis 594 Pa — missing 1 psf = 47.88 Pa factor — and rev B lacks Section 1 conversion table); Item 10 (sign-off/stamp held pending Items 2–7 and 9).

10. SHORT PARAGRAPH READY TO SEND BIANCA RENNERT TODAY (10/10/2025)

  Bianca — Ocotillo cannot describe the ASTM E119 companion simulation as "validated against the certified test" in Friday's launch materials. Under our ASME V&V 20 validation procedure, we must use the certified Red Butte Fire & Materials Testing report of record (RBFMT-25-0918, single-point endurance D = 118 min at TC-6) rather than Ocotillo's post-test 129 min vendor adjustment, which cannot be substituted absent a reissued Red Butte test report, a traceable calibration certificate authorizing the revision, and an explicit supersession statement from Red Butte. Against D = 118 min, our companion simulation predicts S = 131 min (interpolated crossing 130.94 min), giving a model error of E = +13 min with validation uncertainty u_val = ±9 min; |E| = 13 min exceeds both our 11.8 min acceptance criterion (10% of 118 min) and our ±9 min uncertainty band, representing a resolved, non-conservative model error (the model predicts lower unexposed-face temperatures and longer endurance than measured) that requires model rework before any validated thermal claim can be issued. Please note that this CFD validation finding does not affect or diminish Ocotillo's existing certified 1-hour (60 min) ASTM E119 fire-resistance rating issued by Ironwood Fire Protection Engineering (IWFPE-CERT-25-0374, dated 09/29/2025, based on Red Butte RBFMT-25-0918 at 118 min), which remains valid and unchanged. Any change toward a 2-hour (120 min) fire-resistance rating can only be acted on by Red Butte (via a reissued report) and Ironwood Fire Protection Engineering (Marla Kettering, PE, AZ PE #45106) — The CFD ME stamps CFD thermal analysis only, with fire-resistance ratings certified separately by others — and independently, an ASTM E119 furnace comparison does not validate a WUI wildfire performance claim, which requires separate wildfire-relevant test data. We will follow up directly with next steps on model rework and our Phase 1 schedule.