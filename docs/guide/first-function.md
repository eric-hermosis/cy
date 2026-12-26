[Cy documentation](../README.md) · [Design draft](../../README.md)

# Reading a Cy function

```cy
let constant maximum(a: i32, b: i32) -> i32
    ensures maximum >= a
    ensures maximum >= b
    ensures maximum == a or maximum == b
:
    if a > b:
        return a

    return b
```

Read the first line from left to right. `let constant` makes the function eligible for compile-time evaluation, much like `constexpr auto` in C++. Both inputs have type `i32`. The arrow declares the result type.

The three `ensures` clauses describe the result. For `maximum(3, 5)`, the first two allow any result at least as large as 5. The last clause rules out 6 and every other value except the inputs. Only 5 survives all three tests.

The standalone colon starts the implementation. Indentation groups statements. The first `return` belongs to the `if`. The second belongs to the function and covers both a smaller first argument and a tie.

## Hand-written C++ translation

```cpp
#pragma once
#include <cstdint>

namespace cy::cmax {
[[nodiscard]] constexpr auto fn_maximum(const std::int32_t arg_a, const std::int32_t arg_b)
    noexcept -> std::int32_t {
    if (arg_a > arg_b) {
        return arg_a;
    }
    return arg_b;
}
}
```

Next, compare [a one-expression definition](../language/functions.md) with [a separate header and implementation](../language/headers.md).
