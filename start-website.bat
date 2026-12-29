@echo off
cd /d "%~dp0"
set "PATH=%LOCALAPPDATA%\Programs\node-portable\node-v26.15.1-win-x64;%PATH%"
start "" /min cmd /c "timeout /t 6 >nul & start http://localhost:3000"
call npm run dev
pause