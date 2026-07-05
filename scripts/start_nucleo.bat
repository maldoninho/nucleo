@echo off
cd /d "%~dp0.."
python -m nucleo.service.service_runner
if %errorlevel% neq 0 (
    echo Error starting NUCLEO service
    pause
    exit /b 1
)
