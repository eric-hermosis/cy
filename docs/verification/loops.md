[Cy documentation](../README.md) · [Design draft](../../README.md)

# Loop invariants and termination

```cy
[type T, constant N: u64]
let constant sum() -> T
    ensures sum == N * (N + 1) / 2
:
    let mutable i: T = 0
    let mutable total: T = 0

    while i < N
        invariant i <= N
        invariant total == i * (i + 1) / 2
        decreases N - i
    :
        i += 1
        total += i

    return total
```

1. **Entry.** Both locals start at zero. The bound holds and the partial sum is zero.
2. **Preservation.** Incrementing `i` and adding the new `i` to `total` extends the partial sum by exactly the next term. The guard ensures the new counter stays at most `N`.
3. **Termination.** The nonnegative measure `N - i` falls by one per iteration.
4. **Exit.** The false guard gives `i >= N`. Together with `i <= N`, this gives `i == N`. Substituting into the second invariant yields the postcondition.

The argument also needs [machine range checks](arithmetic.md). The hand-written translation assumes the counter and total fit in `T`.

```cpp
#pragma once
#include <cstdint>

namespace cy::csum {
template<typename T, std::uint64_t N>
[[nodiscard]] constexpr auto fn_sum() noexcept -> T {
    auto var_i = T{0};
    auto var_total = T{0};
    while (static_cast<std::uint64_t>(var_i) < N) {
        ++var_i;
        var_total += var_i;
    }
    return var_total;
}
}
```
