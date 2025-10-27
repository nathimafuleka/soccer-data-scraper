@echo off
echo ========================================
echo   Soccer Data - GitHub Deployment
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo Step 1: Initializing Git repository...
git init
if errorlevel 1 (
    echo Git repository already initialized or error occurred
)

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Initial commit: Soccer Data scraper app"

echo.
echo ========================================
echo   Repository initialized successfully!
echo ========================================
echo.
echo Next steps:
echo.
echo 1. Create a new repository on GitHub:
echo    https://github.com/new
echo.
echo 2. Run ONE of these commands (replace YOUR_USERNAME and YOUR_REPO):
echo.
echo    HTTPS:
echo    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo    SSH:
echo    git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Read DEPLOYMENT.md for hosting options (Render, Railway, Heroku)
echo.
pause
