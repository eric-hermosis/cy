[Cy documentation](../README.md) · [Design draft](../../README.md)

# Bindings and local inference

`let` introduces a read-only binding. Cy infers local types statically. An explicit annotation can specify the type, as in the accumulator from [the sum example](../verification/loops.md).

```cy
let mutable total: T = 0
```

`mutable` permits reassignment, including updates such as `total += i`. A read-only binding can still refer to an object whose methods update explicitly mutable fields. See [Mutation](mutation.md).

A read-only binding can hold a runtime result. Use [`let constant`](constants.md) to require compile-time initialization.
