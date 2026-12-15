# Migration Math

This document describes the local neighborhood, daughter-placement, and parent-migration rules defined by this project.

## 1. Lattice and neighborhoods

Each cell occupies one coordinate

\[
r_i = (x_i, y_i, z_i) \in \mathbb{Z}^3.
\]

The 6-neighbor von Neumann neighborhood is

\[
N_6(r) = \{r + (\pm1,0,0),\ r + (0,\pm1,0),\ r + (0,0,\pm1)\}.
\]

The 26-neighbor Moore neighborhood is

\[
N_{26}(r) = \{r + (\Delta x, \Delta y, \Delta z): \Delta x,\Delta y,\Delta z \in \{-1,0,1\},\ (\Delta x,\Delta y,\Delta z) \neq (0,0,0)\}.
\]

The configured neighborhood is denoted \(N(r)\).

## 2. Empty-neighbor set

For occupancy map \(O_t\), the empty local target set for cell \(i\) is

\[
E_i(t) = \{r \in N(r_i(t)) : r \notin \operatorname{dom}(O_t)\}.
\]

If \(|E_i(t)|=0\), local division placement and parent migration cannot move into a neighboring site.

## 3. Uniform local daughter placement

For `daughter_placement_mode = uniform_empty_neighbor`, the daughter target is sampled uniformly:

\[
r_j(t) \sim \operatorname{Uniform}(E_i(t)).
\]

This placement is used when distant seeding is not triggered or does not find a target.

## 4. Surface-biased local daughter placement

For `daughter_placement_mode = surface_biased`, the simulator first computes the current lesion centroid for lesion \(\ell\):

\[
\mu_\ell(t) = \frac{1}{|C_\ell(t)|}\sum_{i \in C_\ell(t)} r_i(t),
\]

where

\[
C_\ell(t) = \{i \in C_t : \ell_i(t)=\ell\}.
\]

The candidate score is squared distance from the centroid:

\[
q(r) = \|r - \mu_\ell(t)\|^2.
\]

The best local candidates are

\[
E_i^*(t) = \{r \in E_i(t) : q(r)=\max_{u \in E_i(t)} q(u)\}.
\]

The daughter target is sampled uniformly from \(E_i^*(t)\):

\[
r_j(t) \sim \operatorname{Uniform}(E_i^*(t)).
\]

If no centroid is available, the implementation falls back to uniform local placement.

## 5. Parent migration

After death, division, and daughter mutation handling, the surviving parent cell may attempt local migration:

\[
M_i(t) \sim \operatorname{Bernoulli}(p_{\text{migrate}}).
\]

If \(M_i(t)=1\) and \(|E_i(t)|>0\), the migration target is sampled uniformly:

\[
r_i(t+1) \sim \operatorname{Uniform}(E_i(t)).
\]

The occupancy map is updated by removing the old coordinate and assigning the new coordinate:

\[
O_{t+1}(r_i(t)) \leftarrow \varnothing,
\]

\[
O_{t+1}(r_i(t+1)) \leftarrow i.
\]

Migration preserves cell, clone, lesion, phenotype, driver, and passenger identities:

\[
(c_i, \ell_i, a_i, d_i, m_i)\ \text{are unchanged by migration}.
\]
