from dataclasses import dataclass
from typing import Generic, NamedTuple, TypeVar

T = TypeVar("T")

class Vector(NamedTuple, Generic[T]):
    x: T
    y: T


class State(NamedTuple):
    position: Vector[float]
    velocity: Vector[float]

def translate(
    origin: Vector[float],
    velocity: Vector[float],
    t: float
) -> Vector[float]:
    return Vector(
        x=origin.x + velocity.x * t,
        y=origin.y + velocity.y * t
    )

@dataclass(frozen=True)
class Projectile:
    initial: State
    gravity: float

    def at(self, t: float) -> State:
        if t < 0:
            raise ValueError("Time must be nonnegative")

        v = self.initial.velocity
        p = translate(self.initial.position, v, t)

        return State(
            position=Vector(
                x=p.x,
                y=p.y - 0.5 * self.gravity * t * t
            ),
            velocity=Vector(
                x=v.x,
                y=v.y - self.gravity * t
            )
        )


def main() -> None:
    launch = State(
        position=Vector(x=0.0, y=0.0),
        velocity=Vector(x=3.0, y=4.0)
    )

    ball = Projectile(
        initial=launch,
        gravity=2.0
    )

    t = 0.0

    while t <= 4.0:
        state = ball.at(t)
        print(t, state.position, state.velocity)
        t += 1.0


if __name__ == "__main__":
    main()