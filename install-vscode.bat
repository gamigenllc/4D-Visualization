@echo off
REM ===================================================================
REM  install-vscode.bat
REM  Installs Visual Studio Code on Windows using winget, the package
REM  manager that already ships with Windows 10 and 11.
REM
REM  How to run it:
REM    - double-click this file in File Explorer, OR
REM    - type   install-vscode.bat   in cmd while in this folder.
REM ===================================================================

echo.
echo Checking for winget (Windows' built-in package manager)...

REM "where" succeeds only if the winget command exists on this PC.
where winget >nul 2>nul
if errorlevel 1 (
    echo.
    echo winget was NOT found on this PC.
    echo Fix: open the Microsoft Store, search for "App Installer",
    echo      install or update it, then run this script again.
    echo.
    pause
    exit /b 1
)

echo winget found. Installing Visual Studio Code...
echo.

REM --id   = exact package identifier
REM -e     = exact match (don't guess at similar names)
winget install --id Microsoft.VisualStudioCode -e --source winget

if errorlevel 1 (
    echo.
    echo Installation did not finish cleanly. Scroll up to read why.
    echo If it says VS Code is already installed, you are fine.
    echo.
    pause
    exit /b 1
)

echo.
echo ===================================================================
echo  Done! Visual Studio Code is installed.
echo  Close this window, then open "Visual Studio Code" from the Start
echo  menu. To open this project in it: File -^> Open Folder.
echo ===================================================================
echo.
pause
