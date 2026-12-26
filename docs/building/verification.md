[Cy documentation](../README.md) · [Design draft](../../README.md)

# Verified builds

A caller can reason from an interface before its body is available. A fully verified build also needs evidence that the selected implementation satisfies that interface.

For [`max.hy` and `max.cy`](../language/headers.md), the implementation must establish all four postconditions. If the algorithm changes, callers can keep their proofs as long as the same guarantees hold. The replacement still needs evidence that it meets the contract.

The verification report should identify [assumptions about native operations](../verification/trust.md).

## Open questions

How should evidence be associated with a particular source revision, toolchain and target? How should the build report unchecked dependencies?
