[Cy documentation](../README.md) · [Design draft](../../README.md)

# Source files and build outputs

The draft pairs `.hy` and `.cy` files by name in its examples. A header can also contain the whole definition. The following paths illustrate the examples in the [project README](../../README.md).

| Cy inputs | Hand-written C++ counterparts |
| --- | --- |
| `examples/cmax.hy` | `cpp/cmax.hpp` |
| `examples/max.hy` and `examples/max.cy` | `cpp/max.hpp` and `cpp/max.cpp` |
| `examples/csum.hy` | `cpp/csum.hpp` |

See [headers and implementations](../language/headers.md) for what each choice exposes to callers.

## Open questions

How are source roots discovered? What happens if two implementations match one header? Where should generated files go?
