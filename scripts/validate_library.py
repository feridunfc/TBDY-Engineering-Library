#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
REQ=['README.md','00_CONSTITUTION/ENGINE_CONSTITUTION.md','00_CONSTITUTION/WORKER_PROTOCOL.md','config/code_repo_state.json','schemas/task.schema.json','schemas/handoff.schema.json']
SHA=re.compile(r'^[0-9a-f]{40}$'); TID=re.compile(r'^[A-Z0-9][A-Z0-9_-]+$')
def fail(msg): print('ERROR:',msg,file=sys.stderr); raise SystemExit(1)
for x in REQ:
    if not (ROOT/x).exists(): fail(f'missing {x}')
state=json.loads((ROOT/'config/code_repo_state.json').read_text())
if not SHA.fullmatch(state.get('pinned_main_sha','')): fail('invalid pinned_main_sha')
active=ROOT/'06_TASK_PACKS/active'; tasks=sorted(active.glob('*.json'))
if not tasks: fail('no active task manifests')
for p in tasks:
    d=json.loads(p.read_text()); tid=d.get('task_id','')
    if not TID.fullmatch(tid): fail(f'{p}: bad task_id')
    if p.stem!=tid: fail(f'{p}: filename != task_id')
    if not SHA.fullmatch(d.get('exact_base_sha','')): fail(f'{p}: bad base sha')
    if not p.with_suffix('.md').exists(): fail(f'{p}: missing sibling markdown')
for hp in sorted((ROOT/'90_HANDOFFS/inbox').glob('*/handoff.json')):
    d=json.loads(hp.read_text())
    for key in ['task_id','code_base_sha','code_head_sha','report_path','disposition_requested']:
        if key not in d: fail(f'{hp}: missing {key}')
    if not SHA.fullmatch(d['code_base_sha']): fail(f'{hp}: bad code_base_sha')
    if d['code_head_sha']!='NONE' and not SHA.fullmatch(d['code_head_sha']): fail(f'{hp}: bad code_head_sha')
    if not (ROOT/d['report_path']).exists(): fail(f'{hp}: missing report_path')
print(f'OK: library valid; active_tasks={len(tasks)}')
