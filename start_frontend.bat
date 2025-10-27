@echo off
echo Starting PSL Data Hub Frontend...
echo.

cd frontend

REM Check if node_modules exists
if not exist "node_modules\" (
    echo Installing dependencies...
    npm install
    echo.
)

REM Start development server
echo Starting React development server on http://localhost:3000
echo Press Ctrl+C to stop the server
echo.
npm run dev
