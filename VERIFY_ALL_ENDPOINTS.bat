@echo off
echo ========================================
echo   Testing All Backend Endpoints
echo ========================================
echo.

echo [1/5] Testing Root Endpoint...
curl -s http://localhost:8000/
echo.
echo.

echo [2/5] Testing Health Endpoint...
curl -s http://localhost:8000/api/health
echo.
echo.

echo [3/5] Testing Models Endpoint...
curl -s http://localhost:8000/api/models
echo.
echo.

echo [4/5] Testing Upload Endpoint...
echo test content > test.txt
curl -s -X POST -F "file=@test.txt" http://localhost:8000/api/upload
del test.txt
echo.
echo.

echo [5/5] Testing Chat Endpoint...
curl -s -X POST "http://localhost:8000/api/chat?question=Hello"
echo.
echo.

echo ========================================
echo   All Tests Complete
echo ========================================
pause
