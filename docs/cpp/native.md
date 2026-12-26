[Cy documentation](../README.md) · [Design draft](../../README.md)

# Calling native C++

Operations outside the Cy safety model belong behind declared interfaces implemented in C++. See [native assumptions](../verification/trust.md).

## Open questions

How does a declaration identify a native symbol? How should ownership, exceptions and type layout cross the boundary?
