# TBDY Engineering Library

Public governance/source/task repository for `feridunfc/TBDY`.

This repo is **not** the production engine.

- Production code/tests/CI/PRs: `feridunfc/TBDY`
- This repo: constitution, reviewed source notes, OAPI proofs, roadmap, task packs, handoffs, audits, golden references, report references.
- `main`: supervisor-accepted knowledge only.
- Worker output: branch/PR + `90_HANDOFFS/inbox/<TASK_ID>/handoff.json` + `report.md`.

Current code-repo main pinned at genesis:

`54113f58e73ed039a22f768bf31e589fd8e6d86d`

Before assigning a task:

```bash
python scripts/validate_library.py
python scripts/check_code_repo_state.py
python scripts/print_worker_packet.py W1-ENGINE-REALITY-AUDIT
```

See `GENESIS.md`, `PUBLIC_SOURCE_POLICY.md`, and `00_CONSTITUTION/WORKER_PROTOCOL.md`.
