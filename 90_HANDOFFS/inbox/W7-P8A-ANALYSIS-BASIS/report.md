TASK_ID: W7-P8A-ANALYSIS-BASIS
CODE_BASE: 54113f58e73ed039a22f768bf31e589fd8e6d86d
CODE_HEAD: 54113f58e73ed039a22f768bf31e589fd8e6d86d
BRANCH: worker/w7-p8a-analysis-basis
CHANGED_PATHS: 90_HANDOFFS/inbox/W7-P8A-ANALYSIS-BASIS/handoff.json; 90_HANDOFFS/inbox/W7-P8A-ANALYSIS-BASIS/report.md
FIRST_REAL_BLOCKER: BLOCKED_EXACT_COMBO_ANALYSIS_BASIS_LINK_NOT_PROVEN
DISPOSITION_REQUESTED: BLOCKED

# P8A_ANALYSIS_BASIS_SEMANTIC_CLOSURE_PACK

## Scope and provenance

This review is limited to W7 P8-a: the semantic grain gap between component-scoped `ColumnDesignDemandReadiness` and combo-grain analysis-basis eligibility. No production code was modified, no live ETABS acquisition was performed, no synthetic structural evidence was introduced, and no P8-b/P8-c authority was used to close this task.

Production evidence was inspected only at the manifest-pinned commit:

`feridunfc/TBDY@54113f58e73ed039a22f768bf31e589fd8e6d86d`

The Library manifest and task instruction require fail-closed behavior when an exact selected concrete-design combo cannot be proven against the accepted analysis basis for the same component/model/EvidenceEpoch.

## Decision

**Result:** `BLOCKED_EXACT_COMBO_ANALYSIS_BASIS_LINK_NOT_PROVEN`

**PREREQ-3:** remains `BLOCKED`.

The pinned producer proves useful parts of the combo side of the chain, but it does not expose a typed combo-grain join to accepted analysis-basis compatibility. A component-level `READY`/`MATCH` therefore cannot be copied or broadcast to every combo.

## Exact producer trace

### 1. Component readiness is coarser than the required decision grain

`tbdy_engine/design/columns/column_design_readiness.py` defines `ColumnDesignDemandReadiness` at `component_id` grain. It carries `status`, `analysis_basis_status`, `second_order_treatment`, demand/slenderness objects, `blocked_items`, aggregate `source_refs`, and an optional stability stiffness basis.

The resolver computes one component readiness result. Its returned contract does **not** contain a per-combo analysis-basis evidence map, a combo-specific basis-compatibility reference, a model fingerprint, or an `EvidenceEpoch` field.

This matters because Library authority rules explicitly forbid copying a coarse-grain status into finer-grain authority.

### 2. Exact combo identity and factual leaf case types exist on the demand side

`tbdy_engine/design/columns/column_design_demand_engine.py` preserves `ColumnComboDefinition`, `ColumnComboDemandResult`, classification, reconstructed demand build, promoted states, and blocked combo names.

`tbdy_engine/design/columns/combo_pattern_engine.py` classifies a combo from factual structure rather than its name. Current supported scope requires `LINEAR_ADD`, flattened `LOAD_CASE` constituents, and factual case types `LinStatic` / `LinRespSpec`. Nested/non-load-case constituents are explicitly blocked rather than guessed.

Therefore the producer has a real combo-side semantic chain for supported flattened combinations; it is not necessary or acceptable to infer semantics from the combo name.

### 3. Sign reconstruction is preserved, but analysis-basis identity is not joined

`tbdy_engine/design/columns/design_demand_states.py` reconstructs supported linear combo demand states. For response-spectrum constituents it generates the eight P-M2-M3 sign permutations; for static-only combinations it generates exact linear states. Generated `ColumnDemandState` records preserve component, combo name in `output_case`, end/station, sign-permutation step code where applicable, and a source identity assembled from constituent rows.

That is sufficient to trace demand reconstruction. It is **not** sufficient to prove analysis-basis eligibility for that combo because those states do not carry:

- the accepted analysis-basis compatibility artifact/reference,
- the model fingerprint to which that compatibility applies,
- the `EvidenceEpoch` to which that compatibility applies.

The exact selected/given combo can therefore be identified on the demand side without proving that the same exact combo is covered by the accepted analysis basis.

### 4. Stale/reanalysis semantics cannot be safely projected from component status

The Architecture Integration Freeze makes analysis-basis mismatch dependency-scoped and treats reanalysis as producing a new immutable `EvidenceEpoch`; stale analysis-derived evidence must not be silently reused. The same freeze also states that analysis-basis snapshot/provenance artifacts must not become a second authority.

Consequently, the smallest acceptable P8-a closure is a **join**, not a new analysis-basis calculator: combo-side facts must reference already accepted analysis-basis compatibility at the same model/epoch grain.

The current Library roadmap independently records that the exact combo-analysis-basis link remains blocked at the pinned code main.

## Exact missing fact

The missing fact is:

> For the exact governing/selected concrete-design combo of a component, there is no typed artifact-backed record that joins that combo's exact definition and factual leaf case types/sign reconstruction basis to the already accepted analysis-basis compatibility for the **same component, model fingerprint, and EvidenceEpoch**.

A minimally sufficient binding must be able to prove, without re-deriving authority:

1. component identity;
2. exact governing combo identity;
3. exact combo definition/constituents;
4. factual leaf case types;
5. response-spectrum sign/reconstruction basis when applicable;
6. accepted analysis-basis compatibility identity/status;
7. same model fingerprint;
8. same immutable `EvidenceEpoch`.

Until that join exists as real evidence, combo-grain `AnalysisBasisEligibilityEvidence` is not proven.

## Downstream consequence

Any downstream prerequisite that requires `analysis_basis_eligibility` for an exact design combo must remain blocked. In particular, no capacity or selection branch may treat a component-level analysis-basis `MATCH` as proof that the governing combo is eligible; this review does not clear any downstream `0.90 × phiPnA`-dependent gate or `ENGINE_SELECTED_REBAR` path.

## Boundary and validation record

- Manifest and sibling task instructions were read before the implementation audit.
- Exact production commit used: `54113f58e73ed039a22f768bf31e589fd8e6d86d`.
- Production code changes: none.
- Live ETABS: not run.
- Synthetic structural evidence: not used.
- Component `READY/MATCH` broadcast to combos: not used.
- P8-b/P8-c scope: not entered.
- Library writes are limited to the two required files under `90_HANDOFFS/inbox/W7-P8A-ANALYSIS-BASIS/`.

## Supervisor handoff

Requested disposition is `BLOCKED`. Maintainer/supervisor review should independently verify the missing combo-to-basis join and decide any later promotion. This worker report does **not** assert `CANONICAL` or `READY_FOR_MERGE` status.
