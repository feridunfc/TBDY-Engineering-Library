# Read-Only ETABS Safety

State-changing reads must follow:

`snapshot → establish → verify → acquire → restore → re-read → assert restoration`.

No analysis, design, save, assignment mutation, combination mutation, or persistent unit change unless explicitly authorized in the task.
