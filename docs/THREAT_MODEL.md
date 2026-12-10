# Threat Model: ERCComplianceGate

| Threat | Mitigation |
| :--- | :--- |
| **Untrusted / Spoofed Origin** | Strictly enforces `https://raw.githubusercontent.com/` prefix; rejects `@`, `?`, `#`, `..`, and non-40-hex commit SHAs. Official ERC URL must be `ethereum/ERCs` or `ethereum/EIPs` matching `ERCS/erc-{num}.md` or `EIPS/eip-{num}.md`. |
| **Digest / Content Tampering** | Validators recompute `sha256(fetched_bytes)` independently and compare against committed digests before invoking the LLM. |
| **Positive-Result Bypass** | Deterministic post-consensus gate overrides any `COMPLIANT`/`PARTIAL_COMPLIANT`/`NON_COMPLIANT` verdict to `PROVENANCE_MISMATCH` if either `erc_digest_verified` or `target_digest_verified` is not `True`. |
| **Prompt Injection** | Fetched documents are truncated to 6000 chars and isolated inside `<erc_spec>` and `<target_interface>` passive XML tags. |
| **Source Unavailability** | Non-200 HTTP responses, exceptions, empty bodies, or bodies `> 200000` bytes resolve to `SOURCE_UNAVAILABLE` (safe retry allowed), never a fabricated compliance verdict. |
| **Unauthorized Revocation** | `revoke_attestation` verifies `gl.message.sender_address` is `owner` or original `submitter`. |
