#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)<3: raise SystemExit('usage: python scripts/new_task.py TASK_ID "Title"')
tid,title=sys.argv[1],sys.argv[2]
if not re.fullmatch(r'[A-Z0-9][A-Z0-9_-]+',tid): raise SystemExit('bad TASK_ID')
s=json.loads((ROOT/'config/code_repo_state.json').read_text()); a=ROOT/'06_TASK_PACKS/active'; jp=a/f'{tid}.json'; mp=a/f'{tid}.md'
if jp.exists() or mp.exists(): raise SystemExit('task exists')
d={'schema_version':'1.0','task_id':tid,'title':title,'status':'DRAFT','worker_role':'<define>','code_repository':s['code_repository'],'exact_base_sha':s['pinned_main_sha'],'library_repository':'feridunfc/TBDY-Engineering-Library','library_read_paths':['00_CONSTITUTION/','04_ARCHITECTURE/','05_ROADMAP/'],'library_write_paths':[f'90_HANDOFFS/inbox/{tid}/'],'can_modify_code':False,'allowed_code_paths':[],'forbidden_code_paths':['**/*'],'live_etabs':False,'assumptions':[],'required_outputs':['handoff.json','report.md'],'requested_report_name':'<define>'}
jp.write_text(json.dumps(d,indent=2)+'\n'); mp.write_text(f'# {tid} — {title}\n\n## Mission\n\n## In scope\n\n## Out of scope\n\n## Acceptance gates\n\n## Required handoff\n')
print(jp.relative_to(ROOT)); print(mp.relative_to(ROOT))
