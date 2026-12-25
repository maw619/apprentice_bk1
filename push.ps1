# Stage everything, commit with a message you type, and push to GitHub.
# Usage (from PowerShell):  .\push.ps1
Set-Location $PSScriptRoot

$msg = Read-Host "Commit message"
if ([string]::IsNullOrWhiteSpace($msg)) {
    Write-Host "Aborted: commit message can't be empty."
    exit 1
}

git add .
git commit -m "$msg"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

git push -u origin main
