#!/usr/bin/env python3
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit('usage: python scripts/print_worker_packet.py TASK_ID')
tid=sys.argv[1]; m=json.loads((ROOT/'06_TASK_PACKS/active'/f'{tid}.json').read_text()); md=(ROOT/'06_TASK_PACKS/active'/f'{tid}.md').read_text()
print(f'TASK_ID: {tid}\nCODE_REPOSITORY: {m["code_repository"]}\nEXACT_BASE_SHA: {m["exact_base_sha"]}')
for label,key in [('READ_LIBRARY_PATHS','library_read_paths'),('WRITE_LIBRARY_PATHS','library_write_paths'),('ALLOWED_CODE_PATHS','allowed_code_paths'),('FORBIDDEN_CODE_PATHS','forbidden_code_paths')]:
    print(label+':'); [print('  - '+x) for x in m[key]]
print(f'LIVE_ETABS: {m["live_etabs"]}\n\n'+md)
