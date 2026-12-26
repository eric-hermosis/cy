[Cy documentation](../README.md) · [Design draft](../../README.md)

# Executable equations

```cy
let constant square(x: i32) -> i32
    requires -46340 <= x and x <= 46340
    ensures square >= 0
    := x * x
```

The caller establishes that `x` lies in the stated range. The implementation must prove the result is nonnegative. The expression `:= x * x` computes the product and gives the verifier a defining equation.

Writing only `ensures square == x * x` specifies a property. Even a uniquely determined result does not cause Cy to synthesize an implementation.

A definition published in a `.hy` header exposes its equation to callers. Before they can use it, the verifier must establish that the expression is deterministic, has no side effects and is defined for every permitted input. For `square` this includes [checking multiplication for overflow](arithmetic.md).

With the precondition met, a caller can use `square(3) == 9`. A [separate implementation](../language/headers.md) exposes only its header guarantees.

## Hand-written C++ translation

```cpp
#pragma once
#include <cstdint>

namespace cy::math {
// The caller must establish -46340 <= arg_x && arg_x <= 46340.
[[nodiscard]] constexpr auto fn_square(const std::int32_t arg_x) noexcept -> std::int32_t {
    return arg_x * arg_x;
}
}
```
