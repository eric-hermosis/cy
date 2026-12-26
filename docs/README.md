# Cy documentation

Cy is a statically typed language designed to generate readable C++26 and support formal verification with [Lean](https://lean-lang.org/). The compiler and Lean integration are planned. All C++ translations here are hand-written.

Start with [Reading a Cy function](guide/first-function.md). To follow a program across files, read [Headers and implementations](language/headers.md), then [Generated C++](cpp/translation.md).

**Draft** pages explain the design in the [project README](../README.md). **Open** pages contain only proposals or questions. An open topic does not imply a planned feature.

## Getting started

| Topic | Status |
| --- | --- |
| [Reading a Cy function](guide/first-function.md) | Draft |
| [Installing the toolchain](guide/installation.md) | Open |
| [First project](guide/first-project.md) | Open |

## Language reference

| Topic | Status |
| --- | --- |
| [Indentation and punctuation](language/syntax.md) | Draft |
| [Source text and tokens](language/lexical-structure.md) | Open |
| [Grammar](language/grammar.md) | Open |
| [Names and scopes](language/names.md) | Open |
| [Modules and visibility](language/modules.md) | Open |
| [Bindings and local inference](language/bindings.md) | Draft |
| [Types and numeric values](language/types.md) | Draft |
| [Conversions and casts](language/conversions.md) | Open |
| [Operators and evaluation order](language/operators.md) | Open |
| [Functions and return values](language/functions.md) | Draft |
| [Lambda expressions](language/lambdas.md) | Draft |
| [Branches and loops](language/control-flow.md) | Draft |
| [Constant evaluation](language/constants.md) | Draft |
| [Headers and implementations](language/headers.md) | Draft |
| [Templates](language/templates.md) | Draft |
| [Plain records](language/records.md) | Draft |
| [Classes and constructors](language/classes.md) | Draft |
| [Mutation](language/mutation.md) | Draft |
| [Exceptions and errors](language/errors.md) | Draft |
| [Enumerations and variants](language/variants.md) | Open |
| [Storage and lifetimes](language/storage.md) | Open |
| [Resource management](language/resources.md) | Open |
| [Concurrency and memory model](language/concurrency.md) | Open |

## Formal verification

| Topic | Status |
| --- | --- |
| [Contracts and proof obligations](verification/contracts.md) | Draft |
| [Executable equations](verification/equations.md) | Draft |
| [Loop invariants and termination](verification/loops.md) | Draft |
| [Machine arithmetic and mathematical contracts](verification/arithmetic.md) | Draft |
| [Native code and assumptions](verification/trust.md) | Draft |
| [Contracts for mutable state](verification/state.md) | Open |
| [Recursive definitions](verification/recursion.md) | Open |
| [Lean integration](verification/lean.md) | Open |
| [Understanding failed proofs](verification/diagnostics.md) | Open |

## C++ integration

| Topic | Status |
| --- | --- |
| [Generated C++](cpp/translation.md) | Draft |
| [Calling native C++](cpp/native.md) | Draft |
| [Using Cy from C++](cpp/embedding.md) | Open |
| [Binary and source compatibility](cpp/compatibility.md) | Open |

## Build system and packages

| Topic | Status |
| --- | --- |
| [Source files and build outputs](building/inputs.md) | Draft |
| [Verified builds](building/verification.md) | Draft |
| [Build commands](building/commands.md) | Open |
| [Project configuration](building/manifest.md) | Open |
| [Targets and linking](building/targets.md) | Open |
| [Dependencies and resolution](building/dependencies.md) | Open |
| [Workspaces](building/workspaces.md) | Open |
| [Build profiles](building/profiles.md) | Open |
| [Toolchains and cross-compilation](building/toolchains.md) | Open |
| [Build steps and caching](building/graph.md) | Open |
| [Existing C++ builds](building/native.md) | Open |
| [Tests and benchmarks](building/testing.md) | Open |
| [Packaging and distribution](building/distribution.md) | Open |

## Standard library

| Topic | Status |
| --- | --- |
| [Library scope](library/overview.md) | Open |
| [Collections and iteration](library/collections.md) | Open |
| [Strings and text](library/text.md) | Open |
| [Mathematics](library/math.md) | Open |
| [Input, output and system services](library/io.md) | Open |

## Development tools and language evolution

| Topic | Status |
| --- | --- |
| [Compiler options and diagnostics](tools/compiler.md) | Open |
| [Editor support](tools/editor.md) | Open |
| [Style, formatting and linting](tools/style.md) | Open |
| [API documentation](tools/documentation.md) | Open |
| [Conformance and regression tests](tools/conformance.md) | Open |
| [Versions and migration](tools/evolution.md) | Open |

## Build the documentation

Install [Doxygen](https://www.doxygen.nl/download.html) and Python 3. From the repository root, run

```sh
doxygen Doxyfile
```

Open `build/docs/html/index.html` in a browser. To preview the site over HTTP, run the following command and visit [the local preview](http://127.0.0.1:8000/).

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory build/docs/html
```

Edit the project README or the Markdown pages under `docs/`, then rerun Doxygen. This page is the site home. When adding a topic, link it in the appropriate table above. The build uses the first heading as the page title and keeps the navigation links below it.

The build was tested with Doxygen 1.15.0. The [Doxygen Awesome v2.5.0](https://github.com/jothepro/doxygen-awesome-css/tree/v2.5.0) stylesheet and its MIT license are bundled in `docs/theme/` for offline builds. The site documents the language design. Extracting API documentation from Cy source files remains an [open question](tools/documentation.md).

## Documentation references

The [Rust Reference](https://doc.rust-lang.org/reference/) separates language rules from introductory material, libraries and tools. The [Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef) informed the coverage of contracts and proofs. The [Cargo Reference](https://doc.rust-lang.org/cargo/reference/) and [Zig Build System guide](https://ziglang.org/learn/build-system/) informed the build and package topics. Cy design details come from the project README.
