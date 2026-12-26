[Cy documentation](../README.md) · [Design draft](../../README.md)

# Generated C++

Cy aims to produce readable C++26 that fits existing projects. These hand-written examples illustrate the intended output.

| Cy | C++ example |
| --- | --- |
| `let constant` function | [`constexpr auto`](../guide/first-function.md) |
| Value-returning function | [`[[nodiscard]]` and a trailing return type](../language/functions.md) |
| `[type T, constant N: u64]` | [`template<typename T, std::uint64_t N>`](../verification/loops.md) |
| Plain `type` | [A struct with public fields](../language/records.md) |
| Read-only method | [A `const` member function](../../README.md#explicit-mutation) |
| Constructor field definitions | [Member initializer list](../../README.md#classes-and-constructors) |

## Generated names

Cy applies prefixes consistently at declarations, definitions and use sites. The prefixes are a Cy translation convention. A [C++ keyword](https://eel.is/c++draft/lex.key) such as `delete` can name a Cy method if Cy itself permits the name.

| Cy | Generated C++ |
| --- | --- |
| Function, method or constructor parameter `new: i32` | `std::int32_t arg_new` |
| Local binding `let default = new` | `auto const var_default = arg_new;` |
| Record field `point.x` | `var_point.m_x` |
| Designated initializer `.x = 0` | `.m_x = 0` |
| Class field `entry.active` | `var_entry.m_active` |
| Method call `entry.delete()` | `var_entry.fn_delete()` |
| Free function call `maximum(3, 5)` | `fn_maximum(3, 5)` |

Constructors keep the generated class name. Apply the prefix even when the Cy name already starts with it, so `delete` and `fn_delete` translate to distinct methods, `fn_delete` and `fn_fn_delete`.

```cy
class Entry:
    active: bool

    Entry(active: bool)
        .active := active

    let delete() mutable:
        active = false

let mutable entry = Entry(true)
entry.delete()
```

The constructor initializes the field `m_active` from the parameter `arg_active`. The call `Entry(true)` passes `true` to the first parameter.

```cpp
class Entry {
public:
    bool m_active;

    explicit Entry(const bool arg_active) noexcept : m_active{arg_active} {}

    auto fn_delete() noexcept -> void {
        m_active = false;
    }
};
```

At the call site inside a function, the last two lines become

```cpp
auto var_entry = Entry(true);
var_entry.fn_delete();
```

## A declaration and its definition

The [two-file maximum example](../language/headers.md) translates to a header and a source file. The contract guides verification. The example emits just the declaration and computation.

### `max.hpp`

```cpp
#pragma once
#include <cstdint>

namespace cy::max {
[[nodiscard]] auto fn_maximum(std::int32_t arg_a, std::int32_t arg_b) noexcept -> std::int32_t;
}
```

### `max.cpp`

```cpp
#include "max.hpp"

namespace cy::max {
[[nodiscard]] auto fn_maximum(const std::int32_t arg_a, const std::int32_t arg_b)
    noexcept -> std::int32_t {
    if (arg_a > arg_b) {
        return arg_a;
    }
    return arg_b;
}
}
```

## Open questions

- How should the compiler escape keywords in type, template parameter and namespace names?
- How should it handle names such as `_x` that would produce `m__x`? C++ [reserves identifiers containing a double underscore](https://eel.is/c++draft/lex.name).
- How are namespaces and output paths chosen? When should the translation emit `noexcept`?
