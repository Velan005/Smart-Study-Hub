@echo off
echo ========================================
echo   Starting Frontend Only
echo ========================================
echo.

cd /d %~dp0smart-study-hub\frontend
npm run dev
