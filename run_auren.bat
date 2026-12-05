@echo off
title AUREN Enterprise Intelligence Platform Runner
echo ===============================================================
echo            AUREN Enterprise Intelligence Platform
echo ===============================================================
echo.
echo Starting AUREN containers in WSL...

wsl -d nod-8111614246bc bash -c "cd '/mnt/c/Users/HomePC/Auren V2/AUREN' && docker compose up -d"

echo.
echo Checking service status...
wsl -d nod-8111614246bc bash -c "docker ps --filter 'name=AUREN'"

echo.
echo ===============================================================
echo AUREN is LIVE and running!
echo Web Application: http://localhost
echo API Backend:     http://localhost:8088
echo.
echo Default Logins:
echo   Owner:       pramanbhogal13@gmail.com / AurenAdmin2026!
echo   Admin:       admin@auren.ai           / AurenAdmin2026!
echo   Architect:   architect@auren.ai       / AurenArchitect2026!
echo   Analyst:     analyst@auren.ai         / AurenAnalyst2026!
echo   Auditor:     auditor@auren.ai         / AurenAuditor2026!
echo ===============================================================
echo.
echo Opening browser to http://localhost/login ...
start http://localhost/login
pause
