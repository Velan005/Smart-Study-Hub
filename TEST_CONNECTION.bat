@echo off
echo Testing Backend Connection...
echo.

curl -s http://localhost:8000/api/health
if %errorlevel% equ 0 (
    echo.
    echo ✓ Backend is running on port 8000
) else (
    echo.
    echo ✗ Backend is NOT running
    echo Start backend: cd ai-hackathon-agent\backend ^&^& python -m app.main
)

echo.
echo Testing Frontend Connection...
curl -s http://localhost:3000 >nul
if %errorlevel% equ 0 (
    echo ✓ Frontend is running on port 3000
) else (
    echo ✗ Frontend is NOT running
    echo Start frontend: cd smart-study-hub\frontend ^&^& npm run dev
)

echo.
pause
