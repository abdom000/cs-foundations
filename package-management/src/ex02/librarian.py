#!/usr/bin/env python3
import sys, subprocess, shutil, os
from pathlib import Path

VENV_NAME = "ellswose"
HERE = Path(__file__).resolve().parent
ENV_PREFIX = Path(sys.prefix)
ENV_NAME = ENV_PREFIX.name
REQ_IN = HERE / "requirements.in"
REQ_TXT = HERE / "requirements.txt"
ARCHIVE_PATH = HERE / f"{ENV_NAME}.tar.gz"

def assert_correct_env():
    if ENV_NAME != VENV_NAME:
        raise RuntimeError(f"Wrong environment. Activate '{VENV_NAME}' first. Current: {sys.prefix}")

def write_requirements_in():
    REQ_IN.write_text("beautifulsoup4\npytest\n", encoding="utf-8")

def pip_run(args):
    return subprocess.run([sys.executable, "-m", "pip", *args], check=True, capture_output=True, text=True)

def install_from_requirements():
    pip_run(["install", "-U", "-r", str(REQ_IN)])

def freeze_and_save():
    out = pip_run(["freeze"]).stdout
    print(out.strip())
    REQ_TXT.write_text(out, encoding="utf-8")

def archive_env():
    if not ENV_PREFIX.exists():
        raise FileNotFoundError(f"Venv not found at {ENV_PREFIX}")
    if ARCHIVE_PATH.exists():
        ARCHIVE_PATH.unlink()
    shutil.make_archive((HERE / ENV_NAME).as_posix(), "gztar", ENV_PREFIX.parent.as_posix(), ENV_PREFIX.name)

def main():
    assert_correct_env()
    write_requirements_in()
    install_from_requirements()
    freeze_and_save()
    archive_env()

if __name__ == "__main__":
    main()
