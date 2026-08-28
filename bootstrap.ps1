param([string]$Repo = "feridunfc/TBDY-Engineering-Library")
$ErrorActionPreference = "Stop"
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "git required" }
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw "GitHub CLI (gh) required" }
python scripts/validate_library.py
if (-not (Test-Path ".git")) { git init; git branch -M main }
git add .
if (git status --porcelain) { git commit -m "Genesis: TBDY Engineering Library governance system" }
gh repo view $Repo *> $null
if ($LASTEXITCODE -ne 0) { gh repo create $Repo --public --source . --remote origin --push }
else { try { git remote get-url origin *> $null } catch { git remote add origin "https://github.com/$Repo.git" }; git push -u origin main }
Write-Host "Ready: https://github.com/$Repo"
