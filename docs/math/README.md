# Tumor ABM Math Notes

This folder records the mathematical form of the tumor ABM rules used in this project. The equations are written to be implementation-agnostic so they can be applied to any compatible tumor ABM engine.

## Documents

- [Cell behavior math](CELL_BEHAVIOR_MATH.md) — per-step cell state updates, death, birth, selection, and termination
- [Mutation math](MUTATION_MATH.md) — passenger and driver mutation events and clone updates
- [Migration math](MIGRATION_MATH.md) — local neighborhoods, daughter placement, and parent migration
- [Metastasis math](METASTASIS_MATH.md) — distant lesion seeding and lesion identity updates

## Notation

Let time be discrete: \(t = 0, 1, 2, \dots\). Let \(C_t\) be the set of living cells at the start of step \(t\), and let each cell \(i\) carry state

\[
X_i(t) = (r_i(t), c_i(t), \ell_i(t), g_i(t), d_i(t), m_i(t), a_i(t)),
\]

where:

- \(r_i(t) \in \mathbb{Z}^3\) is lattice position
- \(c_i(t)\) is clone ID
- \(\ell_i(t)\) is lesion ID
- \(g_i(t)\) is generation
- \(d_i(t)\) is driver count
- \(m_i(t)\) is passenger count
- \(a_i(t) \in \{\text{neutral}, \text{advantaged}\}\) is phenotype

The occupancy map is

\[
O_t: \mathbb{Z}^3 \rightarrow C_t,
\]

with at most one living cell per lattice coordinate.
