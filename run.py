from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"


def run_command(command: list[str]) -> int:
    return subprocess.call(command, cwd=SCRIPTS)


def main() -> int:
    parser = argparse.ArgumentParser(description="Project launcher")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    preprocess = subparsers.add_parser("preprocess", help="Build a processed .pt dataset")
    preprocess.add_argument("--parameters", required=True, help="Path to a YAML config file")

    train = subparsers.add_parser("train", help="Train the model")
    train.add_argument("--parameters", required=True, help="Path to a YAML config file")

    test = subparsers.add_parser("test", help="Evaluate a trained trial")
    test.add_argument("--trial-dir", required=True, help="Path to a trial directory inside results/")

    args = parser.parse_args()

    if args.cmd == "preprocess":
        params = str((ROOT / args.parameters).resolve()) if not Path(args.parameters).is_absolute() else args.parameters
        return run_command([sys.executable, "preprocess.py", "--parameters", params])
    if args.cmd == "train":
        params = str((ROOT / args.parameters).resolve()) if not Path(args.parameters).is_absolute() else args.parameters
        return run_command([sys.executable, "train.py", "--parameters", params])
    if args.cmd == "test":
        trial_dir = str((ROOT / args.trial_dir).resolve()) if not Path(args.trial_dir).is_absolute() else args.trial_dir
        return run_command([sys.executable, "test.py", "--trial-dir", trial_dir])

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
