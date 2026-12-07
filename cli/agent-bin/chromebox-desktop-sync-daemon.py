#!/usr/bin/env python3
"""
chromebox-desktop-sync-daemon.py
Background system daemon to watch ~/.local/share/chrome-box/profiles and /etc/netvm/
for profile changes, automatically syncing XDG desktop entries (.desktop files)
and updating the desktop database for Mod+E application launcher.
"""

import os
import sys
import time
import subprocess
from pathlib import Path

PROFILES_DIR = Path.home() / ".local/share/chrome-box/profiles"
NETVM_DIR = Path("/etc/netvm")
SYNC_SCRIPT = Path.home() / ".local/bin/sync-chromebox-desktop.py"

def run_sync():
    try:
        res = subprocess.run([sys.executable, str(SYNC_SCRIPT)], capture_output=True, text=True, check=True)
        if "created" in res.stdout or "updated" in res.stdout or "removed" in res.stdout:
            subprocess.run(["update-desktop-database", os.path.expanduser("~/.local/share/applications")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            # Propagate updated chromebox .desktop profiles across online Tailnet nodes
            fleet_script = Path.home() / ".local/bin/sync-syscontrol-fleet.sh"
            if fleet_script.exists():
                subprocess.Popen([str(fleet_script)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"[ChromeboxSyncDaemon] Sync error: {e}", file=sys.stderr)

def main():
    print("[ChromeboxSyncDaemon] Starting profile watcher...", flush=True)
    run_sync()
    
    last_state = ""
    while True:
        try:
            current_state_parts = []
            if PROFILES_DIR.exists():
                for p in sorted(PROFILES_DIR.iterdir()):
                    if p.is_dir() and (p / "config.json").exists():
                        current_state_parts.append(f"{p.name}:{p.stat().st_mtime}")
            
            if NETVM_DIR.exists():
                for c in sorted(NETVM_DIR.glob("*.conf")):
                    current_state_parts.append(f"{c.name}:{c.stat().st_mtime}")

            current_state = "|".join(current_state_parts)
            if current_state != last_state:
                if last_state != "":
                    print("[ChromeboxSyncDaemon] State change detected, running desktop sync...", flush=True)
                    run_sync()
                last_state = current_state

        except Exception as e:
            print(f"[ChromeboxSyncDaemon] Loop error: {e}", file=sys.stderr)
        
        time.sleep(3)

if __name__ == "__main__":
    main()
