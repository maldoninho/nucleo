# WINDOWS STARTUP

## Automatic Start

BIBLIOTECA can start automatically when Windows starts.

### Method 1: Task Scheduler

Run:
```batch
scripts\install_windows_startup_task.bat
```

This creates a scheduled task "BIBLIOTECA" that runs at user logon with a 30-second delay.

### Method 2: Manual

Create a shortcut to `scripts/start_biblioteca.bat` in:
```
%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
```

## Remove

```batch
scripts\remove_windows_startup_task.bat
```

## Scripts

| Script | Purpose |
|--------|---------|
| start_biblioteca.bat | Start the service |
| stop_biblioteca.bat | Stop the service |
| status_biblioteca.bat | Check status |
| install_windows_startup_task.bat | Register startup task |
| remove_windows_startup_task.bat | Remove startup task |
