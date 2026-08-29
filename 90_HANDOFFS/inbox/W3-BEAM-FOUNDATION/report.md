# W3 — Beam Foundation Consolidation

## 1. Disposition and immutable audit basis

- Task: `W3-BEAM-FOUNDATION`
- Historical production repository: `feridunfc/TBDY`
- Historical production SHA: `54113f58e73ed039a22f768bf31e589fd8e6d86d`
- Historical production tree: `86311bcdf924db31aab60031621241a29aac7ffe`
- Library base: `9221c1ddbaeb6ee16314a3f596b90ea849cd55eb`
- Production writes: **NONE**
- Live ETABS executed by W3: **NO**
- Worker canonical/merge-ready declaration: **NONE**

This report is an architecture/regulatory consolidation audit. Presence of a module is not treated as proof of production consumption. Where an exact pinned-SHA caller/consumer could not be established, the item is explicitly classified `MISSING` or `UNVERIFIED` and the audit continues.

The supplied post-SHA live beam snapshot is referenced only as `SUPPLEMENTAL_CURRENT_LIVE_OBSERVATION_ONLY`. It does not alter the pinned-SHA classifications.

## 2. Pinned-SHA evidence anchors

The following exact-SHA files are material to the disposition:

- `tbdy_engine/checks/member_geometry.py` blob `35b09c129d56036f85589a299c981e0a6b34e6c2`: formal beam geometry registrations for width, 300-mm depth sub-condition, and h/bw ratio; pure evaluator.
- `tbdy_engine/checks/engine.py` blob `afea660f1e5d170e027ef8fcd54f564935dfc290`: imports member registrations, requires full coverage/resolved explicit-mm features/applicability, and constructs canonical `CheckResult`.
- `tbdy_engine/checks/geometry_vertical_slice.py` blob `c068b0a4c0d4b22de955765f6e12631de4180045`: actual fixture consumer `FeatureSnapshot -> GeometryCheckInput -> MinimalCheckEngine -> CheckResult`; explicitly excludes beam flexure, beam shear, governing-combo selection, force-envelope selection, live ETABS fetching, and legacy runtime execution.
- `tbdy_engine/regulatory/beam_min_width.py` blob `270e667f5581a296a769e2c41c937daf16af498a`: F0.2 typed beam-minimum-width declaration, applicability, dependencies, evaluator and registry; it reuses the numeric authority in `checks/member_geometry.py` and returns canonical `CheckResult`.
- `tbdy_engine/regulatory/sources/` at the pinned SHA contains generic TBDY source modules and column-specific F0.9 source-binding packages, but no dedicated beam source-binding package.
- `tbdy_engine/design/beams/context.py` blob `720f9be398888a79ebc1f8f3617df201bcf7c883`: legacy/local beam context. Missing required numeric values are converted to `0.0`, missing integers to `0`, and missing strings to `""`, while names are retained in `missing_inputs`.
- `tbdy_engine/design/beams/calculators/geometry.py` blob `b6e2db82e29b95b64b121ff7a2e0407cde30b7c8`: local `GeometryCheck`/`GeometryResult` DTOs and local OK/FAIL authority for width/depth/span-depth/depth-width.
- `tbdy_engine/design/beams/geometry_core.py` blob `8535257795687630cf1f5ab328a0d615fc0aea54`: consumes the legacy context/calculator and propagates local string status.

Library-side audit anchors:

- `02_REVIEWED_CLAIMS/beams/README.md`: placeholder; no independent reviewed beam claim package.
- `07_GOLDEN_REFERENCE/beams/README.md`: placeholder; no independent beam golden set.
- `03_ETABS_OAPI/VERIFIED_METHOD_CONTRACTS.md`: no historical verified `GetSummaryResultsBeam` tuple/field contract.
- `01_REGULATORY_INDEX/SOURCE_CATALOG.json`: TBDY 2018 and TS500 are catalogued, with partial coverage; cataloguing a source is not independent review of each beam rule.

## 3. Full 24-item beam authority / factual-provider / consumer matrix

Debt tags are additive. `UNVERIFIED` in evidence text means the exact pinned SHA does not establish the requested authority/consumption fact; it is not an external blocker.

| # | Item | Pinned-SHA owner/evidence | Actual caller / consumer established at pinned SHA | Class | Debt | Required disposition |
|---|---|---|---|---|---|---|
| 1 | TBDY/TS500 source-document identity | Library source catalog; production generic regulatory source infrastructure | F0 regulatory infrastructure can bind source records; no beam-specific Library reviewed claim consumes them | REUSE | DOCUMENTATION_STALENESS | Reuse source identities/fingerprints; do not treat catalog presence as rule review. |
| 2 | F0.9 source-authority chain | `tbdy_engine/regulatory/authority.py`, generic contracts/kernel plus `regulatory/sources/` | Proven by other source-bound domains; no beam-specific approved binding package found | REUSE | VALIDATION_DEBT | Reuse the chain unchanged for future beam claims. |
| 3 | F0.2 beam minimum-width typed rule | `tbdy_engine/regulatory/beam_min_width.py` | `F0_2_BEAM_MIN_WIDTH_REGISTRY` exposes the typed spec; evaluator consumes declared dependencies and returns `CheckResult` | CANONICAL | REPORT_BINDING_GAP | Preserve as engineering-rule migration foundation; add independent source binding and downstream closure before broader authority claim. |
| 4 | Beam width numeric registration | `checks/member_geometry.py::BEAM_MIN_WIDTH` | Consumed by both `MinimalCheckEngine` and F0.2 beam-min-width evaluator | CANONICAL | AUTHORITY_DUPLICATION | Keep numeric authority here only until source-bound migration deliberately assigns final owner; prevent legacy duplicate from governing. |
| 5 | Beam 300-mm depth sub-condition | `checks/member_geometry.py::BEAM_MIN_DEPTH_300` | Consumed by `MinimalCheckEngine`; no F0 typed source-bound beam module found for this rule | EXTEND | SOURCE_REVIEW_GAP, VALIDATION_DEBT | Migrate through reviewed source claim/binding; retain explicit note that this is not complete §7.4.1.1(b) compliance. |
| 6 | Beam h/bw upper-bound condition | `checks/member_geometry.py::BEAM_DEPTH_WIDTH_RATIO` | Consumed by `MinimalCheckEngine`; no F0 typed source-bound beam module found | EXTEND | SOURCE_REVIEW_GAP, VALIDATION_DEBT | Migrate via source-reviewed typed regulatory rule; do not use legacy local result authority. |
| 7 | Canonical geometry decision engine | `checks/engine.py::MinimalCheckEngine` | Called by `checks/geometry_vertical_slice.py`; consumes canonical `GeometryCheckInput`, `CoverageRow`, `FeatureSnapshot` | CANONICAL | — | Reuse for BEAM-SLICE-1 closure or use equivalent F0 compiler path without parallel status authority. |
| 8 | Canonical `CheckResult` | `checks/result.py`; constructed by `MinimalCheckEngine` and `regulatory/beam_min_width.py` | Geometry vertical slice serializes canonical results; downstream reporting infrastructure is designed around it | REUSE | — | Reuse as the only formal engineering result DTO. |
| 9 | Geometry `FeatureSnapshot` factual input | `features/snapshot.py` consumed by geometry input/orchestration/engine | Actual pinned consumer is geometry vertical slice; exact live ETABS beam producer-to-snapshot closure not established here | EXTEND | FACTUAL_ORPHAN, NOT_CANONICALLY_CONSUMED | Add/verify beam adapter from canonical factual provider; no hidden parsing/defaults. |
| 10 | Beam component identity/story/section | F0.2 dependencies include component scope, story, section; legacy context separately carries beam_id/story/section_name | F0.2 execution input consumes declared context; generic snapshot path also carries component identity | REUSE | EVIDENCE_GRAIN_GAP | Reuse stable component identity; add beam adapter only where ETABS object/label/story mapping requires it. |
| 11 | Beam §7.4.1.1 applicability fact | `BEAM_7411_APPLICABILITY_CONTEXT` in member geometry; typed `BeamMinWidthApplicabilityInput` in F0.2 | Required by `MinimalCheckEngine` / F0.2; no pinned canonical factual producer for the applicability boolean was established | MISSING | FACTUAL_ORPHAN, VALIDATION_DEBT | Define explicit source of applicability truth; fail closed when unresolved. |
| 12 | Beam width/depth section geometry acquisition | Canonical check dependencies require explicit mm values | Canonical consumers exist; exact pinned ETABS acquisition-to-feature producer path was not established as beam authority | EXTEND | FACTUAL_ORPHAN, EVIDENCE_GRAIN_GAP | Reuse existing frame/section providers where verified; normalize units and provenance in one beam factual adapter. |
| 13 | Beam material facts | Legacy context expects fck/fcd/fctd/fyk/fyd/fywd; canonical minimum-width rule does not need these | No canonical beam design-rule consumer established for W3 pinned scope | MISSING | FACTUAL_ORPHAN, EVIDENCE_GRAIN_GAP | BEAM-SLICE-2 must introduce only facts required by a reviewed rule, not the entire legacy context. |
| 14 | Beam force/action facts | Legacy context expects Vd/Ve/Md/axial; geometry vertical slice explicitly excludes force-envelope/governing selection | No canonical pinned beam flexure/shear consumer established | MISSING | FACTUAL_ORPHAN, NOT_CANONICALLY_CONSUMED | Establish typed station/case/combo/grain contract before design checks. |
| 15 | Combo identity / combo binding for beam design | Shared combo contract infrastructure exists; column-specific demand/binding code also exists | No pinned beam concrete-design consumer binding verified | EXTEND | EVIDENCE_GRAIN_GAP, VALIDATION_DEBT | Reuse generic combo identity; add beam-specific adapter/binding. Do not generalize column DTOs. |
| 16 | ETABS concrete-design `GetSummaryResultsBeam` ABI | Historical Library OAPI verified-contract pack has no tuple contract | No historical canonical decoder/reducer/beam consumer verified at pinned SHA | MISSING | EVIDENCE_GRAIN_GAP, VALIDATION_DEBT | Historical classification remains MISSING/UNVERIFIED. Define exact tuple, field semantics, return/length/unit/provenance contracts before use. |
| 17 | Legacy `design/beams` context DTO | `design/beams/context.py::BeamModelContext` | Consumed by legacy geometry core and broader local beam package; not consumed by canonical geometry vertical slice | QUARANTINE | LEGACY_BYPASS, NOT_CANONICALLY_CONSUMED | Do not promote. Extract only explicitly proven factual concepts into canonical adapters. |
| 18 | Legacy beam geometry calculator/local result DTOs | `design/beams/calculators/geometry.py::{GeometryCheck,GeometryResult,TBDYGeometryCalculator}` | `design/beams/geometry_core.py` consumes it; canonical runner explicitly excludes legacy runtime execution | RETIRE | AUTHORITY_DUPLICATION, LEGACY_BYPASS | Retire as engineering authority after parity/golden comparison; no direct FCR/report consumption. |
| 19 | Legacy geometry core/local status | `design/beams/geometry_core.py::GeometryCoreResult` | Local caller chain consumes/propagates string `status`; not canonical `CheckResult` | RETIRE | AUTHORITY_DUPLICATION, LEGACY_BYPASS, NOT_CANONICALLY_CONSUMED | Replace callers with typed canonical path; no status translation as authority. |
| 20 | Legacy beam evaluation/orchestration package | `design/beams/beam_module.py`, `evaluation_package.py` are present in exact design tree | Presence verified; full production-root caller closure not established in pinned audit | QUARANTINE | NOT_CANONICALLY_CONSUMED, LEGACY_BYPASS | Treat as noncanonical until each caller is migrated or removed. No module-presence promotion. |
| 21 | Legacy reinforcement/flexure/shear/local selection | `design/beams/rebar_set.py` and broad legacy beam module/context fields | Geometry vertical slice explicitly forbids beam flexure/shear/rebar adequacy/governing selection; no canonical beam design consumer established | QUARANTINE | AUTHORITY_DUPLICATION, LEGACY_BYPASS, VALIDATION_DEBT | Future design work must be source-bound slices, not legacy-module activation. |
| 22 | FCR / project coverage binding | Shared coverage/FCR infrastructure exists; geometry slice emits coverage rows/execution trace | Geometry checks have coverage artifacts; exact beam-specific enrollment into final FCR/project reconciliation not established | EXTEND | REPORT_BINDING_GAP, NOT_CANONICALLY_CONSUMED | Add beam rule enrollment and prove one-to-one CheckResult/coverage closure. |
| 23 | `BuildingReportModel` / final report projection | Shared unified-report infrastructure exists in project architecture | No exact pinned beam geometry/design result-to-final-building-report binding established by W3 audit | EXTEND | REPORT_BINDING_GAP | Add beam adapter/projection only; report must never recompute or reinterpret rule truth. |
| 24 | Independent beam goldens + CI validation | Library beam golden directory is placeholder; historical OAPI beam ABI is unverified | No independent beam golden acceptance gate established | MISSING | VALIDATION_DEBT, CI_PROCESS_DEBT | Create independent regulatory/factual goldens per slice and CI gates before supervisor acceptance of future production authority. |

### Matrix conclusion

The pinned SHA already contains a real canonical typed beam-geometry foundation, but it is not a complete beam authority stack. The safe seam is narrow: preserve the typed `CheckResult` geometry path and F0.2 beam-min-width declaration; quarantine/retire local `design/beams` status/result authority; add source review, factual adapters, FCR/report closure, independent goldens, and verified beam-design ABI in explicit later slices.

## 4. Legacy `tbdy_engine/design/beams` findings

The legacy/local path must not be conflated with the typed canonical F0/check-engine path.

| Behavior | Pinned-SHA finding | Authority consequence |
|---|---|---|
| zero/default sentinels | VERIFIED in `design/beams/context.py`: missing required numeric fields become `0.0`; missing integer becomes `0`; missing text becomes empty string while also being recorded in `missing_inputs` | Permissible only as legacy parsing mechanics; forbidden as canonical factual truth. Canonical adapters must carry unavailable/unresolved explicitly. |
| caller-provided status | VERIFIED local status propagation: local geometry calculator produces string `OK/FAIL`; `geometry_core.py` returns `status=geometry.status`; broader legacy package uses local DTO/status patterns | Local status is not canonical `CheckResult` authority. |
| section-name inference | VERIFIED as a legacy concern from prior audit; W3 does not establish a pinned canonical contract allowing section-name parsing to become geometry/material truth | QUARANTINE; future adapter must use verified section APIs/typed facts. |
| magnitude-based unit inference | VERIFIED as a legacy concern from prior audit; no pinned canonical permission exists to infer physical units from value magnitude | QUARANTINE; canonical facts require explicit unit provenance. |
| local result DTOs | VERIFIED: `GeometryCheck`, `GeometryResult`, `GeometryCoreResult`; additional local package DTOs exist | RETIRE/QUARANTINE as engineering authority; map to canonical facts/check inputs, not to parallel PASS/FAIL. |
| fallback/default behavior | VERIFIED in context builders and local package behavior; exact caller-specific fallbacks not exhaustively promoted | Fail-closed canonical replacements only; unresolved exact cases remain UNVERIFIED, not inferred. |

The exact canonical geometry runner explicitly identifies `legacy_runtime_execution`, `beam_flexure`, `beam_shear`, `governing_combo_selection`, and `force_envelope_selection` as forbidden scope. That is direct evidence that the canonical geometry vertical slice is not a wrapper around the legacy beam design package.

## 5. Historical OAPI authority vs supplemental current-live observation

### Historical pinned SHA

`GetSummaryResultsBeam` semantic ABI is classified:

- class: `MISSING`
- verification: `UNVERIFIED`
- debts: `EVIDENCE_GRAIN_GAP`, `VALIDATION_DEBT`

Reason: the historical Library OAPI verified-method contract does not define a verified tuple/field contract, and W3 found no pinned canonical semantic decoder + governing reducer that could lawfully convert that call into beam engineering evidence.

### SUPPLEMENTAL_CURRENT_LIVE_OBSERVATION_ONLY

The supplied later observation may be recorded only as:

- 666 beam identities observed
- 658 supported rectangular RC beams observed
- 8 unsupported/non-rectangular observed
- `GetSummaryResultsBeam` available in that current live environment
- 12 sampled nonzero result populations
- ETABS return code 0 in those samples
- `semantic_decode_performed=false`
- `governing_reduction_performed=false`
- `engineering_authority_claimed=false`

This is acquisition-feasibility evidence only. It is not backported into `54113f58...` historical authority and cannot produce demand, governing reinforcement, PASS/FAIL, FCR closure, or report truth.

## 6. Regulatory/source map

The classifications below are about source-review state, not whether code exists.

| Proposed beam engineering rule | Pinned implementation state | Source-review classification | W3 disposition |
|---|---|---|---|
| Minimum beam web width | Typed F0.2 rule plus member-geometry numeric registration exists | IMPLEMENTED_BUT_NOT_INDEPENDENTLY_SOURCE_REVIEWED | Dedicated reviewed beam claim + approved implementation binding required before claiming F0.9 source-bound closure. |
| 300-mm beam depth sub-condition | Canonical member-geometry registration exists, with explicit incomplete-scope note | IMPLEMENTED_BUT_NOT_INDEPENDENTLY_SOURCE_REVIEWED | SOURCE_REVIEW_GAP; preserve the sub-condition scope exactly. |
| h/bw maximum ratio | Canonical member-geometry registration exists | IMPLEMENTED_BUT_NOT_INDEPENDENTLY_SOURCE_REVIEWED | SOURCE_REVIEW_GAP; source-bind before migration to next authority level. |
| Ln/h condition appearing in legacy calculator | Legacy local implementation only | SOURCE_REVIEW_GAP | Do not migrate numerically until source meaning/applicability is independently reviewed. |
| flexural longitudinal reinforcement demand/adequacy | Legacy package concepts/fields exist; no canonical source-bound beam rule established | MISSING | New reviewed rule package required. |
| minimum/maximum longitudinal reinforcement and detailing | No complete W3-pinned source-bound beam authority established | MISSING | New reviewed claims and explicit applicability required. |
| shear demand/resistance/stirrup design | Legacy package concepts exist; canonical geometry runner excludes beam shear | MISSING | New reviewed claims + typed factual demand contract required. |
| capacity-design/governing seismic beam actions | Not in canonical geometry scope | MISSING | Separate later source review and combo/action authority required. |
| ETABS required-rebar/design-summary semantic interpretation | Historical tuple contract absent | SOURCE_REVIEW_GAP | First verify factual ABI/semantics; only then bind any regulatory rule that consumes the normalized facts. |

No new `02_REVIEWED_CLAIMS/beams/**` claim package is created by W3 because the allowed Library folder contains no underlying completed independent review from which W3 could truthfully mint approved beam claims. Creating claims merely from implementation constants would reverse the authority chain.

## 7. Shared-infrastructure reuse analysis

| Infrastructure | Classification | Beam treatment |
|---|---|---|
| EvidenceEpoch | REUSE_AS_IS | Keep one evidence epoch/provenance contract. Beam adapters populate it; no beam-local epoch DTO. |
| model fingerprint | REUSE_AS_IS | Use existing fingerprint identity unchanged to bind facts to a model state. |
| component identity | EXTEND_WITH_BEAM_ADAPTER | Reuse canonical identity semantics, but map ETABS beam/frame identity explicitly; do not parse names as authority. |
| strict topology | EXTEND_WITH_BEAM_ADAPTER | Reuse strict topology principles; create beam-specific mapping only for facts/rules that need connectivity/support/span context. Do not generalize column DTOs. |
| combo identity / combo binding | EXTEND_WITH_BEAM_ADAPTER | Reuse generic combo identity; beam station/action/design-result binding needs its own adapter. Column demand-state DTOs remain column-owned. |
| CheckResult | REUSE_AS_IS | Formal beam decisions use the existing canonical result contract. No BeamResult PASS/FAIL twin. |
| FCR | REUSE_AS_IS | Core reconciliation semantics stay shared. Beam enrollment/coverage rows are adapters/configuration, not a new FCR. |
| BuildingReportModel / reporting | EXTEND_WITH_BEAM_ADAPTER | Reuse report truth model; add beam projection fields consuming canonical CheckResults/facts only. No report-local engineering computation. |

Column-specific section-capacity, PMM, longitudinal-layout, demand-state, or stability DTOs are explicitly `DO_NOT_GENERALIZE` into fake member-generic abstractions. Reuse is allowed only for genuinely shared infrastructure contracts.

## 8. Target beam module boundaries

The target boundary is conceptual; W3 does not implement it.

1. **Factual acquisition adapter** — owns read-only ETABS/raw-provider mapping, units, identities, provenance, availability and evidence grain. No regulatory constants, PASS/FAIL or governing rule.
2. **Normalized beam factual contracts** — beam geometry/material/action/design-result DTOs only where required by an approved slice. No source-law interpretation.
3. **Regulatory source authority** — reviewed claim/anchor/binding packages under the F0.9 chain. Owns applicability and rule meaning.
4. **Pure engineering evaluator** — typed dependencies in, deterministic engineering value/check result out; no hidden data acquisition.
5. **CheckResult/FCR binding** — one canonical formal result and coverage identity per member/rule/evidence epoch.
6. **Building report projection** — reads canonical facts/results and preserves source/evidence/status. No recomputation.
7. **Legacy `design/beams`** — quarantine/retirement zone during migration; never factual or regulatory authority by mere reuse.

## 9. Beam factual fields required by future slices

### BEAM-SLICE-1 minimum geometry

Required facts are deliberately narrow:

- stable beam/component identity
- story identity
- section identity
- component type
- beam web width, explicit length unit
- beam overall depth, explicit length unit where depth rules are included
- proven §7.4.1.1 applicability state; unresolved must fail closed
- section-shape/supporting facts only if the reviewed applicability claim requires them
- source/provider references
- EvidenceEpoch
- model fingerprint
- availability/completeness status

### BEAM-SLICE-2 design-result foundation

Only after the ABI is verified:

- stable beam/component identity
- story/section identity
- station/location identity
- case/combo identity and explicit design-combo binding
- exact `GetSummaryResultsBeam` normalized fields selected by verified semantic mapping
- result population length/index correspondence
- explicit force/moment/area units
- ETABS return code and availability status
- supported/unsupported geometry/material scope
- EvidenceEpoch/model fingerprint/source refs
- raw-row evidence sufficient to reproduce normalization
- deterministic governing-reduction inputs and output provenance, if reduction is in slice scope

No field becomes engineering authority merely because ETABS supplies it.

## 10. Downstream facts required by FCR/reporting

For each beam rule/report row downstream layers need:

- canonical check/rule ID and rule version
- component identity/type, story, section
- applicability state and reason when not applicable/unresolved
- coverage status and required factual dependencies
- canonical `CheckResult.status`
- value/limit/ratio/ratio type/unit where applicable
- evidence/source references and EvidenceEpoch/model fingerprint
- explicit unavailable/unsupported/block reason
- source-review/binding identifiers once available
- case/combo/station/governing provenance for design-result rules
- no raw legacy `status` strings as report truth

FCR must reconcile required population against emitted canonical result/blocked/no-data evidence. `BuildingReportModel` must project that truth without engineering reinterpretation.

## 11. BEAM-SLICE-1 — Source-bound minimum geometry closure

**MISSION**  
Close one narrow, source-reviewed beam geometry path from factual evidence through canonical `CheckResult`, FCR and reporting, beginning with minimum width and adding only independently reviewed §7.4.1.1 geometry sub-rules.

**REGULATORY_SOURCE_BOUNDARY**  
TBDY/TS500 claims independently reviewed in the Library and bound through the approved F0.9 source-authority chain. Existing code references or implementation constants are not substitutes for review.

**FACTUAL_INPUTS**  
Stable beam identity, story, section, component type, width/depth as required, explicit units, applicability facts, provenance, EvidenceEpoch, model fingerprint, availability/completeness.

**ENGINEERING_AUTHORITY**  
Validated source-bound typed regulatory check. Existing `checks/member_geometry.py` math may be reused only where review proves parity. Legacy `design/beams` calculators/status are excluded.

**CANONICAL_OUTPUT**  
One canonical `CheckResult` per applicable member/rule, or explicit blocked/out-of-scope/no-data truth with evidence and source refs.

**CHECKRESULT/FCR_BINDING**  
Registered typed rule -> canonical check execution -> `CheckResult` -> FCR coverage/reconciliation -> `BuildingReportModel` projection. No parallel result DTO or report-local status.

**INDEPENDENT_GOLDENS**  
Independent reviewed cases for each threshold/ratio, boundary values, below/above limit, unresolved applicability, unsupported shape/context, missing/incorrect units and missing evidence.

**LIVE_ETABS_REQUIREMENT**  
`false`. Fixture/snapshot proof is sufficient for slice acceptance unless a separately authorized task adds live verification.

**WRITE_BOUNDARIES**  
Future production task: only reviewed beam source package/binding, narrow beam factual adapter if needed, typed rule registration/evaluator, focused tests/goldens and FCR/report adapter. W3 itself writes Library handoff only.

**NON_GOALS**  
Flexure, shear, reinforcement selection, ETABS concrete-design semantic decoding, automatic model changes, broad legacy migration, hidden defaults, report redesign.

**ACCEPTANCE_GATES**

1. independent source review and approved binding;
2. explicit units/provenance and fail-closed availability;
3. no legacy status/fallback authority;
4. deterministic typed evaluator;
5. independent goldens;
6. focused + broad regression/CI gate;
7. one-to-one CheckResult/FCR identity closure;
8. BuildingReportModel projection with no recomputation;
9. unsupported/unresolved cases remain truthful.

## 12. BEAM-SLICE-2 — Verified concrete-design factual contract + one reviewed consumer

**MISSION**  
Establish a verified beam concrete-design factual ABI and use it in exactly one independently reviewed beam engineering rule, proving canonical closure without activating the broad legacy beam design package.

**REGULATORY_SOURCE_BOUNDARY**  
Only the source claim(s) needed by the selected single engineering rule. ETABS output semantics are factual-contract evidence, not regulatory authority.

**FACTUAL_INPUTS**  
Typed normalized `GetSummaryResultsBeam` population, stable beam identity, story/section, station/location, case/combo/design-combo identity, explicit units, return code, population completeness, EvidenceEpoch/model fingerprint and raw-row evidence.

**ENGINEERING_AUTHORITY**  
Two separated stages: (a) verified factual semantic decoder and deterministic governing reduction, if required, with no PASS/FAIL; (b) source-bound regulatory evaluator producing the formal decision. Caller-provided status is forbidden.

**CANONICAL_OUTPUT**  
Typed normalized beam design evidence plus canonical `CheckResult` for one reviewed rule. Unsupported/unavailable/unresolved results are explicit.

**CHECKRESULT/FCR_BINDING**  
Raw ETABS tuple -> verified beam factual adapter -> normalized evidence -> typed regulatory dependency -> canonical `CheckResult` -> FCR -> BuildingReportModel. Raw tuples and legacy DTOs never feed report truth directly.

**INDEPENDENT_GOLDENS**  
ABI fixtures for exact tuple order/length/semantics/units, invalid return/population cases, deterministic reduction fixtures, and independent engineering goldens for the single reviewed rule.

**LIVE_ETABS_REQUIREMENT**  
`false` for W3 and not a mandatory slice gate unless separately authorized. The supplied current-live snapshot remains supplemental-only and cannot replace the historical ABI contract or independent fixtures.

**WRITE_BOUNDARIES**  
Future task may write only narrow OAPI/read adapter/contracts, normalized beam evidence DTO, selected rule/source binding, focused tests/goldens and canonical closure adapters. No ETABS model mutation.

**NON_GOALS**  
Complete beam design, auto-rebar selection, broad flexure+shear rollout, hidden envelope selection, magnitude-based unit guessing, section-name inference, column-DTO generalization, legacy `beam_module` promotion, report-local engineering.

**ACCEPTANCE_GATES**

1. exact verified `GetSummaryResultsBeam` tuple/semantic contract;
2. explicit return-code, length/index, unit and population validation;
3. stable beam/case/combo/station identity;
4. deterministic factual normalization/reduction with traceable raw evidence;
5. independently reviewed regulatory claim and approved implementation binding;
6. canonical `CheckResult` only;
7. FCR/report closure;
8. independent ABI + engineering goldens;
9. CI regression/determinism gates;
10. unsupported/unavailable cases fail closed without fabricated zeros/status.

## 13. Stable foundations, duplicate authority, conditional rules, missing scope

### Stable foundations

- canonical `CheckResult`
- `FeatureSnapshot`/coverage/check-input architecture
- `MinimalCheckEngine` formal beam geometry consumption
- F0.2 typed beam minimum-width declaration
- generic F0.9 authority infrastructure
- source catalog identity/fingerprints
- shared FCR/report architecture

### Duplicate / accidental authority

- local `design/beams/calculators/geometry.py` duplicates formal geometry decisions and local status DTOs
- legacy context defaults can masquerade as values if consumed outside its own validation discipline
- broad legacy beam module contains design concepts not enrolled in the canonical F0/FCR/report chain

### Conditional / deferred

- beam §7.4.1.1 applicability is required and must be factual/proven, not guessed
- 300-mm depth registration explicitly states that it is only a sub-condition, not complete clause compliance
- beam action/design-result semantics and governing selection are deferred until verified factual contracts exist

### Missing regulatory/verification scope

- independent reviewed Library beam claims
- beam-specific F0.9 approved source binding
- historical verified `GetSummaryResultsBeam` ABI
- canonical flexure/shear/reinforcement source-bound checks
- independent beam goldens
- proven final beam FCR/BuildingReportModel closure

## 14. Verification performed by W3

Static/read-only verification only:

- exact commit/tree pin verification at `54113f58...`
- exact-SHA directory/file inspection for canonical and legacy beam paths
- actual canonical import/consumer trace from member registrations into `MinimalCheckEngine`
- actual geometry vertical-slice caller trace into canonical engine/results
- F0.2 beam-min-width typed declaration/dependency/evaluator inspection
- exact `regulatory/sources/` inventory showing no dedicated beam source-binding package
- legacy context/default/local-result inspection
- Library source catalog, reviewed-claims, OAPI contract, architecture, roadmap, beam golden and report-reference inspection
- supplemental live snapshot reviewed without executing ETABS and without backporting its observations

Not performed:

- production mutation
- live ETABS execution
- claim approval
- canonical designation
- merge-ready declaration

## 15. Open gaps carried forward, not blockers to W3 delivery

1. Independent reviewed beam claims are absent from the Library.
2. Beam-specific F0.9 approved implementation/source binding is absent at the pinned SHA for the audited beam rules.
3. Historical verified `GetSummaryResultsBeam` tuple/semantic contract is absent.
4. Exact canonical beam force/design-result acquisition and governing-reduction chain is absent/unverified.
5. Independent beam goldens are absent.
6. Beam-specific final FCR/BuildingReportModel closure is not established by the pinned audit.
7. Some legacy root callers remain intentionally `UNVERIFIED`; this causes quarantine, not promotion and not a W3 blocker.

## 16. Worker status request

`ACCEPT`

This is a request for supervisor disposition only. W3 does not declare these recommendations canonical and does not declare the Library PR merge-ready.
