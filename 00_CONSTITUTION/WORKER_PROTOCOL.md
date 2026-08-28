# Worker Protocol

## Start

A worker starts only from `06_TASK_PACKS/active/<TASK_ID>.json` + sibling markdown.

The manifest defines exact code SHA, allowed library read roots, allowed library write roots, allowed/forbidden code paths, and live-ETABS permission.

## Read

Read the task, `00_CONSTITUTION/`, and only the additional paths declared in the task. If a required source is absent, report a source gap; do not replace it silently.

## Write

Workers do not write directly to library `main`.

Library output goes only to `90_HANDOFFS/inbox/<TASK_ID>/` or other paths explicitly allowed by the task, on a worker branch/PR.

Production-code changes go only to the code-repository branch and paths authorized by the task.

## Finish

Every worker returns:

- `handoff.json`
- `report.md`

A worker may request `ACCEPT`, `READY_FOR_PR`, `NEEDS_FIX`, or `BLOCKED`.

A worker never self-declares `CANONICAL` or `READY_FOR_MERGE`.
