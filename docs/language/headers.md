[Cy documentation](../README.md) · [Design draft](../../README.md)

# Headers and implementations

A `.hy` header can publish a definition or describe a contract and leave the algorithm to a `.cy` file. The examples pair files by name.

## `max.hy`

```cy
let maximum(a: i32, b: i32) -> i32
    ensures maximum >= a
    ensures maximum >= b
    ensures maximum == a or maximum == b
    ensures maximum(a, b) == maximum(b, a)
```

The bare name `maximum` denotes the result of this call. The fourth clause compares mathematical function values. Swapping the arguments preserves the first three requirements, so the answer must be the same.

## `max.cy`

```cy
let maximum(a: i32, b: i32) -> i32:
    if a > b:
        return a

    return b
```

Callers can use the header guarantees while the body is still being written. Replacing the algorithm preserves those proofs if the guarantees still hold. A [verified build](../building/verification.md) also needs evidence for the selected implementation.

Compare a [published equation](../verification/equations.md) and the [C++ file pair](../cpp/translation.md).
