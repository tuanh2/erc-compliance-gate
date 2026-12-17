# Verification & Testing Record

## 1. Environment & Tooling
- Python: `3.12.0`
- GenLayer CLI: `0.40.3`
- GenVM Linter: `0.11.0`
- Pytest: `9.1.1`
- Runner: `v0.2.16` (`1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6`)
- Network: `StudioNet` (Chain ID `61999`)

## 2. Static & Semantic Lint
```powershell
$env:PYTHONUTF8=1
genvm-lint check contracts/ERCComplianceGate.py
```
Result: `✓ Lint passed (3 checks)` and `✓ Validation passed` (`6` methods: `4 view`, `2 write`).

## 3. Automated Direct Mode Tests
```powershell
pytest tests -v
```
Result: `26 passed in 0.10s` (0 failed, 0 skipped), including:
- `test_violation_after_char_6000_is_not_truncated`: verifies a >6,000-character target with a breaking violation after char 6,000 is evaluated in full (`full_coverage_verified == True`) and classified `NON_COMPLIANT` (`is_erc_compliant() == False`).
- `test_exceeding_max_prompt_chars_fails_closed`: verifies documents exceeding `max_prompt_chars` (`50,000`) fail closed to `ANALYSIS_LIMIT_EXCEEDED` with `full_coverage_verified == False` and `is_erc_compliant() == False`.
- `test_positive_result_safety_gate_blocks_partial_coverage_consensus`: verifies `full_coverage_verified == False` blocks `COMPLIANT`.

## 4. StudioNet Deployment & Live Readback (Current Release)
- **Contract Address:** `0xDfa2a127B57885afaa38a39a27ef3793eF494522`
- **Deployer Address:** `0x6A6916cFe543A8eCA9fC62981C407d4eB997D775`
- **Deploy Tx Hash:** `0x87c58ef55becdcfd23c654093c3aa116892cfa133260796c36aa91939cf69424`
- **Consensus Status:** `ACCEPTED`
- **Superseded Deployment:** `0xaB421e94C4fB4a08C8287B1ff32431a4992386E7` (prior version with 6,000-char truncation)

### Live Verification: Target Violation After Character 6000
- **ERC Spec:** `https://raw.githubusercontent.com/ethereum/ERCs/8358b94b5ed4009473cb4c3040d9bba60e7bb786/ERCS/erc-20.md` (5,601 chars, SHA-256 `50d0bdc535ed8987ac5c124cb5f9c39606806c97e909aae66ef4b747dd9c93dd`)
- **Target Sample:** `https://raw.githubusercontent.com/tuanh2/erc-compliance-gate/ecdba0360a5756c717130cf6abcd20f1a2ac7e76/samples/erc20_violation_after_6000.sol` (7,569 chars, interface violation starts at char 7,147, SHA-256 `f9a7bd3139328e5a82cdc25d6de13ba9ce026d8b8549b1dea77850367a34fe32`)
- **Consensus Status:** `ACCEPTED` (`AGREE` quorum)
- **Live Readback (`get_attestation`):**
  - `verdict`: `NON_COMPLIANT`
  - `erc_digest_verified`: `true`
  - `target_digest_verified`: `true`
  - `full_coverage_verified`: `true`
  - `reason`: `Missing required transferFrom, approve, allowance, Transfer/Approval events, and transfer lacks required bool return; core ERC-20 interface is incomplete.`
- **Live Readback (`is_erc_compliant`):** `false`
