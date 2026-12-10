"""
Pre-flight verification and deployment guide for ERCComplianceGate.
"""

import os
import subprocess
import sys
from pathlib import Path


def check_linter(contract_path: Path) -> bool:
    print(f"[*] Checking GenVM linter for {contract_path}...")
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    res = subprocess.run(["genvm-lint", "check", str(contract_path)], capture_output=True, text=True, env=env)
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        return False
    return True


def check_tests(root_dir: Path) -> bool:
    print("[*] Running Direct Mode pytest suite...")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root_dir)
    env["PYTHONUTF8"] = "1"
    res = subprocess.run([sys.executable, "-m", "pytest", "tests", "-v"], capture_output=True, text=True, env=env, cwd=str(root_dir))
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        return False
    return True


def main():
    root = Path(__file__).resolve().parent.parent
    contract_file = root / "contracts" / "ERCComplianceGate.py"
    if not contract_file.exists():
        print(f"[!] Missing contract: {contract_file}")
        sys.exit(1)

    if not (check_linter(contract_file) and check_tests(root)):
        print("[!] Pre-flight checks FAILED.")
        sys.exit(1)

    print("ALL PRE-FLIGHT CHECKS PASSED. READY FOR DEPLOYMENT.")
    print(f'Deploy command: genlayer deploy --contract "{contract_file}"')


if __name__ == "__main__":
    main()
