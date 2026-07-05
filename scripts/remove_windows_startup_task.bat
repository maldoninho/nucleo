@echo off
python -c "from biblioteca.service.startup_windows import remove_startup_task; remove_startup_task()"
echo Windows startup task removed.
pause
