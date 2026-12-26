[Cy documentation](../README.md) · [Design draft](../../README.md)

# Native code and assumptions

Cy has no planned `unsafe` block. Operations outside its safety model belong in native C++ behind a [declared interface](../cpp/native.md). A verification report should identify the assumptions it makes about those operations.

## Open questions

How can a report trace a conclusion back to a native assumption? What evidence can discharge that assumption?
