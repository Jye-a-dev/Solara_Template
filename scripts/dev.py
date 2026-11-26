"""Development runner that compiles Tailwind CSS v4 and launches Solara."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
CSS_INPUT = ROOT_DIR / "src" / "styles" / "global.css"
CSS_OUTPUT = ROOT_DIR / "public" / "assets" / "tailwind.css"
ENTRY_FILE = ROOT_DIR / "src" / "main.py"


def _npx_executable() -> str:
    npx_cmd = "npx.cmd" if os.name == "nt" else "npx"
    resolved = shutil.which(npx_cmd) or shutil.which("npx")
    if resolved is None:
        raise RuntimeError("Could not find npx in PATH. Please install Node.js 22+.")
    return resolved


def _ensure_tailwind_built(npx_bin: str) -> None:
    if CSS_OUTPUT.exists():
        return
    CSS_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            npx_bin,
            "@tailwindcss/cli",
            "-i",
            str(CSS_INPUT),
            "-o",
            str(CSS_OUTPUT),
        ],
        cwd=ROOT_DIR,
        check=True,
    )


def main() -> int:
    load_dotenv(ROOT_DIR / ".env")

    port = os.getenv("PORT", "5000")
    host = os.getenv("SOLARA_HOST", "0.0.0.0")
    npx_bin = _npx_executable()

    _ensure_tailwind_built(npx_bin)

    tailwind_watcher = subprocess.Popen(
        [
            npx_bin,
            "@tailwindcss/cli",
            "-i",
            str(CSS_INPUT),
            "-o",
            str(CSS_OUTPUT),
            "--watch",
        ],
        cwd=ROOT_DIR,
    )

    try:
        completed = subprocess.run(
            [
                "uv",
                "run",
                "solara",
                "run",
                str(ENTRY_FILE),
                "--port",
                port,
                "--host",
                host,
            ],
            cwd=ROOT_DIR,
        )
        return completed.returncode
    except KeyboardInterrupt:
        return 0
    finally:
        tailwind_watcher.terminate()
        try:
            tailwind_watcher.wait(timeout=5)
        except subprocess.TimeoutExpired:
            tailwind_watcher.kill()


if __name__ == "__main__":
    sys.exit(main())
