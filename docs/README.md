# Design documents

Specification-style documents for a tumor growth agent-based model. They are written to be implementation-agnostic: you can follow them in Python, C++, or another stack.

## Reading order

1. [SIMULATION_LOOP.md](SIMULATION_LOOP.md) — the discrete update loop and process order
2. [PARAMETERS.md](PARAMETERS.md) — spatial, kinetic, evolutionary, and control parameters
3. [CELL_RULES.md](CELL_RULES.md) — per-cell state and behavior rules
4. [MUTATION_RULES.md](MUTATION_RULES.md) — driver/passenger mutation and clone inheritance
5. [MIGRATION_RULES.md](MIGRATION_RULES.md) — local movement and distant lesion seeding
6. [TERMINATION_RULES.md](TERMINATION_RULES.md) — stopping conditions
7. [OUTPUTS_AND_VISUALIZATION.md](OUTPUTS_AND_VISUALIZATION.md) — output files and visualization specification
8. [math/](math/) — equation-oriented notes for the implemented rules

## Scope

These documents define a reference model:

- a sparse 3D lattice of tumor cells
- per-step death, birth, mutation, and migration
- neutral and advantaged phenotypes with driver mutations
- clone and lineage tracking
- optional distant lesion seeding (metastasis)
- reproducible output and visualization conventions

They describe **a design**, not a packaged executable. Focused notes on the underlying equations live in [`math/`](math/), and reusable agent workflows that operate on this design live in [`../skills/`](../skills/).

## External references

The design is informed by public spatial tumor-evolution models, notably the open-source [SCIMET](https://github.com/cancersysbio/SCIMET) project. No third-party source code is copied or bundled here; those projects are cited only as conceptual references. All documents, equations, and examples in this repository are written independently.
