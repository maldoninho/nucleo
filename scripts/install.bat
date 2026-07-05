@echo off
cd /d "%~dp0.."
pip install -e .
if %errorlevel% neq 0 (
    echo Error installing NUCLEO
    pause
    exit /b 1
)
python -m nucleo.interfaces.cli init
echo NUCLEO installed and initialized.
pause
