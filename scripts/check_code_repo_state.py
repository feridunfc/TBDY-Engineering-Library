#!/usr/bin/env python3
from pathlib import Path
import json,os,sys,urllib.request,urllib.error
ROOT=Path(__file__).resolve().parents[1]
s=json.loads((ROOT/'config/code_repo_state.json').read_text())
repo=s['code_repository']; branch=s['default_branch']; expected=s['pinned_main_sha']
req=urllib.request.Request(f'https://api.github.com/repos/{repo}/branches/{branch}',headers={'Accept':'application/vnd.github+json','User-Agent':'TBDY-Engineering-Library',**({'Authorization':f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get('GITHUB_TOKEN') else {})})
try:
    with urllib.request.urlopen(req,timeout=15) as r: actual=json.load(r)['commit']['sha']
except Exception as e:
    print(f'BLOCKED: cannot query GitHub: {e}',file=sys.stderr); raise SystemExit(2)
print(f'CODE_REPO={repo}\nBRANCH={branch}\nPINNED={expected}\nACTUAL={actual}')
if actual!=expected:
    print('STALE: refresh config/code_repo_state.json before launching a worker.',file=sys.stderr); raise SystemExit(3)
print('OK: pinned code-repo main is current.')
