"""
CLI utility for interacting with ERCComplianceGate via GenLayer CLI.
"""

import argparse
import subprocess
import sys
from typing import List


def run_cli(cmd: List[str]) -> str:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return res.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"[Error] Command failed ({e.returncode}):")
        print(e.stderr or e.stdout)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="ERCComplianceGate CLI")
    parser.add_argument("--contract", "-c", required=True, help="Deployed contract address (0x...)")
    sub = parser.add_subparsers(dest="action", required=True)

    sub.add_parser("overview", help="Get owner and total attestations")

    p_check = sub.add_parser("is-compliant", help="Check reusable compliance gate")
    p_check.add_argument("--erc", type=int, required=True)
    p_check.add_argument("--commit", required=True)
    p_check.add_argument("--digest", required=True)

    p_get = sub.add_parser("get-attestation", help="Get full attestation record")
    p_get.add_argument("--erc", type=int, required=True)
    p_get.add_argument("--commit", required=True)
    p_get.add_argument("--digest", required=True)

    p_ver = sub.add_parser("verify", help="Run verify_erc_compliance")
    p_ver.add_argument("--erc", type=int, required=True)
    p_ver.add_argument("--erc-url", required=True)
    p_ver.add_argument("--erc-digest", required=True)
    p_ver.add_argument("--target-url", required=True)
    p_ver.add_argument("--target-digest", required=True)

    p_rev = sub.add_parser("revoke", help="Revoke an attestation (owner or submitter)")
    p_rev.add_argument("--erc", type=int, required=True)
    p_rev.add_argument("--commit", required=True)
    p_rev.add_argument("--digest", required=True)

    args = parser.parse_args()

    if args.action == "overview":
        print("Owner:", run_cli(["genlayer", "call", args.contract, "get_owner"]))
        print("Total Attestations:", run_cli(["genlayer", "call", args.contract, "get_total_attestations"]))
    elif args.action == "is-compliant":
        print(run_cli(["genlayer", "call", args.contract, "is_erc_compliant", "--args", str(args.erc), args.commit, args.digest]))
    elif args.action == "get-attestation":
        print(run_cli(["genlayer", "call", args.contract, "get_attestation", "--args", str(args.erc), args.commit, args.digest]))
    elif args.action == "verify":
        print(run_cli([
            "genlayer", "write", args.contract, "verify_erc_compliance",
            "--args", str(args.erc), args.erc_url, args.erc_digest, args.target_url, args.target_digest,
        ]))
    elif args.action == "revoke":
        print(run_cli([
            "genlayer", "write", args.contract, "revoke_attestation",
            "--args", str(args.erc), args.commit, args.digest,
        ]))


if __name__ == "__main__":
    main()
