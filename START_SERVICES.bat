@echo off
title Smart Study Hub - Starting Services
color 0A

echo ========================================
echo   Smart Study Hub + AI Backend
echo ========================================
echo.

echo [1/4] Starting Ollama...
start "Ollama" cmd /k "ollama serve"
timeout /t 3 /nobreak >nul

echo [2/4] Starting Backend Server...
start "Backend API" cmd /k "cd /d %~dp0ai-hackathon-agent\backend && python -m app.main"
timeout /t 3 /nobreak >nul

echo [3/4] Starting Frontend...
start "Frontend" cmd /k "cd /d %~dp0smart-study-hub\frontend && npm run dev"
timeout /t 3 /nobreak >nul

echo [4/4] Opening browser...
timeout /t 8 /nobreak >nul
start http://localhost:3000

echo.
echo ========================================
echo   All Services Started!
echo ========================================
echo.
echo   Ollama:    http://localhost:11434
echo   Backend:   http://localhost:8000
echo   Frontend:  http://localhost:3000
echo   API Docs:  http://localhost:8000/docs
echo.
echo Close this window to keep services running
echo.
pause
