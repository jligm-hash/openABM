# Mutation Math

This document describes the mutation rules defined by this project.

## 1. Mutation timing

Mutation is evaluated only after a daughter cell is successfully created. Cells that do not divide receive no new mutation events during that step.

## 2. Passenger mutation count

For a successful daughter cell \(j\), passenger mutation events are sampled from a Poisson distribution with rate \(\lambda = p_{\text{mut}}\):

\[
P_j \sim \operatorname{Poisson}(p_{\text{mut}}).
\]

The daughter passenger burden is then updated as

\[
m_j' = m_j + P_j.
\]

Passenger mutations do not directly change phenotype or clone identity in the current implementation.

## 3. Driver mutation event

A driver mutation is sampled as a Bernoulli event:

\[
G_j \sim \operatorname{Bernoulli}(p_{\text{driver}}),
\]

when selection is enabled in the mutation call.

If \(G_j = 0\), the daughter keeps the inherited clone identity:

\[
c_j' = c_j.
\]

If \(G_j = 1\), the daughter founds a new clone:

\[
c_j' = c_{\text{new}},
\]

and the driver count increases by one:

\[
d_j' = d_j + 1.
\]

The daughter phenotype is set to advantaged:

\[
a_j' = \text{advantaged}.
\]

## 4. Clone registry update

When a driver mutation creates a new clone \(c_{\text{new}}\), the clone record stores

\[
\operatorname{parent\_clone}(c_{\text{new}}) = c_j,
\]

\[
\operatorname{birth\_step}(c_{\text{new}}) = t,
\]

\[
\operatorname{phenotype}(c_{\text{new}}) = \text{advantaged},
\]

along with the daughter driver and passenger counts at clone birth.

## 5. Final clone size

At finalization, each clone count is computed from living cells:

\[
S_c = \sum_{i \in C_T} \mathbf{1}[c_i(T)=c],
\]

where \(T\) is the final simulation step. This value is written as `final_cell_count` in `clone_table.csv`.
