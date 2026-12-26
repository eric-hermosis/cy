[Cy documentation](../README.md) · [Design draft](../../README.md)

# Templates

Write template parameters in square brackets on the line before a function, [record](records.md) or [class](classes.md) declaration. The brackets introduce the parameters without a separate keyword.

```cy
[type T, constant N: u64]
let constant sum() -> T
```

`T` can be a primitive, record or class. The body determines which operations it must support. `N` is a compile-time value of type `u64`.

Pass arguments in brackets. `sum[u32, 100]()` uses a `u32` accumulator to add 1 through 100 and returns 5050. See [the complete loop](../verification/loops.md). A [record](records.md) can also take a type parameter.

## Open questions

How should a declaration express required operations on `T`? Which obligations are checked at instantiation?
