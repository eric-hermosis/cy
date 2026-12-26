[Cy documentation](../README.md) · [Design draft](../../README.md)

# Branches and loops

An `if` introduces a conditional block. In [maximum](../guide/first-function.md), returning early leaves the second return to handle `a <= b`.

```cy
let maximum(a: i32, b: i32) -> i32:
    if a > b:
        return a

    return b
```

A `while` loop can attach `invariant` and `decreases` clauses between its condition and the colon that starts its body. The [sum example](../verification/loops.md) shows how those clauses justify the result and termination.

## Open questions

Which other branch and loop forms should Cy support? How would early exits affect loop proofs?
