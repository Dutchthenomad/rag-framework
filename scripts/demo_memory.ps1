param(
  [string]$UserId = "verification_test",
  [string]$Message = "remember that user prefers detailed technical analysis"
)

Write-Host "Adding memory to mem0..." -ForegroundColor Cyan
$addBody = @{ message = $Message; user_id = $UserId } | ConvertTo-Json -Depth 5
try {
  $addResp = Invoke-WebRequest -Method Post -ContentType 'application/json' -Uri 'http://localhost:8000/add' -Body $addBody
  Write-Host "Add Status:" $addResp.StatusCode
  if ($addResp.Content) { $addResp.Content | Out-String | Write-Host }
} catch {
  Write-Host "Add Error:" $_.Exception.Message -ForegroundColor Red
}

Start-Sleep -Seconds 1

Write-Host "Reading memories for user_id=$UserId..." -ForegroundColor Cyan
try {
  $getResp = Invoke-RestMethod -Method Get -Uri ("http://localhost:8000/memories?user_id={0}" -f $UserId)
  $getResp | ConvertTo-Json -Depth 10 | Out-String | Write-Host
} catch {
  Write-Host "Get Error:" $_.Exception.Message -ForegroundColor Red
}

