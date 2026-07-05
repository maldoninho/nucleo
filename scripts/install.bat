@echo off
cd /d "%~dp0.."
pip install -e .
if %errorlevel% neq 0 (
    echo Error installing BIBLIOTECA
    pause
    exit /b 1
)
python -m biblioteca.interfaces.cli init
echo BIBLIOTECA installed and initialized.
pause
