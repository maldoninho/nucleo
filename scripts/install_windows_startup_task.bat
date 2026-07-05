@echo off
cd /d "%~dp0.."
python -c "from biblioteca.service.startup_windows import install_startup_task; install_startup_task()"
echo Windows startup task installed.
pause
