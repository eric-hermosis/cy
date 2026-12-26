[Cy documentation](../README.md) · [Design draft](../../README.md)

# Plain records

`type` groups public fields into a plain value. The draft reserves methods, user-defined constructors and resource management for [classes](classes.md).

```cy
[type T]
type State:
    x: T
    y: T

let constant origin() -> State[i32] := State[i32]{.x = 0, .y = 0}
```

```cy
let constant point = origin()
```

In `origin`, `:=` defines the result. Inside the braces, each dot names a field and `=` supplies its value. The equation gives `point.x == 0` and `point.y == 0`. The C++ examples keep declaration order and prefix each field designator with `m_`.

## Hand-written C++ translation

```cpp
#pragma once
#include <cstdint>

namespace cy::state {
template<typename T>
struct State {
    T m_x;
    T m_y;
};

[[nodiscard]] constexpr auto fn_origin() noexcept -> State<std::int32_t> {
    return State<std::int32_t>{.m_x = 0, .m_y = 0};
}
}
```

## Open questions

May a field be omitted or supplied out of order?
