@echo off
cd /d "%~dp0.."
python -m biblioteca.service.service_runner
if %errorlevel% neq 0 (
    echo Error starting BIBLIOTECA service
    pause
    exit /b 1
)
