param()

Write-Host "Checking service health..." -ForegroundColor Cyan

function Get-Health($name, $url) {
  try {
    $resp = Invoke-RestMethod -Method Get -Uri $url -TimeoutSec 5
    "OK  - {0}: {1} {2}" -f $name, $resp.status, $resp.version
  } catch {
    "ERR - {0}: $($_.Exception.Message)" -f $name
  }
}

Get-Health "mem0"       "http://localhost:8000/health"
Get-Health "langgraph"  "http://localhost:8080/health"
Get-Health "gptme"      "http://localhost:8090/health"

