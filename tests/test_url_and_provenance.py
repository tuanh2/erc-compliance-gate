import hashlib
import json
import pytest
from tests.harness import gl_mock, MockAddress, MockU256, MockWebResponse
from contracts.ERCComplianceGate import ERCComplianceGate

ERC_COMMIT = "a" * 40
TARGET_COMMIT = "b" * 40
ERC_URL = f"https://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md"
TARGET_URL = f"https://raw.githubusercontent.com/acme/vault/{TARGET_COMMIT}/contracts/IVault.sol"

ERC_BYTES = b"# ERC-4626 Tokenized Vaults\nMUST implement deposit, mint, withdraw, redeem."
TARGET_BYTES = b"// SPDX-License-Identifier: MIT\ninterface IVault { function deposit(uint256 assets, address receiver) external returns (uint256); }"
ERC_DIGEST = hashlib.sha256(ERC_BYTES).hexdigest()
TARGET_DIGEST = hashlib.sha256(TARGET_BYTES).hexdigest()


@pytest.fixture
def gate():
    gl_mock.message.sender_address = MockAddress("0xaaaa111122223333444455556666777788889999")
    gl_mock.nondet.web.routes.clear()
    gl_mock.nondet.mock_response = None
    return ERCComplianceGate()


@pytest.mark.parametrize(
    "bad_erc_url,expected_err",
    [
        (f"http://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md", "INVALID_SOURCE_ORIGIN"),
        (f"https://raw.githubusercontent.com.attacker.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md", "INVALID_SOURCE_ORIGIN"),
        (f"https://raw.githubusercontent.com@attacker.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md", "INVALID_SOURCE_ORIGIN"),
        (f"https://raw.githubusercontent.com/ethereum@evil/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md", "UNSAFE_URL_CHARACTERS"),
        (f"https://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md?token=1", "UNSAFE_URL_CHARACTERS"),
        ("https://raw.githubusercontent.com/ethereum/ERCs/master/ERCS/erc-4626.md", "COMMIT_SHA_REQUIRED"),
        (f"https://raw.githubusercontent.com/evil/ERCs/{ERC_COMMIT}/ERCS/erc-4626.md", "UNTRUSTED_ERC_AUTHORITY"),
        (f"https://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-20.md", "ERC_PATH_MISMATCH"),
        (f"https://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/../secret", "INVALID_FILE_PATH"),
    ],
)
def test_rejects_unsafe_or_untrusted_erc_urls(gate, bad_erc_url, expected_err):
    with pytest.raises(Exception) as exc:
        gate.verify_erc_compliance(MockU256(4626), bad_erc_url, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert expected_err in str(exc.value)
    assert gate.get_total_attestations() == 0


def test_rejects_branch_ref_in_target_url(gate):
    branch_target = "https://raw.githubusercontent.com/acme/vault/main/contracts/IVault.sol"
    with pytest.raises(Exception) as exc:
        gate.verify_erc_compliance(MockU256(4626), ERC_URL, ERC_DIGEST, branch_target, TARGET_DIGEST)
    assert "COMMIT_SHA_REQUIRED" in str(exc.value)


def test_rejects_invalid_digest_format(gate):
    with pytest.raises(Exception) as exc:
        gate.verify_erc_compliance(MockU256(4626), ERC_URL, "not_a_sha256", TARGET_URL, TARGET_DIGEST)
    assert "INVALID_SHA256_DIGEST" in str(exc.value)


def test_fetched_bytes_digest_mismatch_blocks_compliance(gate):
    # Server returns different bytes than committed TARGET_DIGEST
    gl_mock.nondet.web.routes[ERC_URL] = MockWebResponse(200, ERC_BYTES)
    gl_mock.nondet.web.routes[TARGET_URL] = MockWebResponse(200, b"// tampered content")

    # Even if LLM were somehow set to COMPLIANT, it must not be trusted
    gl_mock.nondet.mock_response = json.dumps({"verdict": "COMPLIANT", "reason": "Looks good"})

    verdict = gate.verify_erc_compliance(MockU256(4626), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert verdict == "PROVENANCE_MISMATCH"
    assert gate.is_erc_compliant(MockU256(4626), TARGET_COMMIT, TARGET_DIGEST) is False

    rec = gate.get_attestation(MockU256(4626), TARGET_COMMIT, TARGET_DIGEST)
    assert rec["erc_digest_verified"] is True
    assert rec["target_digest_verified"] is False
    assert rec["verdict"] == "PROVENANCE_MISMATCH"
