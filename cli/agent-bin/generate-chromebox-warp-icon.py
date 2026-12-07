#!/usr/bin/env python3
"""
generate-chromebox-warp-icon.py
Generates an SVG icon with a Cloudflare Warp security badge overlay for NetVM-enabled profiles.
"""

import os
import sys
from pathlib import Path

ICONS_DIR = Path.home() / ".local/share/icons/hicolor/scalable/apps"

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" version="1">
  <!-- Chromium Base Icon -->
  <circle style="opacity:0.2" cx="32" cy="33" r="28"/>
  <path style="fill:#6199f6" d="m8.7 16.504c-0.482 0.732-0.927 1.516-1.379 2.293a28 28 0 0 0 -3.32 13.203 28 28 0 0 0 28 28 28 28 0 0 0 0.43 -0.016l13.258-22.047c-1.062 1.73-5.487 3.945-7.375 5.035-6.042 3.488-13.715 1.234-17.203-4.809l-12.41-21.66z"/>
  <path style="fill:#396bd7" d="M 19.145,37.731 7.766,18.02 C 11.864,10.926 18.414,6.714 24.512,5.02 27.31,4.248 29.502,4.059 32,4 35.325,4 46.87,4.822 54.688,15.649 55.233,16.407 55.74,17.192 56.207,18 H 32 C 29.331,18.299 27.811,19.706 26.942,21.711 L 36.446,38.176 24.887,43.117"/>
  <path style="fill:#a2c2fa" d="M 43.375,40.281 32,59.984 C 32.075,59.986 32.149,59.992 32.223,59.992 32.61,59.986 32.997,59.971 33.383,59.949 33.607,59.939 33.831,59.937 34.055,59.922 34.937,59.857 35.816,59.75 36.688,59.601 36.745,59.592 36.802,59.58 36.802,59.57 50.241,57.212 59.998,45.587 60,32 59.987,27.081 58.679,22.253 56.207,18 L 32.032,18 C 32.001,18 36.476,19.996 38.364,21.086 43.188,23.872 43.692,33.821 43.703,37.848 L 44.512,38.317"/>
  <path style="opacity:0.2;fill:#ffffff" d="M 32 4 A 28 28 0 0 0 4 32 A 28 28 0 0 0 4.0352 32.5 A 28 28 0 0 1 32 5 A 28 28 0 0 1 59.982 32.252 A 28 28 0 0 0 60 32 A 28 28 0 0 0 32 4 z"/>
  <circle style="opacity:0.2" cx="32" cy="33" r="14"/>
  <circle style="fill:#ffffff" cx="32" cy="32" r="14"/>
  <circle style="fill:#4688f4" cx="32" cy="32" r="11"/>

  <!-- NetVM / Cloudflare WARP Shield Badge (Bottom Right) -->
  <g transform="translate(34, 34)">
    <!-- Shadow & Badge Background Circle -->
    <circle cx="15" cy="15" r="13" style="opacity:0.25" />
    <circle cx="15" cy="14" r="12.5" fill="#181825" stroke="#f5e0dc" stroke-width="1.2" />
    <circle cx="15" cy="14" r="11" fill="#11111b" />

    <!-- WARP Orange Cloud & Lock Badge -->
    <path fill="#f97316" d="M 12.5,8.5 C 10.1,8.5 8.2,10.2 7.7,12.4 6.1,12.9 5,14.4 5,16.1 5,18.3 6.8,20 9,20 H 20.5 C 22.4,20 24,18.4 24,16.5 24,14.7 22.6,13.1 20.8,13 20.4,10.4 18.2,8.5 15.5,8.5 14.5,8.5 13.4,8.8 12.5,8.5 Z" />
    <path fill="#ffffff" d="M 14,11.5 L 10.5,15.5 H 13.5 L 12.5,18.5 L 16,14.5 H 13 L 14,11.5 Z" />
  </g>
</svg>
"""

def generate_warp_icon():
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    target_path = ICONS_DIR / "chromebox-warp.svg"
    target_path.write_text(SVG_CONTENT)
    print(f"Generated NetVM WARP icon at {target_path}")

if __name__ == "__main__":
    generate_warp_icon()
