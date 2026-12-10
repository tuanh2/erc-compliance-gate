# Technical Specification: ERCComplianceGate

## 1. Proof Obligation

- **Claim:** Target interface/specification at `(target_url, target_commit, target_digest)` substantively satisfies the normative requirements of official `(erc_number, erc_url, erc_digest)`.
- **Falsifier:** Missing required function, event, or violated normative invariant (e.g., rounding direction, hook call, return semantics) in the fetched target document.
- **Epistemic Boundary:** Proves semantic alignment between the **fetched specification/interface text** and the **official ERC markdown** at pinned commits. Does NOT audit compiled EVM bytecode or runtime state outside the fetched file.

## 2. Public Methods & Access Control

| Method | Type | Caller | Description |
| :--- | :--- | :--- | :--- |
| `__init__` | Constructor | Deployer | Sets `owner = gl.message.sender_address`, bounds (`200000` bytes, `6000` chars). |
| `verify_erc_compliance` | Write | Anyone | Validates commit-pinned URLs, fetches bytes, verifies SHA-256 digests, runs `prompt_comparative` consensus, enforces positive-result safety gate. |
| `revoke_attestation` | Write | Owner / Submitter | Marks attestation `revoked = True`; immediately blocks `is_erc_compliant`. |
| `is_erc_compliant` | View | Anyone (Composable) | Returns `True` iff exists, not revoked, both digests verified, and `verdict == "COMPLIANT"`. |
| `get_attestation` | View | Anyone | Returns full attestation record for `(erc_number, target_commit, target_digest)`. |
| `get_total_attestations` | View | Anyone | Returns count of unique attestation keys. |
| `get_owner` | View | Anyone | Returns contract owner hex address. |

## 3. Consensus & Equivalence Principle

Uses `gl.eq_principle.prompt_comparative` with effect-aligned equivalence:
- **Consequential fields (must match exactly):** `verdict`, `erc_digest_verified`, `target_digest_verified`.
- **Diagnostic field (wording may vary):** `reason` (capped at 200 chars).
