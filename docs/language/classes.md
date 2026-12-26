[Cy documentation](../README.md) · [Design draft](../../README.md)

# Classes and constructors

A constructor uses the class name. In this example, `Projectile` stores a starting state and a gravitational acceleration. Its method `at` computes a new state after `t` seconds without drag.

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

## Member initialization

In `.initial := initial`, the dot identifies the field and the right side names the parameter. The C++ constructor uses a member initializer list in field declaration order. A colon can introduce statements after initialization. This constructor needs none.

A leading dot also selects a member in a contract. The statement body uses plain names such as `gravity`.

## Nested records and positional arguments

```cy
let constant launch = State{
    .position = Vector[f64]{.x = 0.0, .y = 0.0},
    .velocity = Vector[f64]{.x = 3.0, .y = 4.0}
}
let constant ball = Projectile(launch, 2.0)
let constant apex = ball.at(2.0)
```

Braces construct records. Each designator refers to the innermost aggregate, so `.position` belongs to the state and `.x` belongs to its vector. The right side still sees surrounding locals such as `p`. Class constructors take positional arguments in parentheses. In `Projectile(launch, 2.0)`, `launch` supplies `initial` and `2.0` supplies `gravity`.

After two seconds the position is (6, 4) and velocity is (3, 0). The contract guarantees only the horizontal velocity. The [finiteness requirement](../verification/arithmetic.md) matters even when copying a component unchanged.

See the [hand-written C++ translation](../../README.md#classes-and-constructors) and [mutable methods](mutation.md).
