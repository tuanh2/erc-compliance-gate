import hashlib
import json
import pytest
from tests.harness import gl_mock, MockAddress, MockU256, MockWebResponse
from contracts.ERCComplianceGate import ERCComplianceGate

ERC_COMMIT = "1" * 40
TARGET_COMMIT = "2" * 40
ERC_URL = f"https://raw.githubusercontent.com/ethereum/ERCs/{ERC_COMMIT}/ERCS/erc-20.md"
TARGET_URL = f"https://raw.githubusercontent.com/protocol/token/{TARGET_COMMIT}/IToken.sol"

ERC_BYTES = b"# ERC-20 Token Standard\nRequires transfer, approve, transferFrom, balanceOf, totalSupply."
TARGET_BYTES = b"interface IToken { function transfer(address to, uint256 amount) external returns (bool); }"
ERC_DIGEST = hashlib.sha256(ERC_BYTES).hexdigest()
TARGET_DIGEST = hashlib.sha256(TARGET_BYTES).hexdigest()


@pytest.fixture
def gate():
    gl_mock.message.sender_address = MockAddress("0xaaaa111122223333444455556666777788889999")
    gl_mock.nondet.web.routes.clear()
    gl_mock.nondet.web.routes[ERC_URL] = MockWebResponse(200, ERC_BYTES)
    gl_mock.nondet.web.routes[TARGET_URL] = MockWebResponse(200, TARGET_BYTES)
    return ERCComplianceGate()


def test_happy_path_compliant(gate):
    gl_mock.nondet.mock_response = json.dumps({
        "verdict": "COMPLIANT",
        "reason": "All ERC-20 methods, events, and invariants are present.",
    })

    verdict = gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert verdict == "COMPLIANT"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is True
    assert gate.get_total_attestations() == 1

    rec = gate.get_attestation(MockU256(20), TARGET_COMMIT, TARGET_DIGEST)
    assert rec["erc_number"] == 20
    assert rec["erc_digest_verified"] is True
    assert rec["target_digest_verified"] is True
    assert rec["revoked"] is False


def test_partial_and_non_compliant_not_accepted_by_gate(gate):
    gl_mock.nondet.mock_response = json.dumps({
        "verdict": "PARTIAL_COMPLIANT",
        "reason": "Missing Transfer event specification.",
    })

    verdict = gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert verdict == "PARTIAL_COMPLIANT"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is False

    # Finalized verdicts cannot be overwritten
    with pytest.raises(Exception) as exc:
        gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert "ATTESTATION_ALREADY_FINALIZED" in str(exc.value)


def test_source_unavailable_allows_safe_retry(gate):
    gl_mock.nondet.web.routes[TARGET_URL] = MockWebResponse(429, b"Rate limited")

    verdict = gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert verdict == "SOURCE_UNAVAILABLE"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is False

    # Retry succeeds once source recovers
    gl_mock.nondet.web.routes[TARGET_URL] = MockWebResponse(200, TARGET_BYTES)
    gl_mock.nondet.mock_response = json.dumps({
        "verdict": "COMPLIANT",
        "reason": "Verified after retry.",
    })
    verdict_retry = gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST)
    assert verdict_retry == "COMPLIANT"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is True
    assert gate.get_total_attestations() == 1


def test_ambiguous_allows_safe_retry(gate):
    gl_mock.nondet.mock_response = json.dumps({
        "verdict": "AMBIGUOUS",
        "reason": "Inconclusive specification.",
    })
    assert gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST) == "AMBIGUOUS"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is False

    gl_mock.nondet.mock_response = json.dumps({
        "verdict": "NON_COMPLIANT",
        "reason": "Confirmed missing required function.",
    })
    assert gate.verify_erc_compliance(MockU256(20), ERC_URL, ERC_DIGEST, TARGET_URL, TARGET_DIGEST) == "NON_COMPLIANT"
    assert gate.is_erc_compliant(MockU256(20), TARGET_COMMIT, TARGET_DIGEST) is False
