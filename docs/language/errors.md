[Cy documentation](../README.md) · [Design draft](../../README.md)

# Exceptions and errors

The draft plans to distinguish exceptions from errors. An exception is an ordinary class.

```cy
class InsufficientFunds:
    available: u64
    requested: u64
```

See the [hand-written C++ translation](../../README.md#exceptions-and-errors).

## Open questions

What distinguishes an error from an exception? How should propagation, recovery and exceptional postconditions work?
