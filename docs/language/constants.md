[Cy documentation](../README.md) · [Design draft](../../README.md)

# Constant evaluation

A `let constant` function may run at compile time or runtime. A `let constant` binding requires a compile-time initializer. Given the [header definition of maximum](../guide/first-function.md), both bindings below hold 20.

```cy
let upper = maximum(10, 20)
let constant limit = maximum(10, 20)
```

Only `limit` requires compile-time evaluation. Both bindings are read-only.

## Open questions

Which operations are permitted during constant evaluation? How should failures point back to the initializer?
