param(
  [string]$Task = "create a file called demo.txt with current timestamp and system info",
  [string]$UserId = "demo"
)

Write-Host "RAG Pilot – Guided Walkthrough" -ForegroundColor Cyan
Write-Host "This will check health, run a tool demo, and test memory." -ForegroundColor DarkCyan

# Resolve repo root (parent of scripts folder)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Split-Path -Parent $ScriptDir
Set-Location $RepoRoot

Write-Host "\n[1/4] Checking service health..." -ForegroundColor Cyan
& "$ScriptDir/health_check.ps1"

Write-Host "\n[2/4] Running orchestration demo (file creation)..." -ForegroundColor Cyan
& "$ScriptDir/demo_orchestrate.ps1" -Task $Task -UserId $UserId

Write-Host "\nLooking for files in GPTme/workspace:" -ForegroundColor DarkCyan
Get-ChildItem -Force "$RepoRoot/GPTme/workspace" | Select-Object Name,Length,LastWriteTime | Format-Table -AutoSize

Write-Host "\n[3/4] Saving and retrieving a memory..." -ForegroundColor Cyan
& "$ScriptDir/demo_memory.ps1" -UserId "verification_test" -Message "remember that user prefers detailed technical analysis"

Write-Host "\n[4/4] Finished. If you saw a new file and a memory returned, the demo worked!" -ForegroundColor Green
Write-Host "Share a screenshot of this window in the team channel with any notes." -ForegroundColor Yellow

