[Cy documentation](../README.md) · [Design draft](../../README.md)

# Types and numeric values

The draft uses primitive types, plain records and classes. The following types appear in the examples.

| Type | Example use |
| --- | --- |
| `bool` | The `seen` flag in [Reading](mutation.md), with values `true` and `false` |
| `i32` | Signed 32-bit input and result of [square](../verification/equations.md) |
| `u8`, `u32` | Unsigned accumulators in [sum](../verification/loops.md) |
| `u64` | Compile-time bound in [templates](templates.md) |
| `f64` | Position and velocity components in [Projectile](classes.md), translated to C++ `double` |
| `void` | A function or method with no result |

Executable arithmetic uses machine types. Integer formulas in contracts use [mathematical integers](../verification/arithmetic.md).

## Open questions

Which other primitive types exist? How are unsuffixed literals typed?
