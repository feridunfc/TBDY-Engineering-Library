# Supervisor Gate

Supervisor independently verifies:

1. exact branch/base/head and merge-base;
2. actual changed paths;
3. reuse map;
4. source/evidence correctness;
5. source-bound authority;
6. one authority per decision;
7. units;
8. fail-closed behavior;
9. population/completeness;
10. CheckResult/RuleClosureOutcome;
11. FCR/report binding where applicable;
12. focused/affected/broad tests;
13. frozen-base delta and failure signatures;
14. determinism;
15. repository hygiene;
16. live ETABS evidence where required;
17. scope.

Verdicts: `ACCEPT`, `READY_FOR_PR`, `READY_FOR_MERGE`, `NEEDS_FIX`, `SCOPE_DRIFT`, `BLOCKED`.
