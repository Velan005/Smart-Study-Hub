@echo off
echo ========================================
echo   Starting Backend Only
echo ========================================
echo.

REM Check Ollama
echo [1/2] Checking Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo   ^! Ollama not running. Please start Ollama first:
    echo   ^> ollama serve
    pause
    exit /b 1
)
echo   ✓ Ollama is running

REM Start Backend
echo.
echo [2/2] Starting Backend...
cd /d %~dp0ai-hackathon-agent\backend
python -m app.main
