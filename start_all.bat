@echo off
echo ========================================
echo   Starting Smart Study Hub + Backend
echo ========================================
echo.

REM Check if Ollama is running
echo [1/4] Checking Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo   ^! Ollama not running. Starting Ollama...
    start "Ollama" cmd /k "ollama serve"
    timeout /t 5 /nobreak >nul
) else (
    echo   ✓ Ollama is running
)

REM Start Backend
echo.
echo [2/4] Starting Backend (Port 8000)...
start "Backend" cmd /k "cd /d %~dp0ai-hackathon-agent\backend && python -m app.main"
timeout /t 3 /nobreak >nul

REM Start Frontend
echo.
echo [3/4] Starting Frontend (Port 3000)...
start "Frontend" cmd /k "cd /d %~dp0smart-study-hub\frontend && npm run dev"
timeout /t 3 /nobreak >nul

echo.
echo [4/4] Opening browser...
timeout /t 5 /nobreak >nul
start http://localhost:3000

echo.
echo ========================================
echo   ✓ All services started!
echo ========================================
echo.
echo   Frontend: http://localhost:3000
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo.
echo Press any key to stop all services...
pause >nul

REM Stop all services
taskkill /FI "WindowTitle eq Backend*" /T /F >nul 2>&1
taskkill /FI "WindowTitle eq Frontend*" /T /F >nul 2>&1
taskkill /FI "WindowTitle eq Ollama*" /T /F >nul 2>&1
echo Services stopped.
