# Genesis

## Windows / PowerShell

1. Extract the bundle.
2. Open PowerShell inside `TBDY-Engineering-Library`.
3. Authenticate once: `gh auth login`.
4. Run: `./bootstrap.ps1`.

If the repo does not exist, the script creates public `feridunfc/TBDY-Engineering-Library`; if it already exists empty, it pushes genesis `main`.

Validation:

```powershell
python scripts\validate_library.py
python scripts\check_code_repo_state.py
```

Worker packet:

```powershell
python scripts\print_worker_packet.py W1-ENGINE-REALITY-AUDIT
```

Worker handoff skeleton:

```powershell
python scripts\new_handoff.py W1-ENGINE-REALITY-AUDIT
```

Supervisor reads `90_HANDOFFS/inbox/<TASK_ID>/handoff.json` + `report.md`, then independently checks the linked code SHA/diff/CI before acceptance.
