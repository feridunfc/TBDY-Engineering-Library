# TBDY Engine Constitution

Canonical flow:

```text
ETABS/external evidence
→ exact factual acquisition
→ model identity + EvidenceEpoch
→ canonical facts/populations
→ reviewed project/regulatory context
→ exact selection/binding
→ source-bound regulatory authority
→ CheckInput + CheckExecutionContext
→ RegulatoryCompiler
→ immutable execution plan
→ RegulatoryEngine
→ RegulatoryQuantity / CheckResult / RuleClosureOutcome
→ Coverage / FCR
→ Findings
→ BuildingReportModel
→ EngineeringProjection / AuditProjection
→ render-only artifacts
```

Non-negotiable:

1. ETABS is factual evidence, not regulatory authority.
2. Selection != compliance. Coverage != compliance. Reporting != engineering.
3. Unknown never becomes PASS.
4. One engineering decision = one canonical authority.
5. No magnitude-based unit guessing.
6. No first/last/arbitrary-max/name-resemblance authority.
7. No silent defaults, zero-fill, hidden fallback, or silent population loss.
8. Evidence preserves model identity and EvidenceEpoch.
9. Partial PASS is never whole-building compliance.
10. Reporting cannot recalculate engineering truth.
11. Analysis-basis changes may require `REANALYSIS_REQUIRED`.
12. Before new production code: prove reuse or prove owner gap.
