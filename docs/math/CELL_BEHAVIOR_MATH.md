# Cell Behavior Math

This document describes the mathematical form of the per-cell update rules defined by this project.

## 1. Discrete update order

At each step \(t\), the simulator collects the living cells and shuffles their order. Each active cell is processed in this order:

\[
\text{death} \rightarrow \text{birth/division} \rightarrow \text{mutation of daughter} \rightarrow \text{parent migration}.
\]

New daughter cells created during step \(t\) are stored immediately, but they are not part of the already sampled active-cell list for that same step.

## 2. Death

For each active living cell \(i\), death is a Bernoulli event:

\[
D_i(t) \sim \operatorname{Bernoulli}(p_{\text{death}}).
\]

If \(D_i(t)=1\), then

\[
i \notin C_{t+1}, \qquad r_i(t) \notin \operatorname{dom}(O_{t+1}),
\]

and no division, mutation, or migration is evaluated for that cell during the current step.

## 3. Phenotype-adjusted birth probability

If a cell survives death, its division probability depends on phenotype. For a neutral cell,

\[
p_{\text{birth}, i} = p_{\text{birth}}.
\]

For an advantaged cell,

\[
p_{\text{birth}, i} = \min\left(1,\ p_{\text{birth}}(1+s)\right),
\]

where \(s = \texttt{selection_coefficient}\).

Division is then sampled as

\[
B_i(t) \sim \operatorname{Bernoulli}(p_{\text{birth}, i}).
\]

## 4. Division target constraint

A successful birth event creates a daughter only if a target coordinate is available. Let \(N(r_i)
\) be the configured neighborhood of the parent position and let

\[
E_i(t) = \{r \in N(r_i(t)) : r \notin \operatorname{dom}(O_t)\}
\]

be the local empty-neighbor set.

For local daughter placement, division succeeds only if

\[
|E_i(t)| > 0.
\]

If no distant seeding target and no local target are available, the birth event creates no daughter.

## 5. Daughter inheritance before mutation

Before mutation is applied, a daughter \(j\) inherits parent lineage state:

\[
\begin{aligned}
c_j &= c_i, \\
\ell_j &= \ell_i, \\
g_j &= g_i + 1, \\
d_j &= d_i, \\
m_j &= m_i, \\
a_j &= a_i.
\end{aligned}
\]

The daughter receives a new `cell_id`, the parent ID is set to the parent cell, and the daughter birth step is set to \(t\).

## 6. Step summary statistics

For living cells \(C_t\), the implemented summary statistics are

\[
N_t = |C_t|,
\]

\[
N_{\text{neutral},t} = \sum_{i \in C_t} \mathbf{1}[a_i(t)=\text{neutral}],
\]

\[
N_{\text{advantaged},t} = \sum_{i \in C_t} \mathbf{1}[a_i(t)=\text{advantaged}],
\]

\[
K_t = \left|\{c_i(t): i \in C_t\}\right|,
\]

\[
L_t = \left|\{\ell_i(t): i \in C_t\}\right|.
\]

These become `living_cell_count`, `neutral_cell_count`, `advantaged_cell_count`, `clone_count`, and `lesion_count` in `growth_curve.csv`.

## 7. Termination

The implemented termination conditions are checked through the configured termination set. The simulation stops when any active condition is true:

\[
N_t = 0 \quad \text{if extinction is enabled},
\]

\[
N_t \geq N_{\max} \quad \text{if max-cells termination is enabled},
\]

\[
t \geq T_{\max} \quad \text{if max-steps termination is enabled}.
\]
