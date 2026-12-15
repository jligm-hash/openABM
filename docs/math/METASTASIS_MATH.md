# Metastasis Math

This document describes the distant lesion-seeding abstraction defined by this project.

## 1. Distant seeding eligibility

Distant seeding is evaluated only during a birth event. A parent cell \(i\) qualifies for distant seeding only if all gating conditions are true:

\[
\texttt{enable\_metastasis} = \text{true},
\]

\[
p_{\text{seed}} > 0,
\]

\[
d_i(t) \geq d_{\min},
\]

where \(d_i(t)\) is the parent driver count and \(d_{\min}=\texttt{min\_driver\_count\_for\_seeding}\).

If `surface_seeding_only` is true, the parent must also have at least one empty neighboring coordinate:

\[
|E_i(t)| > 0.
\]

## 2. Distant seeding probability

For an eligible parent cell, distant seeding is sampled as

\[
S_i(t) \sim \operatorname{Bernoulli}(p_{\text{seed}}),
\]

where \(p_{\text{seed}} = \texttt{p\_seed\_lesion}\).

Distant seeding is an alternative daughter-placement outcome for a successful birth event. It does not create an extra daughter in addition to local division.

## 3. Distant target region

Let the occupied tumor bounding box at time \(t\) be

\[
[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}] \times [z_{\min}, z_{\max}].
\]

Let

\[
\delta = \max(1, \texttt{seeding\_distance}).
\]

The implementation samples from faces of an expanded bounding box. Candidate face coordinates are drawn from one of six face families, for example:

\[
(x_{\min}-\delta,\ U[y_{\min}-\delta, y_{\max}+\delta],\ U[z_{\min}-\delta, z_{\max}+\delta]),
\]

\[
(x_{\max}+\delta,\ U[y_{\min}-\delta, y_{\max}+\delta],\ U[z_{\min}-\delta, z_{\max}+\delta]),
\]

and similarly for the lower and upper \(y\)- and \(z\)-faces.

Here \(U[a,b]\) means an integer sampled uniformly from the inclusive range \([a,b]\).

## 4. Retry and fallback rule

Let

\[
R = \max(1, \texttt{seeding\_retry\_limit}).
\]

The simulator attempts up to \(R\) random face samples. The first unoccupied candidate is accepted:

\[
r_{\text{seed}} \notin \operatorname{dom}(O_t).
\]

If all random attempts fail, the implementation checks a small deterministic fallback list of expanded-box corner coordinates and accepts the first empty one. If no candidate is empty, distant seeding fails and the birth event falls back to local daughter placement.

## 5. New lesion identity

If distant seeding succeeds, the daughter cell receives a new lesion ID:

\[
\ell_j = \ell_{\text{new}}.
\]

The lesion registry stores

\[
\operatorname{parent\_lesion}(\ell_{\text{new}}) = \ell_i,
\]

\[
\operatorname{founder\_cell}(\ell_{\text{new}}) = j,
\]

\[
\operatorname{founder\_clone}(\ell_{\text{new}}) = c_j,
\]

\[
\operatorname{birth\_step}(\ell_{\text{new}}) = t,
\]

\[
\operatorname{seed\_position}(\ell_{\text{new}}) = r_{\text{seed}}.
\]

The primary lesion is initialized at step \(0\) with lesion ID \(1\), no parent lesion, and `is_primary = true`.

## 6. Lesion count summary

At each saved growth step, the lesion count is

\[
L_t = \left|\{\ell_i(t): i \in C_t\}\right|.
\]

A successful distant seed increases this count only if the seeded daughter remains living in the final living-cell set.
