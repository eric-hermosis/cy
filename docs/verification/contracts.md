[Cy documentation](../README.md) · [Design draft](../../README.md)

# Contracts and proof obligations

The planned verifier generates proof obligations from executable equations or statements and checks them in [Lean](https://lean-lang.org/).

| Clause | Who must establish it? |
| --- | --- |
| `requires` | The caller, before the call |
| `ensures` | The implementation, on every return |
| `invariant` | The loop, on entry and after each iteration |
| `decreases` | The loop must show a measure decreases in a well-founded order to prove termination |

In a postcondition a bare function name denotes the current result. A call with arguments denotes a mathematical value. For example, the [maximum header](../language/headers.md) uses `maximum(a, b) == maximum(b, a)` to express symmetry.

A caller may use a contract before the implementation is complete. See [verified builds](../building/verification.md) for the additional evidence needed to verify the program as a whole.
