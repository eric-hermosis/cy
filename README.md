# Cy Programming Language

Cy is a statically typed programming language designed to compile to readable C++ and support formal verification with [Lean](https://lean-lang.org/). This is my approach in how to learn how prigramming languages like rattle works. I'm just starting this out and designing the language semantics by hand, so this will take time. The good thing is that since this compiles to C++ instead of binary you can start out playing with the programming language and then just keep writting C++ code if the features you are looking for are not implemented.  

Browse the [Cy documentation](docs/README.md) for the language reference, verification, C++ integration and open build system questions.
You can also [build a searchable HTML copy](docs/README.md#build-the-documentation) with Doxygen and Doxygen Awesome.

If you know C++, the trick to reading Cy is simple. Start with “almost always `auto`,” spell it `let`, and flip most defaults. Bindings are read-only unless you write `mutable`, same with member functions. Class members are public and everything is noexcept by default, indentation takes the place of braces around blocks. For templates `[type T]` is used instead of `template<typename T>`. 

**`examples/cmax.hy`**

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

Read `let constant` here as C++’s `constexpr auto`. The three `ensures` clauses state what the function promises. The standalone colon introduces the code that keeps those promises.

Why three clauses? For `maximum(3, 5)`, returning `6` would satisfy the first two. The third requires the answer to be one of the inputs, leaving only `5`.

<details>
<summary>Show the C++ translation</summary>

**`cpp/cmax.hpp`**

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

</details>

**Status** · Cy is in the language design stage. The examples describe proposed syntax and semantics. The expandable C++ examples are hand-written translations. C++26 is the intended compiler target. The compiler and Lean integration are planned.

[Definitions](#executable-definitions) · [Return values](#return-values) · [Headers](#headers-and-implementations) · [Constants](#constant-evaluation) · [Templates](#templates-and-loop-invariants) · [Records](#plain-data-types) · [Classes](#classes-and-constructors) · [Mutation](#explicit-mutation) · [Exceptions](#exceptions-and-errors)

## Design principles

0. Use Python-style indentation, with explicit syntax for types and contracts.
1. Make bindings immutable by default.
2. Mark mutation explicitly with `mutable`.
3. Infer local types statically.
4. Declare the return type of every function or method that returns a value. Omitting it means `void`.
5. Mark value-returning functions and methods `[[nodiscard]]` by default in C++.
6. Let a definition supply both the implementation and its defining equations. Keep separate headers available for abstract contracts.
7. Check mathematical properties of program behavior with Lean.
8. Generate readable C++ that fits into existing projects.

Generated C++ prefixes fields with `m_`, functions and methods with `fn_`, parameters with `arg_` and locals with `var_`. This lets Cy use names that are keywords in C++. For example, `entry.delete()` becomes `var_entry.fn_delete()` for a local variable. See [C++ naming rules](docs/cpp/translation.md#generated-names).

Cy has no planned `unsafe` block. Operations outside Cy’s safety model belong in native C++ code behind a declared interface. A verification report should identify the assumptions it makes about those operations.

## Executable definitions

A single expression can supply both the computation and a fact for the verifier. In `square`, the line beginning with `:=` defines the result directly.

**`examples/square.hy`**

```cy
let constant square(x: i32) -> i32
    requires -46340 <= x and x <= 46340
    ensures square >= 0
    := x * x
```

| In `examples/square.hy` | Meaning |
|---|---|
| `requires -46340 <= x and x <= 46340` | The caller must establish that the input is in range. |
| `ensures square >= 0` | Prove that the computed result satisfies the inequality. |
| `:= x * x` | Compute the product and return it. |

Why 46,340? Its square is 2,147,395,600, which fits in an `i32`. The next integer squares to 2,147,488,281, beyond the maximum of 2,147,483,647. The verifier must establish that multiplication is safe before it can reason about the machine result as an integer square.

<details>
<summary>Show the C++ translation</summary>

**`cpp/square.hpp`**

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

</details>

### Expressions, statements and equality

A short function can fit on one line.

```cy
let identity(x: i32) -> i32 := x
```

The same function can use a statement body.

```cy
let identity(x: i32) -> i32:
    return x
```

| Syntax | Meaning |
|---|---|
| `:=` | Define a result or initialize a field in a constructor. |
| `:` | Introduce a block of statements after a function signature or contract. |
| `=` | Bind a local, assign a value or initialize a designated field. |
| `T{.x = value}` | Construct a plain record by naming its fields. |
| `C(value)` | Call a class constructor with a positional argument. |
| `==` | Test equality or state an equality in a contract. |

Cy will also use `:=` for lambda expressions.

### Definition or assertion?

The definition `:= x * x` supplies the computation. Writing only `ensures square == x * x` leaves the implementation open. Even a property that uniquely determines the answer does not tell Cy to synthesize code.

### What a caller can use

A definition published in a `.hy` header exposes its equations. For instance, a caller that has established the precondition can use `square(3) == 9`. A separate implementation exposes only the guarantees in its header. Changing the algorithm behind that interface preserves callers’ proofs as long as the same guarantees still hold.

The expression on the right of `:=` must be deterministic, free of side effects and defined for every permitted input. The verifier must establish these properties before a caller can rely on the equation.

## Return values

A trailing `-> T` declares a result of type `T`. Omitting the arrow and type is equivalent to writing `-> void`. Cy never infers a return type from the function body. Constructors use the class name and have no return type.

| Cy declaration | C++ declaration |
|---|---|
| `let read() -> i32` | `[[nodiscard]] auto fn_read() const noexcept -> std::int32_t;` |
| `let update(next: i32) mutable` | `auto fn_update(std::int32_t arg_next) noexcept -> void;` |

By default, the C++ translation adds `[[nodiscard]]` to every function and method that returns a value. This lets the compiler warn if a caller discards the result. Constructors and `void` functions receive no such attribute.

## Headers and implementations

A `.hy` header can leave the algorithm open. In that case it states what a function promises and the matching `.cy` file supplies the implementation. In these examples, the compiler pairs files by name. You can review the mathematics in the header before you choose an algorithm.

**`examples/max.hy`**

```cy
let maximum(a: i32, b: i32) -> i32
    ensures maximum >= a
    ensures maximum >= b
    ensures maximum == a or maximum == b
    ensures maximum(a, b) == maximum(b, a)
```

**`examples/max.cy`**

```cy
let maximum(a: i32, b: i32) -> i32:
    if a > b:
        return a
    else:
        return b
```

In a postcondition, the bare name `maximum` denotes this call’s return value. The expression `maximum(b, a)` denotes the mathematical value for the swapped arguments.

This version adds a fourth clause to the opening example. It expresses symmetry. Swapping the inputs leaves the first three requirements unchanged, so both calls must return the same value.

<details>
<summary>Show the C++ translation</summary>

**`cpp/max.hpp`**

```cpp
#pragma once
#include <cstdint>

namespace cy::max {
[[nodiscard]] auto fn_maximum(std::int32_t arg_a, std::int32_t arg_b) noexcept -> std::int32_t;
}
```

**`cpp/max.cpp`**

```cpp
#include "max.hpp"

namespace cy::max {
[[nodiscard]] auto fn_maximum(const std::int32_t arg_a, const std::int32_t arg_b)
    noexcept -> std::int32_t {
    if (arg_a > arg_b) {
        return arg_a;
    }

    else {
        return arg_b;
    } 
}
}
```

</details>

### How contracts work

| Clause | Obligation |
|---|---|
| `requires` | The caller establishes the condition before the call. |
| `ensures` | The implementation establishes the condition on every return. |
| `invariant` | A loop establishes the condition on entry and preserves it after each iteration. |
| `decreases` | A measure descends in a well-founded order to establish termination. |

The planned verifier generates proof obligations from executable equations or the statements in a body and checks them in Lean. A caller can reason from an interface while its implementation is still being written. A fully verified build also needs evidence that the selected implementation satisfies that interface.

## Constant evaluation

A function declared with `let constant` can run at compile time or at runtime. A variable declared with `let constant` must have a compile-time initializer. An ordinary `let` binding can hold a value computed at runtime and remains read-only.

The opening example defines `maximum` in a header. Both calls below return the same value. Only the second binding requires the compiler to evaluate the call at compile time.

```cy
let upper = maximum(10, 20)
let constant limit = maximum(10, 20)
```

## Templates and loop invariants

Write template parameters in square brackets on the line before a function, record or class declaration. In `[type T, constant N: u64]`, `T` can be any type, including a primitive, you can also write `[class T, constant N: u64]` for class parameters. The function body determines which operations `T` must support. The parameter `N` is a compile-time value of type `u64`.

Supply template arguments in brackets. For example, `sum[u32, 100]()` adds the integers from 1 through 100 using a `u32` accumulator and returns 5050.

**`examples/csum.hy`**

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

The loop starts with both variables at zero. Each iteration adds the next integer, preserving the formula for the partial sum. The distance `N - i` decreases by one. When the loop exits, `i == N`, so the invariant gives the function’s postcondition.

The planned Cy verifier reasons about integer contracts using mathematical integers. Executable code uses machine types. For example, `sum[u8, 22]()` yields 253, while the next sum is 276 and exceeds the range of `u8`. The C++ translation below assumes the counter and total fit in `T`. It contains only the computation.

<details>
<summary>Show the C++ translation</summary>

**`cpp/csum.hpp`**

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

</details>

## Plain data types

A `type` groups public fields into a plain value. The draft reserves methods, user-defined constructors and resource management for classes.

**`examples/state.hy`**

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

Braces construct an aggregate. Each leading dot names a field of the record being created. In `origin`, the operator `:=` defines the function’s result, while `.x = 0` and `.y = 0` initialize its fields. The verifier can derive `point.x == 0` and `point.y == 0` directly from this definition.

The C++ examples keep declaration order and prefix each field designator with `m_`.

<details>
<summary>Show the C++ translation</summary>

**`cpp/state.hpp`**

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

</details>

## Classes and constructors

Consider a projectile in a uniform gravitational field. With no drag, gravity changes only the vertical component of velocity. The contract on `at` captures this property.

In `[type T]`, `T` is a template parameter. The next line, `type Vector:`, declares a plain record whose components have type `T`. Here `State` holds two `Vector[f64]` values, one for position and one for velocity.

**`examples/projectile.hy`**

```cy
[type T]
type Vector:
    x: T
    y: T

type State:
    position: Vector[f64]
    velocity: Vector[f64]

let constant translate(origin: Vector[f64], velocity: Vector[f64], t: f64) -> Vector[f64] := {
    .x = origin.x + velocity.x * t,
    .y = origin.y + velocity.y * t
}

class Projectile:
    initial: State
    gravity: f64

    constant Projectile(initial: State, gravity: f64)
        .initial := initial
        .gravity := gravity

    let constant at(t: f64) -> State
        requires t >= 0.0
        requires finite(.initial.velocity.x)
        ensures at.velocity.x == .initial.velocity.x
    :
        let v = initial.velocity
        let p = translate(initial.position, v, t)

        return State{
            .position = {
                .x = p.x,
                .y = p.y - 0.5 * gravity * t * t
            },
            .velocity =  {
                .x = v.x,
                .y = v.y - gravity * t
            }
        }
```

### Constructor initialization

In `.initial := initial`, the dot selects the field and the name on the right refers to the parameter. The C++ translation places these initializers in the constructor’s member initializer list, in field declaration order.

A colon can introduce statements to run after initialization. The `Projectile` constructor needs none, so its C++ body is empty.

A leading dot also selects a member in a contract. Inside a statement body, use plain names such as `initial` and `gravity`.

### Nested initialization

In the return expression of `at`, the field `.position` belongs to the new state. The fields `.x` and `.y` belong to the new vector. Each designator applies to the innermost aggregate. Expressions on the right of `=` keep their surrounding scope, so `p.x` still reads the local variable `p`.

The example below constructs two plain vectors and a state with braces. It then calls the `Projectile` constructor with parentheses. Arguments follow parameter order, so `launch` supplies `initial` and `2.0` supplies `gravity`.

```cy
let constant launch = State{
    .position = Vector[f64]{.x = 0.0, .y = 0.0},
    .velocity = Vector[f64]{.x = 3.0, .y = 4.0}
}
let constant ball = Projectile(launch, 2.0)
let constant apex = ball.at(2.0)
```

At two seconds the projectile is at (6, 4) with velocity (3, 0). The contract promises only that horizontal velocity is preserved. A complete trajectory contract would also specify position, vertical velocity and floating-point rounding. The finiteness requirement excludes NaN because a copied NaN would fail the equality check.

<details>
<summary>Show the C++ translation</summary>

**`cpp/projectile.hpp`**

```cpp
#pragma once

namespace cy::projectile {
template<typename T>
struct Vector {
    T m_x;
    T m_y;
};

struct State {
    Vector<double> m_position;
    Vector<double> m_velocity;
};

[[nodiscard]] constexpr auto fn_translate(
    const Vector<double> arg_origin,
    const Vector<double> arg_velocity,
    const double arg_t
) noexcept -> Vector<double> {
    return Vector<double>{
        .m_x = arg_origin.m_x + arg_velocity.m_x * arg_t,
        .m_y = arg_origin.m_y + arg_velocity.m_y * arg_t
    };
}

class Projectile {
public:
    State m_initial;
    double m_gravity;

    constexpr Projectile(const State arg_initial, const double arg_gravity) noexcept
        : m_initial{arg_initial}, m_gravity{arg_gravity} {}

    // Caller must supply arg_t >= 0 and a finite m_initial.m_velocity.m_x.
    [[nodiscard]] constexpr auto fn_at(const double arg_t) const noexcept -> State {
        auto const var_v = m_initial.m_velocity;
        auto const var_p = fn_translate(m_initial.m_position, var_v, arg_t);
        return State{
            .m_position = Vector<double>{
                .m_x = var_p.m_x,
                .m_y = var_p.m_y - 0.5 * m_gravity * arg_t * arg_t
            },
            .m_velocity = Vector<double>{
                .m_x = var_v.m_x,
                .m_y = var_v.m_y - m_gravity * arg_t
            }
        };
    }
};
}
```

</details>

## Explicit mutation

A sensor reading remembers whether anyone has read the current measurement. Calling `read` marks it as seen. Calling `update` replaces the measurement and clears the flag.

**`examples/reading.hy`**

```cy
class Reading:
    value: i32 = 0
    mutable seen: bool = false

    Reading(initial: i32):
        value = initial

    let read() -> i32:
        seen = true
        return value

    let update(next: i32) mutable:
        value = next
        seen = false

    let delete() mutable:
        value = 0
        seen = false
```

The placement of `mutable` tells you what can change.

| Declaration | What it permits |
|---|---|
| `mutable seen: bool` | Even a read-only method like `read` can change `seen`. |
| `let update(next: i32) mutable` | This method can also change `value`. It requires a mutable receiver. |
| `let mutable live = …` | The caller can invoke `live.update(24)` or reassign `live`. |

```cy
let snapshot = Reading(21)
let first = snapshot.read()
```

Now `first == 21` and `snapshot.seen == true`. Calling `snapshot.update(24)` would fail because `snapshot` is read-only.

```cy
let mutable live = Reading(21)
let before = live.read()
live.update(24)
let after = live.read()
live.delete()
```

| Step | `live.value` | `live.seen` | Return value |
|---|---:|---|---:|
| Construct | 21 | false | |
| First read | 21 | true | 21 |
| Update | 24 | false | |
| Second read | 24 | true | 24 |
| Delete | 0 | false | |

Here, `live.delete()` resets the measurement and leaves the object available for reuse. Although `delete` is a C++ keyword, the generated call is `var_live.fn_delete()`.

<details>
<summary>Show the C++ translation</summary>

**`cpp/reading.hpp`**

```cpp
#pragma once
#include <cstdint>

namespace cy::reading {
class Reading {
public:
    std::int32_t m_value;
    mutable bool m_seen;

    explicit Reading(const std::int32_t arg_initial) noexcept {
        m_value = arg_initial;
        m_seen = false;
    }

    [[nodiscard]] auto fn_read() const noexcept -> std::int32_t {
        m_seen = true;
        return m_value;
    }

    auto fn_update(const std::int32_t arg_next) noexcept -> void {
        m_value = arg_next;
        m_seen = false;
    }

    auto fn_delete() noexcept -> void {
        m_value = 0;
        m_seen = false;
    }
};
}
```

</details>

## Exceptions and errors

Cy will distinguish exceptions from errors in a future version. An exception is an ordinary class.

**`examples/exception.hy`**

```cy
class InsufficientFunds:
    available: u64
    requested: u64
```

<details>
<summary>Show the C++ translation</summary>

**`cpp/exception.hpp`**

```cpp
#pragma once
#include <cstdint>

namespace cy::account {
class InsufficientFunds {
public:
    std::uint64_t m_available;
    std::uint64_t m_requested;
};
}
```

</details>
