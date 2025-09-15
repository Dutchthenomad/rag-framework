param(
  [string]$Task = "create a file called demo.txt with current timestamp and system info",
  [string]$UserId = "demo"
)

Write-Host "Running orchestration via LangGraph..." -ForegroundColor Cyan
$body = @{ task = $Task; user_id = $UserId } | ConvertTo-Json -Depth 5
try {
  $resp = Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body $body
  $resp | ConvertTo-Json -Depth 10 | Out-String | Write-Host
} catch {
  Write-Host "Orchestration Error:" $_.Exception.Message -ForegroundColor Red
}

Write-Host "\nListing GPTme workspace for created files..." -ForegroundColor Cyan
Get-ChildItem -Force 'GPTme/workspace' | Select-Object Name,Length,LastWriteTime | Format-Table -AutoSize

