# ERCComplianceGate

An Intelligent Contract on **GenLayer** that verifies whether a protocol's commit-pinned interface or specification substantively satisfies the normative requirements of an official Ethereum ERC/EIP standard.

## 1. Deployed Contract (StudioNet)

| Field | Value |
| :--- | :--- |
| **Network** | `StudioNet` (Chain ID `61999`) |
| **Contract Address** | `0xaB421e94C4fB4a08C8287B1ff32431a4992386E7` |
| **Deployer Address** | `0x6A6916cFe543A8eCA9fC62981C407d4eB997D775` |
| **Deploy Tx Hash** | `0x0ab62a4540d1286731db2ef467197a1213f8fe36d2629d00a9e557e2676bc517` |
| **Consensus Status** | `ACCEPTED` |

## 2. Problem & Overview

Deterministic ABI checks only verify function signatures—they cannot verify semantic ERC invariants (e.g., ERC-4626 rounding rules, ERC-721 receiver hooks, or zero-address revert behavior). `ERCComplianceGate` bridges this gap by:

1. Enforcing strict `https://raw.githubusercontent.com/` origin validation and 40-char commit-SHA immutability for both the official `ethereum/ERCs` (or `ethereum/EIPs`) spec and the target protocol artifact.
2. Recomputing SHA-256 digests on the actual fetched bytes inside GenLayer validator execution and blocking any compliance verdict on digest mismatch.
3. Running validator consensus (`gl.eq_principle.prompt_comparative`) to classify compliance into `COMPLIANT`, `PARTIAL_COMPLIANT`, `NON_COMPLIANT`, or fail-closed `AMBIGUOUS` / `SOURCE_UNAVAILABLE` / `PROVENANCE_MISMATCH`.
4. Exposing a revocable, composable `is_erc_compliant(erc_number, target_commit, target_digest)` view gate for downstream registries and DeFi protocols.

## 3. Repository Structure

```text
.
├── contracts/
│   └── ERCComplianceGate.py
├── tests/
│   ├── harness.py
│   ├── test_url_and_provenance.py
│   ├── test_compliance_lifecycle.py
│   └── test_adversarial_and_revocation.py
├── scripts/
│   ├── deploy_guide.py
│   └── interact.py
├── docs/
│   ├── SPECIFICATION.md
│   ├── THREAT_MODEL.md
│   ├── ORIGINALITY.md
│   └── VERIFICATION.md
├── deployments/
│   └── studionet.json
├── .env.example
├── .gitignore
├── conftest.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 4. Local Verification & CLI Usage

```powershell
pip install -r requirements.txt
$env:PYTHONUTF8=1
genvm-lint check contracts/ERCComplianceGate.py
pytest tests -v
```

```powershell
$CONTRACT = "0xaB421e94C4fB4a08C8287B1ff32431a4992386E7"
python scripts/interact.py --contract $CONTRACT overview
```
