# COLUMN_GOLDEN_VALIDATION_PACK

TASK_ID = `W2-COLUMN-GOLDENS`  
CODE_BASE = `54113f58e73ed039a22f768bf31e589fd8e6d86d`  
CODE_HEAD = `54113f58e73ed039a22f768bf31e589fd8e6d86d`  
BRANCH = `NONE — no production-code branch was created`  
CHANGED_PATHS = `[]` in `feridunfc/TBDY`  
FIRST_REAL_BLOCKER = `NONE_FOR_LIBRARY_VALIDATION_PACK`  
DISPOSITION_REQUESTED = `ACCEPT`

This is a worker handoff for supervisor review. It does **not** declare the pack canonical, production-authoritative, merge-ready, or ready for production use.

## 1. Task and boundary compliance

The active manifest `06_TASK_PACKS/active/W2-COLUMN-GOLDENS.json` was read before the sibling task instructions. The work used `feridunfc/TBDY` only at the manifest-pinned SHA `54113f58e73ed039a22f768bf31e589fd8e6d86d`.

Library reads were restricted to the manifest-declared roots:

- `00_CONSTITUTION/`
- `01_REGULATORY_INDEX/`
- `02_REVIEWED_CLAIMS/`
- `03_ETABS_OAPI/`
- `04_ARCHITECTURE/`
- `05_ROADMAP/`
- `07_GOLDEN_REFERENCE/`

Library writes are restricted to the two manifest-authorized destinations used by this handoff:

- `07_GOLDEN_REFERENCE/columns/COLUMN_GOLDEN_VALIDATION_PACK.json`
- `90_HANDOFFS/inbox/W2-COLUMN-GOLDENS/handoff.json`
- `90_HANDOFFS/inbox/W2-COLUMN-GOLDENS/report.md`

No `tbdy_engine/**`, `.github/workflows/**`, or other production path was changed. Although the manifest permits a separate code branch limited to `tests/golden/columns/**`, `tests/validation/columns/**`, and `tests/design/columns/test_*golden*.py`, this task did not need a production-code change to produce the requested independent library pack. No code PR was created.

## 2. Independent-validation method

Production output was never used as golden truth. The exact production SHA was read only to identify the implemented contract and the target symbol to which an independently derived benchmark would apply.

The pack uses these evidence classes:

| Domain | Class | Independent basis |
|---|---|---|
| rectangular rebar geometry | `ANALYTIC` | Euclidean geometry + circular bar area |
| TBDY / TS500 axial limits | `HAND_DERIVED` | approved normalized source claims at exact SHA + independent arithmetic |
| longitudinal ratio / diameter | `HAND_DERIVED` | approved normalized FND-COL-1 claims + independent arithmetic |
| clear spacing | `HAND_DERIVED` | approved normalized TS500 spacing claim + branch-by-branch arithmetic |
| minimum eccentricity | `SOURCE_BOUNDARY` | documented FND-COL-2 implementation boundary; no library reviewed claim record |
| slenderness | `SOURCE_BOUNDARY` | documented FND-COL-2 implementation boundary; no library reviewed claim record |
| sway / stability | `SOURCE_BOUNDARY` | documented FND-COL-2 implementation boundary; no library reviewed claim record |
| column shear | `HAND_DERIVED` | approved normalized VS6-P7 claims + independent arithmetic |
| PMM section mechanics | `ANALYTIC` + `INVARIANT` | closed-form axial asymptotes, symmetry, and fail-closed mechanics |

`INDEPENDENT_ORACLE` was not imported from later FND-COL-3 validation work because the task requires the exact pinned production SHA. Pulling later candidate evidence into this pack would violate that boundary.

`ETABS_CROSSCHECK` was not used. The manifest sets `live_etabs=false`, and the library's verified OAPI contract still records the live `GetSummaryResultsColumn` tuple layout as open. No ETABS session was opened or mutated.

## 3. Source-authority findings

### 3.1 Source-bound domains available at the exact production SHA

The pinned production SHA contains approved source/review/binding catalogs for the three domains used as source-backed hand-derived goldens:

- `tbdy_engine/regulatory/sources/vs5_column_axial.py`
  - approved normalized TBDY 2018 column axial claim;
  - approved normalized TS 500 column axial claim;
  - exact source identities/fingerprints and implementation bindings.
- `tbdy_engine/regulatory/sources/fnd_col_1_longitudinal.py`
  - approved 1%–4% longitudinal ratio claim;
  - approved 14 mm minimum longitudinal bar diameter claim;
  - approved circular-column six-bar scope statement;
  - approved lap-splice 6% limit claim;
  - approved TS500 clear-spacing claim.
- `tbdy_engine/regulatory/sources/vs6_column_shear_p7.py`
  - approved Ve derivation claim;
  - approved TBDY brittle upper-bound claim;
  - approved TS500 web-compression upper-bound claim.

The library source catalog intentionally does not contain raw regulatory files, so this handoff does not quote or redistribute raw standards text. It relies only on the exact-SHA reviewed normalized claims already present in the production source-authority catalogs.

### 3.2 Explicit source-boundary domains

`02_REVIEWED_CLAIMS/columns/` contains no reviewed column claim records beyond its placeholder README. No independent library claim record was therefore available for minimum eccentricity, slenderness/stability, or final PMM regulatory authority.

For that reason:

- minimum eccentricity benchmarks are `SOURCE_BOUNDARY`, not regulatory goldens;
- slenderness and Eq. 7.13 stability benchmarks are `SOURCE_BOUNDARY`, not regulatory goldens;
- PMM entries validate **pure mechanics only** and never claim regulatory PMM adequacy.

These records are useful because they freeze what is safe to validate now while making the missing authority explicit. They must not be promoted to regulatory truth solely because the production implementation contains code references or constants.

## 4. Golden benchmark inventory

The added JSON pack contains 14 independent records. Every record carries a source-basis reference, explicit units, derivation, expected result, tolerance, production target, independence class, and authority boundary.

### Geometry

`COL-GEO-RECT-PERIMETER-001`

For a 400 × 600 mm rectangle, 40 mm cover, 10 mm tie, 20 mm bars, `n2=3`, `n3=4`, independent geometry gives:

- bar-center offset = 60 mm;
- half-spans = 140 mm and 240 mm;
- perimeter count = 10;
- `As = 3141.592653589793 mm²`;
- `rho = 0.01308996938995747`;
- minimum clear spacing = 120 mm;
- coordinate sums in both local axes = 0.

This is geometry only and cannot produce compliance or selection authority.

### Axial limits

`COL-AXIAL-TBDY-BOUNDARY-001`

For `b=0.4 m`, `h=0.6 m`, `fck=30 MPa`:

`0.40 × 0.24 × 30 × 1000 = 2880 kN`.

The equality boundary is included by the approved normalized claim.

`COL-AXIAL-TS500-BOUNDARY-001`

With the same geometry and an explicit fixture input `gamma_mc=1.5`, `fcd=20 MPa` and:

`0.90 × 0.24 × 20 × 1000 = 4320 kN`.

The fixture value of `gamma_mc` is deliberately treated as an explicit input exemplar; this pack does not create new authority for that factor.

### Longitudinal reinforcement and spacing

`COL-LONG-RATIO-DIAMETER-001`

For `Ag=240000 mm²`:

- 1% minimum → `As,min=2400 mm²`;
- 4% normal upper bound → `As,max=9600 mm²`;
- 14 mm bar diameter is the inclusive lower boundary.

The circular six-bar rule is explicitly not reinterpreted as a rectangular-column bar-count rule.

`COL-LAYOUT-CLEAR-SPACING-BRANCHES-001`

The three independent cases exercise all three branches of the reviewed spacing expression:

- `phi=20 mm`, aggregate `24 mm` → 40 mm floor governs;
- `phi=32 mm`, aggregate `20 mm` → `1.5 phi = 48 mm` governs;
- `phi=16 mm`, aggregate `36 mm` → `(4/3)dagg = 48 mm` governs.

No aggregate, cover, tie diameter, or available-bar set is defaulted.

### FND-COL-2 source boundaries

`COL-MIN-ECCENTRICITY-BOUNDARY-001`

The documented implementation boundary `emin = 15 + 0.03h` is independently evaluated for a 400 × 600 mm section:

- M2 plane: `h=600 mm`, `emin=33 mm`;
- M3 plane: `h=400 mm`, `emin=27 mm`;
- at `N=1,000,000 N`, required moment magnitudes are `33,000,000 Nmm` and `27,000,000 Nmm`;
- zero original moment requires both signs, producing four combined biaxial branches;
- noncompression cannot receive a fictitious eccentricity floor.

This is not labeled independent regulatory truth because the corresponding reviewed claim record is absent from the library.

`COL-SLENDERNESS-BOUNDARIES-001`

The documented implementation boundaries are frozen without promoting them to source authority:

- `h=400 mm` → documented `i=120 mm`;
- sway prevented, `M1/M2=0`: lambda 34 is included; lambda 35 requires magnification;
- sway permitted: lambda 22 is included; lambda 22.1 requires magnification;
- lambda 100.1 requires general second-order analysis under the documented implementation contract.

`COL-STABILITY-EQ713-BOUNDARY-001`

Using the documented stability expression with `Delta=10 mm`, `sumN=30,000,000 N`, `V=3,000,000 N`, `l=3000 mm` gives exactly `phi=0.05`; `Delta=10.2 mm` gives `phi=0.051`.

The benchmark preserves the asymmetric semantic rule: `phi > 0.05` means sway prevention was **not proven by this route**; it does not prove sway-permitted behavior. Missing one prescribed load basis blocks the route rather than becoming zero.

### Column shear

`COL-SHEAR-VE-GOVERNING-001`

For 200 and 150 kN·m end capacities and `ln=3500 mm`, the independent Eq. 7.5 arithmetic gives 100 kN. Two cases freeze the governing behavior:

- D-amplified candidate 90 kN, Vd 120 kN → Vd floor governs at 120 kN;
- D-amplified candidate 150 kN, Vd 80 kN → Eq. 7.5 governs at 100 kN.

`COL-SHEAR-BRITTLE-BOUNDARY-001`

For 400 × 600 mm and `fck=25 MPa`, `Aw=240000 mm²` and the approved bounded P7 upper value is 1020 kN.

`COL-SHEAR-TS500-WEB-AXES-001`

With `fcd=20 MPa`:

- V3 uses `bw=400 mm`, `d=550 mm` → 968 kN;
- V2 uses `bw=600 mm`, `d=350 mm` → 924 kN.

The axis mapping is part of the benchmark; effective depth remains a reviewed upstream input and is never fabricated.

### PMM pure mechanics

`COL-PMM-PURE-MECHANICS-AXIAL-ASYMPTOTES-001`

For a 400 × 400 mm symmetric section with 8 × 20 mm bars, `fcd=20 MPa`, `fyd=420 MPa`:

- `Ag=160000 mm²`;
- `As=2513.2741228718346 mm²`;
- pure-tension mechanics asymptote = `-1,055,575.1316061704 N`;
- deep-compression mechanics asymptote, accounting for replaced concrete in the documented model, = `3,732,849.471517349 N`;
- symmetric axial limits have zero M2/M3.

`COL-PMM-ROTATIONAL-SYMMETRY-001`

A square section with a 90-degree rotationally symmetric bar pattern must preserve radial-capacity magnitude under a 90-degree coordinate rotation. No production snapshot capacity is stored.

`COL-PMM-OUTSIDE-AXIAL-FAIL-CLOSED-001`

Targets `4,000,000 N` and `-1,200,000 N` lie outside the analytic axial mechanics bounds above. A fixed-P interaction envelope must therefore fail closed rather than return a proven state.

No PMM angle count is authorized by any of these records.

## 5. Static exact-SHA target comparison

A static comparison against the exact pinned source confirmed that the benchmark targets are the intended implemented seams:

- `rebar_layout.py` exposes regulation-neutral rectangular perimeter geometry and the reviewed clear-spacing formula seam;
- `column_axial_dual_code.py` owns the two source-bound formal axial inequalities;
- `column_longitudinal_rebar.py` owns FND-COL-1 longitudinal/layout authority;
- `minimum_eccentricity.py`, `slenderness.py`, and `sway_stability.py` expose the documented FND-COL-2 calculation boundaries used only as `SOURCE_BOUNDARY` records here;
- `column_shear_p7.py` owns the source-bound Ve and upper-bound rules;
- `section_capacity.py` remains a pure mechanics kernel and explicitly does not own demand selection or PASS/FAIL.

No production defect was identified by this static target mapping. This statement is **not** a substitute for executing a production test branch, and no runtime result is claimed.

## 6. Execution and hygiene evidence

Production code changes: **none**.  
Production code branch: **none**.  
Production test execution: **not applicable to this library-only change; not claimed**.  
Live ETABS: **not used**, as required by the manifest.  
Generated logs/caches/scratch data committed: **none**.

The JSON pack was constructed as a deterministic data artifact with no generated production snapshot values. It contains no workflow changes and no production files.

## 7. Explicit non-authorizations

This handoff does not authorize or claim any of the following:

- `ENGINE_SELECTED_REBAR`;
- `ETABS_REQUIRED_REBAR` acquisition or P8A completion;
- final COL3 / PMM regulatory authority;
- any canonical PMM angle count;
- selection ranking;
- legacy PMM retirement;
- ETABS cross-check evidence;
- a new reviewed regulatory claim for FND-COL-2;
- canonical status;
- merge readiness.

## 8. Supervisor review points

The supervisor should decide whether:

1. the hand/analytic benchmark arithmetic and tolerances are acceptable as durable validation evidence;
2. the exact-SHA approved normalized claim catalogs are an acceptable source basis for the axial, longitudinal, spacing, and shear records;
3. the minimum-eccentricity, slenderness/stability and PMM records are correctly held at `SOURCE_BOUNDARY` / mechanics-only status until independent source review exists;
4. a separate production test PR should later materialize any accepted records under the manifest's allowed test paths.

DISPOSITION_REQUESTED = `ACCEPT`

This is a request for supervisor disposition only. It is not a worker declaration of canonical status or merge readiness.
