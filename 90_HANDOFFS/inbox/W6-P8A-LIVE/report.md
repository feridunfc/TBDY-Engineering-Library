# P8A_LIVE_PREREQUISITES_READY_FOR_SUPERVISOR

```text
TASK_ID: W6-P8A-LIVE
CODE_BASE: 54113f58e73ed039a22f768bf31e589fd8e6d86d
CODE_HEAD: 54113f58e73ed039a22f768bf31e589fd8e6d86d
BRANCH: worker/W6-P8A-LIVE
CHANGED_PATHS:
- 90_HANDOFFS/inbox/W6-P8A-LIVE/handoff.json
- 90_HANDOFFS/inbox/W6-P8A-LIVE/report.md
FIRST_REAL_BLOCKER: LIVE_WINDOWS_ETABS_RUNTIME_NOT_AVAILABLE_TO_WORKER
DISPOSITION_REQUESTED: BLOCKED
```

## Scope and authority boundary

This handoff follows `06_TASK_PACKS/active/W6-P8A-LIVE.json` and its sibling instructions. PASS-0 was not repeated. The production repository is pinned to exact SHA `54113f58e73ed039a22f768bf31e589fd8e6d86d`. No production implementation is authorized and no production file was modified.

The task requires Windows plus a live ETABS session. This worker execution environment does not expose that runtime. Therefore source inspection is recorded only as source inspection; it is not promoted into live execution evidence.

The governing library constraints remain:

- unknown does not become PASS;
- no silent population loss or hidden fallback;
- state-changing ETABS reads require `snapshot -> establish -> verify -> acquire -> restore -> re-read -> assert restoration`;
- historical tuple layout is not a live Python binding contract;
- component-level column readiness does not imply component x exact-combo analysis-basis eligibility.

## Exact-base source observations

Exact production SHA existence was verified for `54113f58e73ed039a22f768bf31e589fd8e6d86d`.

At that exact SHA, `tbdy_engine/integration/live_beam_geometry_f0.py` contains both `normalize_observed_etabs_model_path` and `model_fingerprint_from_path`. This proves source presence only. It does not satisfy the required fresh-interpreter command execution.

At that exact SHA, `tbdy_engine/etabs/safety.py` contains the factual ETABS safety boundary and reversible DatabaseTables selection-state infrastructure. This proves an existing owner exists; it does not prove restoration on the current live model.

The engineering library currently records `DesignConcrete.GetSummaryResultsColumn` as `LIVE_PYTHON_TUPLE_LAYOUT = OPEN`. The frozen historical decoder expects `NumberItems` at index 0 and return status at index 13, but the library explicitly classifies that as historical evidence only until a live Python runtime probe confirms it. No dual-layout or heuristic parser is permitted.

The ownership matrix records P8A full result acquisition as `OPEN` and the component x exact-design-combo analysis-basis linkage as `BLOCKED`.

## Required live prerequisite results

### CURRENT_MAIN

`54113f58e73ed039a22f768bf31e589fd8e6d86d`

### ETABS_VERSION

`NOT_OBSERVED_THIS_WORKER`

### PYTHON_COM_LIBRARY

`NOT_OBSERVED_THIS_WORKER`

No historical binding declaration is substituted for runtime observation.

### PREREQ_1

`NOT_CLOSED_LIVE_EXECUTION_UNAVAILABLE`

Required fresh-interpreter commands:

1. `python -c "from tbdy_engine.integration.live_beam_geometry_f0 import model_fingerprint_from_path; assert model_fingerprint_from_path is not None"` -> `NOT_EXECUTED`
2. `python -c "from tbdy_engine.integration.live_beam_geometry_f0 import normalize_observed_etabs_model_path; assert normalize_observed_etabs_model_path is not None"` -> `NOT_EXECUTED`
3. `python -c "import tbdy_engine.integration.live_beam_geometry_f0 as m; assert m.model_fingerprint_from_path is not None; assert m.normalize_observed_etabs_model_path is not None"` -> `NOT_EXECUTED`

`MODEL_IDENTITY_PRODUCTION_DELTA = NONE`

No `model_identity.py` is proposed or authorized.

### GetSummaryResultsColumn runtime contract

`GETSUMMARYRESULTSCOLUMN_CALL_FORM = NOT_EXECUTED_LIVE`

`GETSUMMARYRESULTSCOLUMN_RAW_TYPE = NOT_OBSERVED`

`GETSUMMARYRESULTSCOLUMN_RAW_LENGTH = NOT_OBSERVED`

`GETSUMMARYRESULTSCOLUMN_INDEX_MAP = NOT_PROVEN_BY_LIVE_RUNTIME`

Required per-index Python type, scalar/array classification, array lengths, NumberItems location, field locations and return-status location were not observed in a live Python COM call.

`HISTORICAL_DECODER = NOT_CLASSIFIED_RUNTIME_PROOF_UNAVAILABLE`

Neither `REUSE_SEMANTICS_CONFIRMED` nor `HISTORICAL_POSITIONAL_DECODER_INCOMPATIBLE` is asserted without the required runtime observation.

### Zero-row contract

`ZERO_ROW_RUNTIME = NOT_OBSERVED`

The proposed contract is preserved without weakening:

`successful API call + NumberItems == 0 + all required arrays empty -> NO_DATA / reason=NO_DESIGN_RESULT_ROWS`

The canonical component must remain accounted for and ETABS-required-rebar promotion remains blocked. No ETABS state was altered to manufacture a zero-row case.

### Factual case types

`CASE_TYPE_TABLES = NOT_OBSERVED_LIVE`

`CASE_TYPE_HEADERS = NOT_OBSERVED_LIVE`

`CASE_TYPE_POPULATION = NOT_OBSERVED_LIVE`

`CASE_TYPE_COMPLETENESS = NOT_PROVEN_LIVE`

No current worker claim is made for actual ETABS table names, row counts, exact `case_name -> LinStatic | LinRespSpec` population, duplicates, summary-to-subtype missing identities or subtype-to-summary orphans.

No regex, EX/EY/EQ name inference, substring inference, manual map or runner-owned case classification was used.

### DatabaseTables safety

`DATABASETABLES_BEFORE = NOT_OBSERVED`

`DATABASETABLES_ESTABLISHED = NOT_OBSERVED`

`DATABASETABLES_AFTER = NOT_OBSERVED`

`DATABASETABLES_RESTORED = NOT_PROVEN`

The current source contains an accepted restoration owner, but the required live before/established/after equality proof could not be executed in this worker environment.

### Full factual population feasibility

`FULL_FACTUAL_POPULATION_FEASIBILITY = NOT_PROVEN_LIVE`

The required eventual terminal accounting remains unchanged: every canonical component must end in exactly one factual acquisition state such as `FACTUAL_ROWS`, `EXPLICIT_ZERO_ROW_NO_DATA`, or `EXPLICIT_BLOCKED_ACQUISITION`. No component may disappear silently.

This worker does not claim full-model feasibility from historical provider behavior, source contracts, documentation, or prior model output because the task explicitly requires live factual closure.

## Separate analysis-basis boundary

`PREREQ_3 = BLOCKED_EXACT_COMBO_ANALYSIS_BASIS_LINK_NOT_PROVEN`

This blocker is intentionally not solved here. Component-level `ColumnDesignDemandReadiness[COMPONENT].READY` was not broadcast to selected design combinations and no synthetic combo-grain analysis-basis projection was created.

## Safety / mutation record

```text
analysis_run = false
design_run = false
model_save = false
assignment_mutation = false
combination_mutation = false
persistent_unit_change = false
ETABS_REQUIRED_REBAR_promotion = false
ENGINE_SELECTED_REBAR = false
production_code_change = false
```

## First real blocker

`LIVE_WINDOWS_ETABS_RUNTIME_NOT_AVAILABLE_TO_WORKER`

The requested prerequisite closure depends on runtime facts that cannot be truthfully recovered from source inspection or historical evidence. The proper worker disposition is therefore `BLOCKED` pending execution by a Windows worker attached read-only to the target live ETABS model.

## Production delta

`PRODUCTION_DELTA = NONE`

No code commit, production PR, merge, engineering promotion, or selection authority change was performed.
