#!/usr/bin/env python3
"""
apk_installer.py — ApkInstaller (SudarshanTechLabs)   [UNVERIFIED — test on your device]

Installs an APK onto a connected device/emulator via adb (reinstall, keep data). Stdlib only.

Usage:
  python3 apk_installer.py app.apk [--device SERIAL]
  python3 apk_installer.py --about
"""
import sys
import argparse
import subprocess
from pathlib import Path

ABOUT = ("\n  ApkInstaller v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="ApkInstaller — adb install")
    ap.add_argument("apk")
    ap.add_argument("--device", default="")
    a = ap.parse_args()
    apk = Path(a.apk)
    if not apk.is_file():
        print(f"apk not found: {apk}"); sys.exit(1)
    # absolute path so a file name starting with "-" is never read as an adb option
    cmd = ["adb"] + (["-s", a.device] if a.device else []) + ["install", "-r", str(apk.resolve())]
    print(f"  installing {apk.name}…")
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError:
        print("  ✗ adb not found on PATH (install Android platform-tools)"); sys.exit(1)
    ok = r.returncode == 0 and "Success" in (r.stdout + r.stderr)
    print(("  ✓ installed" if ok else "  ✗ failed:\n  " + (r.stderr or r.stdout).strip()))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
