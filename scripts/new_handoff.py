#!/usr/bin/env python3
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit('usage: python scripts/new_handoff.py TASK_ID')
tid=sys.argv[1]; tp=ROOT/'06_TASK_PACKS/active'/f'{tid}.json'
if not tp.exists(): raise SystemExit(f'task not found: {tp}')
t=json.loads(tp.read_text()); d=ROOT/'90_HANDOFFS/inbox'/tid; d.mkdir(parents=True,exist_ok=True)
h=d/'handoff.json'; r=d/'report.md'
if not h.exists():
    payload={'schema_version':'1.0','task_id':tid,'code_repository':t['code_repository'],'code_base_sha':t['exact_base_sha'],'code_head_sha':'NONE','branch':'NONE','changed_paths':[],'authority':{'reused':[],'added':[],'retired':[]},'tests':{'focused':'NOT_RUN','affected':'NOT_RUN','broad_candidate':'NOT_RUN','broad_base':'NOT_RUN','new_failure_signatures':[]},'determinism':{'status':'NOT_RUN','sha_1':'','sha_2':''},'hygiene':{'diff_check':'NOT_RUN','status_short':'NOT_RUN'},'live_gate':{'status':'NOT_RUN','evidence':''},'remaining_blockers':[],'first_real_blocker':'','disposition_requested':'BLOCKED','report_path':f'90_HANDOFFS/inbox/{tid}/report.md'}
    h.write_text(json.dumps(payload,indent=2)+'\n')
if not r.exists(): r.write_text(f'# {tid} — Worker Report\n\nTASK_ID: {tid}\n\nCODE_BASE: {t["exact_base_sha"]}\n\nCODE_HEAD:\n\nBRANCH:\n\nCHANGED_PATHS:\n\nFIRST_REAL_BLOCKER:\n\nDISPOSITION_REQUESTED:\n')
print(h.relative_to(ROOT)); print(r.relative_to(ROOT))
