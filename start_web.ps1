param(
  [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$url = "http://localhost:$Port/web/"
Write-Host "Avvio server locale su $url (CTRL+C per fermare)" -ForegroundColor Cyan

try {
    Start-Process $url
} catch {
    Write-Host "Avviso: non ho potuto aprire automaticamente il browser: $($_.Exception.Message)" -ForegroundColor Yellow
}

python .\web\server.py --root $PSScriptRoot --host localhost --port $Port --feedback-file triage_feedback_server.json
