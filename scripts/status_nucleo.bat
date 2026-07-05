@echo off
cd /d "%~dp0.."
python -m nucleo.interfaces.cli status
pause
