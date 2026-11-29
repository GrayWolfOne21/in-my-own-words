#!/usr/bin/env python3
"""The Signature. Run the checker on a draft and seal its Receipt.

Without --name, prints the Receipt marked UNSIGNED. With --name, and
only when the Receipt verdict is PASS, seals it: signed line with the
name and today's date. A failing draft cannot be signed.
"""
import argparse
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--name", default="")
    p.add_argument("--allow", default="")
    p.add_argument("--platform", default="")
    p.add_argument("--max-chars", type=int, default=0)
    args = p.parse_args()

    cmd = [sys.executable, str(HERE / "check.py"), args.file]
    if args.allow:
        cmd += ["--allow", args.allow]
    if args.platform:
        cmd += ["--platform", args.platform]
    if args.max_chars:
        cmd += ["--max-chars", str(args.max_chars)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout, end="")
    passed = r.returncode == 0
    if not args.name:
        print("status: UNSIGNED")
        return 0 if passed else 1
    if not passed:
        print("status: CANNOT SIGN, the Receipt says FAIL")
        return 1
    print(f"signed: {args.name} | {date.today().isoformat()}")
    print("status: SIGNED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
