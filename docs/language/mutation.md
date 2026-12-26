[Cy documentation](../README.md) · [Design draft](../../README.md)

# Mutation

`Reading` tracks whether anyone has read the latest measurement.

```cy
class Reading:
    value: i32
    mutable seen: bool

    Reading(initial: i32):
        value = initial
        seen = false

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

| Placement | Permission |
| --- | --- |
| `mutable seen: bool` | A read-only method can change this field. |
| `let update(next: i32) mutable` | The method can also change `value` and requires a mutable receiver. |
| `let mutable live = …` | The caller can invoke `update` or reassign `live`. |

```cy
let snapshot = Reading(21)
let first = snapshot.read()
```

`first` is 21 and `snapshot.seen` becomes `true`. Calling `snapshot.update(24)` would fail because `snapshot` is read-only.

```cy
let mutable live = Reading(21)
let before = live.read()
live.update(24)
let after = live.read()
live.delete()
```

| Step | `live.value` | `live.seen` | Result |
| --- | ---: | --- | ---: |
| Construction | 21 | false | |
| First read | 21 | true | 21 |
| Update | 24 | false | |
| Second read | 24 | true | 24 |
| Delete | 0 | false | |

Here, `live.delete()` resets the measurement and leaves the object available for reuse. Although `delete` is a C++ keyword, the generated call is `var_live.fn_delete()`.

See the [hand-written C++ translation](../../README.md#explicit-mutation).
