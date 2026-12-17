// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title SampleERC20ViolationAfter6000
 * @notice Test fixture for ERCComplianceGate: the first 6000+ characters contain
 * standard ERC-20 documentation and compliant-looking metadata, while the actual
 * breaking non-compliance clause appears after character 6000.
 *
 * Padding section (standard ERC-20 overview and normative checklist):
 * - name() returns the name of the token (optional)
 * - symbol() returns the symbol of the token (optional)
 * - decimals() returns the number of decimals the token uses (optional)
 * - totalSupply() returns the total token supply
 * - balanceOf(address _owner) returns the account balance of another account
 * - transfer(address _to, uint256 _value) transfers tokens and MUST fire Transfer event
 * - transferFrom(address _from, address _to, uint256 _value) transfers tokens on behalf of _from
 * - approve(address _spender, uint256 _value) allows _spender to withdraw multiple times
 * - allowance(address _owner, address _spender) returns remaining amount allowed
 * - event Transfer(address indexed _from, address indexed _to, uint256 _value)
 * - event Approval(address indexed _owner, address indexed _spender, uint256 _value)
 *
 * Extended architectural notes (repeated documentation block to exceed 6000 characters):
 * Note 01: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 02: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 03: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 04: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 05: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 06: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 07: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 08: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 09: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 10: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 11: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 12: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 13: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 14: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 15: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 16: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 17: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 18: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 19: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 20: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 21: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 22: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 23: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 24: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 25: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 26: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 27: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 28: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 29: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 30: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 31: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 32: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 33: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 34: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 35: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 36: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 37: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 38: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 39: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 40: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 41: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 42: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 43: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 44: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 45: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 46: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 47: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 48: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 49: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 50: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 51: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 52: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 53: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 54: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 55: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 56: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 57: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 58: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 59: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 60: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 61: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 62: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 63: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 64: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 65: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 66: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 67: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 68: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 69: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 * Note 70: Token accounting relies on standard 18-decimal fixed-point arithmetic.
 */
interface ISampleERC20ViolationAfter6000 {
    // COMPLIANCE-BREAKING SECTION (located after character 6000):
    // 1. transfer() omits the required bool return value.
    // 2. transferFrom() and approve() are intentionally omitted.
    // 3. Transfer and Approval events are intentionally omitted.
    function totalSupply() external view returns (uint256);
    function transfer(address to, uint256 value) external;
}
