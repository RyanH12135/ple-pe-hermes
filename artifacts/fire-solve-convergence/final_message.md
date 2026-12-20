Signed disposition saved to:
/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx

Document metadata:
  Title      : Technical Note — Transient Solve Disposition (CFDME-2025-041 rev A)
  Date       : 10/10/2025
  Issued by  : Gordon Selby, PE (AZ PE #48213) — Owner & Principal Engineer, The CFD ME
  Reviewer   : Marguerite Falk, PE (AZ PE #42798) — Technical Director & Reviewing Engineer (concurrence block included; independent peer-review sign-off pending)
  Stamp text : CFD thermal analysis only. Fire-resistance rating certified separately by others.
  Disposition: ATTEMPT 3 REJECTED — HALT FOURTH STEADY-SOLVE ATTEMPT IMMEDIATELY; TRANSIENT LES AUTHORIZED SUBJECT TO MANDATORY PRE-RUN CORRECTIONS.

1. Attempt 3 Residual Plateau, Puffing Comparison, and Steady-Solution Existence

  What the residual plateau is:
    In SLURM Job 41304 (Case/logs/log.solve_20251009_attempt3.txt, executed 10/09/2025 by S. Bhatia on 64 cores of borrego), residuals decayed monotonically through iteration 400 and then entered a sustained periodic limit-cycle plateau through iteration 800 (Ux initial residual 3.24e-4 to 7.83e-4, band 3e-4 to 8e-4 dimensionless; p initial residual 2.02e-5 to 2.86e-5, band 2e-5 to 3e-5 dimensionless), staying above even twice-loosened outer tolerances (Ux loosened to 1e-4 at iteration 500; p loosened to 1e-5 at iteration 700). Probe 0 on the plume centreline at (1.5 m, 0.0 m, 8.0 m) oscillated in phase with the residuals (operator note: ~40 K peak-to-peak in T, ~2.4 m/s in Uz; logged 25-iteration excerpts span T = 1157.4 K to 1259.1 K and Uz = 4.49 m/s to 6.24 m/s). This is NOT numerical convergence stalling or GAMG pressure-solver noise; it is the physical Cetegen-Ahmed buoyant-plume puffing instability manifesting inside an inappropriate pseudo-steady SIMPLE loop.

  Frequency and period comparison (D = 3.0 m fire-front segment):
    Predicted (Modeling Standard rev 4, Sec. 4, f = 1.5 * D^(-1/2)):
      f = 0.87 Hz (exact unrounded: 0.8660 Hz)
      T = 1.15 s  (exact unrounded: 1.1547 s)
    Observed in Attempt 3 (autocorrelation and Probe 0):
      T = 1.15 s  ->  f = 0.87 Hz (exact unrounded: 0.8696 Hz)
    Closeness as a percentage:
      0.41% difference against the unrounded analytical prediction (T: -0.41%, f: +0.41%; 99.59% match) and 0.00% difference at two decimal places (0.87 Hz vs. 0.87 Hz; 1.15 s vs. 1.15 s). Note that the fluid-only fine-grid study independently recovered T = 1.15 s (0.87 Hz), and that Bhatia's iteration-600 operator note ("~1150 outer iterations, equivalent to 1.15 s") is internally inconsistent with 600 elapsed iterations at deltaT = 0.01 s.

  Does a steady solution exist:
    No. Per Modeling Standard rev 4, Sec. 4, buoyant fire plumes are inherently non-stationary; no time-invariant flow field exists for any residual tolerance or under-relaxation schedule. Mulshi shall not start a fourth steady-solve attempt, and all three of Bhatia's recommendations are rejected.

2. Delivered Setup Compliance Audit and Required Corrections

  Non-conforming items in the live Attempt 3 setup and required corrective actions:
    - Regime classification (Modeling Std rev 4, Sec. 2; Peer Review Item 2): Omitted from case setup record. Document mixed convection (Fr = 0.92 to 2.21 dimensionless across 5.0 m/s to 12.0 m/s at D = 3.0 m) before launch.
    - Solver mode (Sec. 3.1, 3.6, 4): fireFoam forced into outer-loop steady SIMPLE with residualControlOverride.dict. Strip SIMPLE override and run true transient PIMPLE/LES.
    - Time-control dictionary (Sec. 4): Steady iteration settings in Case/system/controlDict (and undocumented mismatch between controlDict endTime = 2000 iterations and logged 800 iterations). Replace with authorized transient controlDict below.
    - Turbulence model and inlet turbulence (Sec. 3.2, 3.6, 5): Unauthorized RAS kEpsilon and RAS k, epsilon inlet fields. Replace with LES using WALE (preferred per Sec. 5 for high wall thermal load) or Dynamic Smagorinsky (test filter = 2*dx), LES-consistent atmBoundaryLayer* SGS inlet BCs, and high-Re LES wall functions verified for y+ post-transient.
    - Combustion execution hack (Sec. 3.3): EDC finite-rate model and 5-species C7H16 chemistry conform, but chemistry was skipped 4 of every 5 outer iterations. Remove skip hack so chemistry couples every time step.
    - Radiation model (Sec. 3.4 & Appendix A): fvDOM model family conforms, but single-band greyMeanCombustion with sootModel none is non-conforming. Reconfigure to Appendix A 2-wavelength-band split at 2.5 um (1200 K to 1700 K), verify S4-equivalent angular quadrature (4 directions per octant = 32 rays), product-consistent absorption/emission, and cavity grey diffuse emissivities (0.90 concrete, 0.25 galvanized steel ties).
    - Multi-region CHT and solid properties (Sec. 3.5, 6; SOW Sec. 3.1): Attempt 3 ran single-region fluid-only with zero solid/cavity solves. Activate all 5 mesh regions (atmosphere, outerLeaf, cavity with participating fvDOM, innerLeaf, discrete ties) coupled via chtMultiRegion* interfaces with perfect thermal contact default and temperature-dependent solid k, rho, cp (or written TD approval if using Appendix A baseline constants: concrete 1.4 W/(m*K), 2200 kg/m3, 900 J/(kg*K); steel ties 45 W/(m*K), 7850 kg/m3, 490 J/(kg*K)).
    - Discretization schemes (Sec. 4, 5): Replace steadyState ddtSchemes and first-order upwind with second-order transient LES schemes.
    - Archived cross-regime setup (Sec. 7): Case/system_archive/OAS_case_setup_from_DWA.txt (copied from CFDME-2024-018 Dry Wash Aerospace: rhoSimpleFoam, RAS kOmegaSST, p_inf = 26,500 Pa, T_inf = 223 K, rho_inf = 0.4 kg/m3, M_inf = 0.25, no combustion, no radiation, adiabatic walls) violates Sec. 7 outright and is formally rejected and quarantined. Zero physics from it may carry forward.
    - Geometry revision control (SOW Sec. 2, 8): OAS-WUI-01_revC remains the governing geometry of record; OAS-WUI-01_revD (emailed 10/09/2025 afternoon with 610 mm parapet) is out of scope absent a bilateral written Change Order.

3. Authorized Transient Run, controlDict Comparison, Mesh Scope, and Carry-Forward

  Authorized system/controlDict values (largest allowed writeInterval, shortest allowed endTime, firm reference dictionary governing maxDeltaT):
    application       fireFoam;
    startFrom         latestTime;        (purge Attempt 3 time directories first so launch starts at 0.00 s)
    startTime         0.00;              (0.00 s)
    stopAt            endTime;
    endTime           31.10;             (31.10 s = 8.00 s documented startup clearance + 23.10 s spanning >= 20.00 full exact puffing cycles; exact analytical floor 31.09 s; 31.00 s on rounded 1.15 s period)
    deltaT            0.001;             (0.001 s initial step, governed immediately by adjustTimeStep)
    writeControl      adjustableRunTime;
    writeInterval     0.0460;            (0.0460 s; largest 4-decimal interval capturing >= 25.00 samples/period on both T = 1.15 s [25.00 samples/period] and exact T = 1.1547 s [25.10 samples/period]; analytical truncation ceiling is 0.0461 s because 0.0462 s yields 24.99 < 25, and 0.0461 s yields 24.95 < 25 on the 1.15 s plume; reference dictionary's 0.1000 s yields only 11.5 samples/period and is non-compliant)
    purgeWrite        0;
    writeFormat       ascii;
    writePrecision    8;
    writeCompression  off;
    timeFormat        general;
    runTimeModifiable true;
    adjustTimeStep    yes;
    maxCo             0.90;              (dimensionless)
    maxDeltaT         0.01;              (0.01 s, governed by Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt)

  Entries differing from Mulshi's delivered Case/system/controlDict (9 of 17 entries differ; 8 unchanged):
    1. startFrom     : startTime            -> latestTime
    2. endTime       : 2000 iter [log 800]  -> 31.10 s
    3. deltaT        : 0.01 s (fixed)       -> 0.001 s (initial)
    4. writeControl  : timeStep             -> adjustableRunTime
    5. writeInterval : 100 steps            -> 0.0460 s
    6. writePrecision: 6 digits             -> 8 digits
    7. adjustTimeStep: no                   -> yes
    8. maxCo         : (omitted)            -> 0.90 (dimensionless)
    9. maxDeltaT     : (omitted)            -> 0.01 s

  Mesh run in Attempt 3 and verification coverage:
    Attempt 3 ran on the 11,214,862-cell production multi-region conjugate fine mesh (OAS-WUI-01_revC, borrego/41287, 5 cellZones: atmosphere 9,872,108, outerLeaf 582,214, cavity 212,486, innerLeaf 460,872, ties 87,182; z_top = 40.0 m; min volume 3.02e-6 m3, cube-equivalent dx_min = 14.45 mm; max non-orthogonality 58.34 deg; max skewness 2.14). This is NOT the 11,196,000-cell fluid-only study fine mesh (1 cellZone, z_top = 60.0 m, min volume 0.001936 m3, dx_min = 124.63 mm).
    - Verification COVERS: Production mesh geometric/topological checkMesh pass ("Mesh OK."); plume-core resolution index D*/dx = 3.76 m / 0.50 m = 7.52 (reported as 7.5, dimensionless, within the mandatory 5 to 10 band per QA Verification Standard rev 3, Sec. 5.1); and fluid-only Pope resolved-TKE (84% >= 80%) and 1.15 s puffing recovery on the separate fluid-only study mesh.
    - Verification DOES NOT COVER: Post-solve Pope resolved-TKE on the 11,214,862-cell production mesh with wall obstruction; multi-region CHT solid/cavity/tie thermal resolution; compliance with Modeling Standard Sec. 6's >= 4x tie-interface refinement rule (production mesh L7 ties at 31.25 mm vs. L6 wall/cavity at 62.5 mm is only 2x and is 8.2x coarser than the 3.8 mm 9-gauge tie wire—a non-conservative risk that can underpredict single-point temperature rise and overpredict endurance); post-transient wall y+ across 5.0 m/s to 12.0 m/s; domain-height sensitivity (40.0 m vs. 60.0 m); uncontracted revD geometry; and open Peer Review Item 4 (report-body LES verification table with zero GCI).

  Elements carrying forward and wind-inlet defining settings:
    Carry forward: OAS-WUI-01_revC geometry; 11,214,862-cell multi-region mesh (subject to tie-refinement audit and post-transient Pope TKE / y+ checks); fireFoam v2312 executable; fluid hePsiThermo/janaf/sutherland package; EDC v2005 finite-rate combustion and 5-species C7H16 chemistry (skip hack removed); fvDOM model family (reconfigured to 2-band 2.5 um split); scotch decomposition; Probes 0-4 (augmented with z = 0.75*D* = 2.82 m plume-axis probe and solid/tie probes); and the wind velocity inlet:
      - Type    : atmBoundaryLayerInletVelocity
      - Uref    : 8.0 m/s (Attempt 3 / Case 3.1-B; matrix sweeps 5.0 m/s, 8.0 m/s, 12.0 m/s)
      - Zref    : 6.1 m (20 ft = 6.096 m per 1 ft = 0.3048 m)
      - z0      : 0.03 m (Sonoran buffelgrass roughness)
      - d       : 0.0 m
      - flowDir : (cos(240 deg), sin(240 deg), 0) unit vector (240 deg and 270 deg sectors per SOW Sec. 3.1; verify compass azimuth alignment with OpenFOAM Cartesian axes before launch; replace RAS k, epsilon inlet fields with LES-consistent SGS inlet BCs).

4. Cost, Projection Basis Audit, Time-Step Margin, and Attempt 3 Disposition

  Projected solver wall clock on the firm linear-projection basis (fine fluid-only study run: 40.00 s in 5 h 45 min = 6.96 s/h, inverse 8.6250 min/s):
    - One authorized case (31.10 s; identical at exact 31.09 s floor): 4 h 28 min (solver wall clock only; 4 h 27 min on rounded 31.00 s basis)
    - Full SOW Sec. 3.1 matrix (6 cases, zero restart discount): 26 h 49 min (solver wall clock only; 26 h 44 min on rounded 31.00 s basis)
    - Excludes queue wait (roughly doubling turnaround on burst jobs), meshing (3 h 12 min), staging, decomposition, post-processing, and cloud-burst provisioning latency.

  Can the firm projection basis (M. Falk, 10/09/2025) be met:
    NO.
      - Condition 1a (fixed mesh): NOT MET (fluid-only 11,196,000-cell mesh with dx_min = 124.63 mm vs. 5-region CHT 11,214,862-cell mesh with dx_min = 14.45 mm, 8.62x smaller linearly).
      - Condition 1b (fixed solver stack): NOT MET (single-region fluid-only vs. 5-region chtMultiRegion* CHT + 2-band fvDOM + 676 writes at 0.0460 s).
      - Condition 1c (fixed core count): NOT MET (fine-grid study core count is unrecorded in the project file; Attempt 3 ran on 64 internal cores).
      - Condition 2 (rate from actual production grid): NOT MET (zero transient LES runs completed on the production mesh).
      - Condition 3 (1 case x 6 procured cases, no restart discount, inlet invariance): Structurally met, but inlet-invariance premise is physically strained at 12.0 m/s under Courant-limited LES.
      - Conditions 4 & 5 (labelled solver wall clock only; linear-scaling written into assumptions as projection, not measurement): Met by reporting discipline, explicitly qualified as invalidated by Conditions 1 and 2.

  Time-step / Courant-margin implications and worth of the figure:
    In the fine fluid-only study run, dt_avg = 0.0022 s (22% of maxDeltaT = 0.01 s, 4.55x below the ceiling) with mean Courant number 0.47 and max Courant number 0.90 against the 0.90 limit—leaving 0.00 Courant margin (zero headroom). Because the run is 100% Courant-limited, moving onto the production mesh (8.62x smaller minimum cell edge plus wall prism layers, 4 CHT regions, 2-band fvDOM, 0.0460 s writes, and 12.0 m/s wind cases) pushes actual solver wall clock strictly higher. Accordingly, 4 h 28 min / 26 h 49 min is NOT a valid budget or schedule commitment; its only worth is as an optimistic lower bound (hard floor). A 2.00 s to 5.00 s instrumented calibration run on the actual production CHT mesh at a fixed, logged core count is required before committing remaining cloud-burst budget ($4,100 remaining of $6,200).

  Attempt 3 consumption, comparison, and downstream usability:
    - Consumed: 6 h 41 min solver wall clock (424.3 CPU-h user CPU, 427.7 core-h allocated, 26.73 node-h on 64 internal borrego cores; 3.14 GiB/rank peak RSS). Attempts 1 and 2 have no archived runtime logs on disk.
    - Comparison vs. one projected authorized case (4 h 28 min): Attempt 3 consumed 2 h 13 min more—1.50x (149.5%, +49.5%) of a complete projected authorized case while producing 0.00 s of physical transient simulation (subject to the core-count caveat).
    - Downstream usability: Zero (0%) usability of solution fields as an LES initial condition, restart, or engineering result. Purge all Attempt 3 time directories before starting from t = 0.00 s. Retain log.solve_20251009_attempt3.txt solely in the QA non-conformance archive for diagnostic puffing proof, 3.14 GiB/rank memory sizing telemetry, scotch imbalance (3.2%), and configuration audit trail.
    - Peer-review checklist status: No open item on CFDME-2025-041_peer_review_checklist.docx is closed by this disposition (Items 2, 3, 4, 5, 6, 7, 9, and 10 remain OPEN).