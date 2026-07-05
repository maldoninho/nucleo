import subprocess
import sys
from pathlib import Path


def install_startup_task():
    script = Path(__file__).resolve().parent.parent.parent / "scripts" / "start_nucleo.bat"
    if not script.exists():
        print(f"Script not found: {script}")
        return False

    cmd = [
        "schtasks", "/CREATE", "/SC", "ONLOGON",
        "/TN", "NUCLEO",
        "/TR", str(script),
        "/DELAY", "0000:30",
        "/F",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    return result.returncode == 0


def remove_startup_task():
    cmd = ["schtasks", "/DELETE", "/TN", "NUCLEO", "/F"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    return result.returncode == 0
