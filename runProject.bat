@echo off
title YouTube Rando Launcher
color 0a

echo [1/3] Checking Dependencies...
:: Ensures all libraries are ready
python -m pip install -r requirements.txt --quiet

echo [2/3] Launching the Flask Backend...

:: Start the Flask Backend (Port 5000) in a new window using Waitress (WSGI)
start "Backend API" cmd /k "python -m waitress --listen=*:5000 backEnd.app1:app"

echo [3/3] Opening your App...
:: Give the server 3 seconds to fully wake up
timeout /t 3 /nobreak >nul

:: Open the browser to the Flask-served frontend
start "" "http://localhost:5000/"

echo.
echo ====================================================
echo   ALL SYSTEMS GO! 
echo   App: http://localhost:5000
echo ====================================================
pause