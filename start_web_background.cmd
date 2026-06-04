@echo off
setlocal
cd /d "%~dp0"
if exist "web\server_stdout_live.log" del /f /q "web\server_stdout_live.log" >nul 2>nul
if exist "web\server_stderr_live.log" del /f /q "web\server_stderr_live.log" >nul 2>nul
start "" /B cmd /c "python .\web\server.py --root . --host localhost --port 8000 --feedback-file triage_feedback_server.json 1> web\server_stdout_live.log 2> web\server_stderr_live.log"
