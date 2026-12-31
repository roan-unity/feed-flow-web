"""Rebuild og.png from og-src/og-card.html with headless Chrome (macOS)."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                "--force-device-scale-factor=1", "--window-size=1200,630", f"--screenshot={ROOT / 'og.png'}",
                (ROOT / "og-src" / "og-card.html").as_uri()], check=True, stderr=subprocess.DEVNULL)
print(f"Created {ROOT / 'og.png'}")
