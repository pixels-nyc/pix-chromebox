#!/usr/bin/env python3
"""
sync-chromebox-desktop.py
Automatically generates and maintains XDG desktop entry files (.desktop) in
~/.local/share/applications/ for all chrome-box profiles so they appear in
desktop launchers (e.g. Mod+E / app-launcher-preview.py).
"""

import os
import sys
import json
import glob
from pathlib import Path

PROFILES_BASE_DIR = Path.home() / ".local/share/chrome-box/profiles"
DESKTOP_APPS_DIR = Path.home() / ".local/share/applications"
CHROME_BOX_BIN = Path.home() / "Projects/chrome-box/chrome-box"
NETVM_CHROME_BIN = Path.home() / "Projects/NetVM/bin/netvm-chrome.sh"

DESKTOP_TEMPLATE = """[Desktop Entry]
Version=1.0
Type=Application
Name=Chrome Box ({name})
Comment=Sandboxed Chromium Profile: {name}
Exec={exec_cmd}
Icon={icon}
Terminal=false
Categories=Network;WebBrowser;
Keywords=chrome;box;browser;profile;netvm;warp;{name};
StartupWMClass=google-chrome ({name})
X-ChromeBox-Profile={name}
"""

def sync_desktop_entries():
    DESKTOP_APPS_DIR.mkdir(parents=True, exist_ok=True)
    if not PROFILES_BASE_DIR.exists():
        print(f"Profiles base directory does not exist: {PROFILES_BASE_DIR}")
        return

    existing_profiles = set()
    for path in PROFILES_BASE_DIR.iterdir():
        if path.is_dir() and (path / "config.json").exists():
            existing_profiles.add(path.name)

    created_count = 0
    updated_count = 0

    for profile_name in sorted(existing_profiles):
        desktop_filename = f"chromebox-{profile_name}.desktop"
        desktop_file_path = DESKTOP_APPS_DIR / desktop_filename

        # Use netvm-chrome.sh if Warp / NetVM identity exists for this profile, else chrome-box launch
        warp_conf = Path(f"/etc/netvm/{profile_name}.conf")
        if warp_conf.exists() and NETVM_CHROME_BIN.exists():
            exec_cmd = f"{NETVM_CHROME_BIN} {profile_name}"
            exec_cmd_waypipe = f"{NETVM_CHROME_BIN} --waypipe {profile_name}"
            icon_name = "chromebox-warp"
        else:
            exec_cmd = f"{CHROME_BOX_BIN} launch {profile_name}"
            exec_cmd_waypipe = f"waypipe run -- {CHROME_BOX_BIN} launch {profile_name}"
            icon_name = "google-chrome"

        content = DESKTOP_TEMPLATE.format(name=profile_name, exec_cmd=exec_cmd, icon=icon_name)
        content_waypipe = DESKTOP_TEMPLATE.format(name=f"{profile_name} - Waypipe", exec_cmd=exec_cmd_waypipe, icon=icon_name)

        desktop_file_waypipe_path = DESKTOP_APPS_DIR / f"chromebox-{profile_name}-waypipe.desktop"

        if desktop_file_path.exists():
            try:
                current_content = desktop_file_path.read_text()
                if current_content != content:
                    desktop_file_path.write_text(content)
                    updated_count += 1
            except Exception as e:
                print(f"Error reading/updating {desktop_file_path}: {e}")
        else:
            try:
                desktop_file_path.write_text(content)
                created_count += 1
            except Exception as e:
                print(f"Error creating {desktop_file_path}: {e}")

        if desktop_file_waypipe_path.exists():
            try:
                current_content_wp = desktop_file_waypipe_path.read_text()
                if current_content_wp != content_waypipe:
                    desktop_file_waypipe_path.write_text(content_waypipe)
                    updated_count += 1
            except Exception as e:
                print(f"Error reading/updating {desktop_file_waypipe_path}: {e}")
        else:
            try:
                desktop_file_waypipe_path.write_text(content_waypipe)
                created_count += 1
            except Exception as e:
                print(f"Error creating {desktop_file_waypipe_path}: {e}")

    # Remove stale desktop entries for deleted profiles
    pruned_count = 0
    valid_desktop_names = {f"chromebox-{p}.desktop" for p in existing_profiles} | {f"chromebox-{p}-waypipe.desktop" for p in existing_profiles}
    for f in DESKTOP_APPS_DIR.glob("chromebox-*.desktop"):
        if f.name == "chromebox-app.desktop":
            continue
        if f.name not in valid_desktop_names:
            try:
                f.unlink()
                pruned_count += 1
            except Exception as e:
                print(f"Error deleting stale desktop file {f}: {e}")

    print(f"Sync complete: {created_count} created, {updated_count} updated, {pruned_count} stale removed.")

if __name__ == "__main__":
    sync_desktop_entries()
