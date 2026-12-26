[Cy documentation](../README.md) · [Design draft](../../README.md)

# Indentation and punctuation

Cy uses Python-style indentation for statement blocks. A colon can follow a signature directly or sit on its own line after a list of contracts.

```cy
let identity(x: i32) -> i32:
    return x
```

| Form | Use |
| --- | --- |
| `x: i32` | Declare a type. |
| `-> i32` | Declare a result type. |
| `:=` | Define a result or initialize a member in a constructor. |
| `=` | Bind a local, assign a value or initialize a designated field. |
| `==` | Test equality in code or state an equality in a contract. |
| `T{.x = value}` | Construct a [record](records.md). |
| `C(value)` | Call a [constructor](classes.md). |
| `[type T]` | Declare a [template parameter](templates.md) for the next declaration. |
| `State[i32]` | Supply a [template argument](templates.md). |

## Open questions

How should tabs, continuation lines and blank lines affect indentation?
