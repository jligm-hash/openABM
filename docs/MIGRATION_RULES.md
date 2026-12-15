# Migration Rules

This document defines the formal migration rules for the tumor growth agent-based model defined by this project.

## Purpose
Migration rules determine how cells move through space during tumor growth. Migration affects tumor morphology, spatial spread, and the opportunity for clones to occupy new regions.

The first implementation should keep migration explicit and easy to test while distinguishing ordinary parent-cell movement from the new metastasis-style daughter placement rules.

## 1. Migration timing
Migration is evaluated during each simulation step after death, division, and mutation processing for a cell.

Recommended per-cell process order:
- death
- birth / division
- mutation
- migration

This keeps movement separate from lineage creation and reduces ambiguity.

## 2. Migration probability
A living cell may attempt movement with probability:
- `p_migrate`

If migration is disabled, `p_migrate = 0`.

## 3. Migration space rule
Migration may occur only if a valid empty neighboring site exists.

The set of valid neighboring sites is defined by:
- `neighborhood_mode`
  - `von_neumann_6`
  - `moore_26`

The first-version default should be:
- `moore_26`

This is consistent with the example spatial model direction and supports isotropic local movement.

## 4. Migration target rule
When migration is attempted and one or more empty valid neighboring sites exist, choose one target according to the configured migration mode.

### Recommended first-version default
- `migration_mode = local_empty_neighbor`

Under this mode:
- identify all valid empty neighboring positions
- choose one target uniformly at random
- move the cell to that target

## 5. Daughter placement rule
Division and parent migration are separate processes.

### Local daughter placement
The daughter placement rule is controlled by:
- `daughter_placement_mode`

Recommended supported modes:
- `uniform_empty_neighbor`
  - choose a local empty neighboring site uniformly at random
- `surface_biased`
  - choose a local empty neighboring site that increases distance from the current lesion centroid when possible

The surface-biased mode is a minimal approximation of lesion-front expansion and is applied only to daughter placement, not to parent migration.

## 6. Distant lesion seeding rule
When metastasis support is enabled, a successful division event may found a new lesion instead of placing the daughter locally.

This behavior is controlled by:
- `enable_metastasis`
- `p_seed_lesion`
- `surface_seeding_only`
- `min_driver_count_for_seeding`
- `seeding_distance`
- `seeding_retry_limit`

Recommended first-version behavior:
- evaluate distant seeding only for the dividing parent cell
- if distant seeding succeeds, place the daughter at a distant empty coordinate outside the currently occupied lesion bounds
- assign the daughter a new `lesion_id`
- record the parent lesion and founder metadata in the lesion registry
- treat distant seeding as an alternative daughter-placement outcome, not as an extra birth event

## 7. Migration success and failure
### Success
Migration succeeds when:
- the cell is alive
- migration is attempted
- at least one valid empty neighboring site exists

If migration succeeds:
- remove the cell from its current lattice position
- place the cell at the target position
- update occupancy state immediately or through a consistent step-update mechanism

### Failure
Migration fails when:
- the migration event is not triggered by probability
- no valid empty neighboring site exists
- migration is disabled

If migration fails:
- the cell remains in its current position

## 8. Interaction with division
Migration must not create duplicate occupancy or ambiguity with division.

Recommended first-version rule:
- if a cell has already produced a daughter during the current step, the parent may still migrate if the model explicitly allows it
- however, the implementation should choose one clear rule and apply it consistently

### Recommended first-version default
Allow migration after division for the surviving parent cell only, not for the newly created daughter during the same step.

This keeps the update logic simple and deterministic.

## 9. Interaction with lineage
Migration does not change lineage identity directly.

Migration should:
- preserve `cell_id`
- preserve `clone_id`
- preserve `lesion_id` for ordinary parent-cell movement
- preserve mutation and phenotype state
- change only spatial position and any derived spatial summaries

## 10. Migration invariants
At all times, the migration system should preserve these rules:

- no two living cells occupy the same coordinate
- movement only targets valid lattice positions
- occupancy is updated consistently after movement
- migration does not change clone or mutation identity
- ordinary parent migration does not create a new lesion
- dead cells do not migrate

## 11. First-version simplification
The first implementation should avoid:
- long-range dispersal
- pushing-based displacement cascades
- force-based mechanics
- chemotaxis
- phenotype-specific movement programs beyond a single probability parameter

These can be added later if needed.

## 12. Recommended first-version behavior summary
For each living cell after death handling:
1. evaluate division with phenotype-adjusted birth probability
2. if division succeeds, attempt distant lesion seeding when metastasis is enabled and the parent qualifies
3. otherwise place the daughter locally using the configured daughter placement mode
4. apply mutation to the daughter and update clone or lesion lineage metadata if needed
5. evaluate parent migration with probability `p_migrate`
6. if a valid local movement target exists, move the parent cell and update occupancy

## 13. Design note
Migration should remain optional and parameter-controlled. The first goal is to support a stable local movement rule that can influence tumor shape without making the engine difficult to validate.
