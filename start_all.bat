@echo off
echo ========================================
echo   PSL Data Hub - Starting Application
echo ========================================
echo.

REM Start backend in a new window
echo Starting Backend Server...
start "PSL Backend" cmd /k "call start_backend.bat"

REM Wait a few seconds for backend to start
timeout /t 5 /nobreak >nul

REM Start frontend in a new window
echo Starting Frontend Server...
start "PSL Frontend" cmd /k "call start_frontend.bat"

echo.
echo ========================================
echo   Both servers are starting!
echo   Backend:  http://localhost:5000
echo   Frontend: http://localhost:3000
echo ========================================
echo.
echo Close this window or press any key to exit...
pause >nul
