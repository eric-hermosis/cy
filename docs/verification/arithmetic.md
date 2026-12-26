[Cy documentation](../README.md) · [Design draft](../../README.md)

# Machine arithmetic and mathematical contracts

Integer contracts use mathematical integers. Executable operations use machine types. A proof about mathematical values must account for the range of the executable operations.

## Signed multiplication

The precondition of [square](equations.md) limits the magnitude of `x` to 46,340. Its square is 2,147,395,600. Increasing the magnitude to 46,341 gives 2,147,488,281, beyond the `i32` maximum of 2,147,483,647.

## Unsigned accumulation

[`sum[u8, 22]()`](loops.md) yields 253. Adding 23 would yield 276, outside the range of `u8`. The mathematical formula still holds, but the accumulator cannot represent that result.

## Floating-point equality

[Projectile](../language/classes.md) requires `finite(.initial.velocity.x)`. A NaN would fail the equality check even if the method copied it unchanged. Specifying the full trajectory would also require rules for rounding, vertical velocity and position.

## Open questions

How should Cy report a possible overflow? Which floating-point operations and rounding modes will the verifier model?
