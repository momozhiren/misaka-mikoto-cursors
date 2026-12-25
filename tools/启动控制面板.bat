@echo off
cd /d "%~dp0"
start "" python "%~dp0cursor-control-server.py"
timeout /t 1 /nobreak >nul
start "" "http://127.0.0.1:8765/"
