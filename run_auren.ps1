# AUREN Enterprise Intelligence Platform PowerShell Launcher
Write-Host "===============================================================" -ForegroundColor Cyan
Write-Host "           AUREN Enterprise Intelligence Platform" -ForegroundColor Cyan
Write-Host "===============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting AUREN containers in WSL..." -ForegroundColor Yellow

wsl -d nod-8111614246bc bash -c "cd '/mnt/c/Users/HomePC/Auren V2/AUREN' && docker compose up -d"

Write-Host ""
Write-Host "Checking service status..." -ForegroundColor Yellow
wsl -d nod-8111614246bc bash -c "docker ps --filter 'name=AUREN'"

Write-Host ""
Write-Host "===============================================================" -ForegroundColor Green
Write-Host "AUREN is LIVE and running!" -ForegroundColor Green
Write-Host "Web Application: http://localhost" -ForegroundColor Green
Write-Host "API Backend:     http://localhost:8088" -ForegroundColor Green
Write-Host ""
Write-Host "Credentials:" -ForegroundColor White
Write-Host "Use the credentials provisioned in your deployment secret manager." -ForegroundColor White
Write-Host "Do not store default passwords in this launcher or source control." -ForegroundColor White
Write-Host "===============================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Opening browser to http://localhost/login ..." -ForegroundColor Cyan
Start-Process "http://localhost/login"
