[Cy documentation](../README.md) · [Design draft](../../README.md)

# Functions and return values

Calls to functions, methods and constructors pass arguments in parameter order. The current draft leaves named arguments for later.

An expression body defines the result with `:=`.

```cy
let identity(x: i32) -> i32 := x
```

A statement body uses a colon and an indented block.

```cy
let identity(x: i32) -> i32:
    return x
```

Every value-returning function or method declares `-> T`. Omitting the result type means `-> void`, even if the body contains a value. Cy never infers the result type from the body. [Constructors](classes.md) use the class name and have no return type.

The C++ translation marks value-returning functions and methods `[[nodiscard]]` by default so that a compiler can warn about ignored results. Constructors and `void` functions receive no such attribute.

| Cy method | C++ declaration |
| --- | --- |
| `let read() -> i32` | `[[nodiscard]] auto fn_read() const noexcept -> std::int32_t;` |
| `let update(next: i32) mutable` | `auto fn_update(std::int32_t arg_next) noexcept -> void;` |

See [executable equations](../verification/equations.md) for the obligations attached to an expression body.

## Open questions

How should overloads and default arguments interact?
