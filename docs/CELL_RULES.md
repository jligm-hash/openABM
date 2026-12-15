# Cell Rules

This document defines the formal cell-level rules for the tumor growth agent-based model defined by this project.

## Purpose
The cell rules specify how individual tumor cells behave during each simulation step. These rules determine tumor growth, turnover, mutation accumulation, spatial spread, and clone evolution.

## 1. Cell state
Each living cell should carry at least the following state fields:

- `cell_id`
- `position`
- `clone_id`
- `lesion_id`
- `parent_id`
- `birth_step`
- `generation`
- `phenotype`
- `driver_count`
- `passenger_count`
- `alive`

## 2. Supported phenotypes
The first implementation should support two phenotypes:

- `neutral`
- `advantaged`

The phenotype determines how division or fitness-related behavior is evaluated.

## 3. Spatial assumptions
- each occupied lattice coordinate contains at most one living cell
- cell interaction is local
- cells can only divide or migrate into valid unoccupied neighboring sites
- neighborhood selection depends on the configured spatial rule

## 4. Per-step process order
For each active cell in a simulation step, evaluate in this order:

1. death
2. birth / division
3. mutation
4. migration

This order is the recommended first-version default because it is explicit, easy to test, and consistent with the simulation loop design.

## 5. Death rule
A living cell may die with probability `p_death` during a simulation step.

If death occurs:
- mark the cell as not alive
- remove the cell from lattice occupancy
- do not evaluate birth, mutation, or migration for that cell in the same step

## 6. Birth / division rule
A living cell that survives death evaluation may attempt division with probability `p_birth`, modified if needed by phenotype-specific fitness.

### Neutral cells
- divide with baseline probability `p_birth`

### Advantaged cells
- divide with probability derived from `p_birth` and `selection_coefficient`
- recommended first-version form:
  - `p_birth_advantaged = p_birth * (1 + selection_coefficient)`

### Spatial constraint
Division succeeds only if at least one valid empty neighboring site exists.

If division succeeds:
- create a daughter cell
- place the daughter in a selected target position
- set daughter lineage fields from the parent before mutation is applied
- inherit the parent lesion identity unless the division event founds a new lesion

If division fails because no valid target exists:
- no daughter cell is created
- the parent remains alive in place

## 7. Mutation rule
Mutation is evaluated only when division succeeds.

### Passenger mutation
- assign passenger mutations according to the configured passenger model
- first-version default: Poisson-based passenger mutation count
- passenger mutations increase lineage burden but do not directly change phenotype

### Driver mutation
- with probability `p_driver`, division may produce a driver mutation
- a driver mutation increases `driver_count`
- a driver mutation may create a new clone identity or update clone lineage metadata
- if a driver mutation changes the cell's fitness class, the resulting daughter or affected lineage becomes `advantaged`

## 8. Clone inheritance rule
On successful division:
- the daughter inherits the parent clone identity unless a driver mutation changes it
- the daughter inherits lineage metadata from the parent before any new mutation event is applied
- if a new driver mutation occurs, clone registry or lineage metadata must be updated consistently

## 9. Lesion inheritance rule
On successful division:
- the daughter inherits the parent `lesion_id` by default
- if distant seeding is triggered, the daughter receives a new `lesion_id`
- new lesion creation must record lesion lineage metadata including the parent lesion and founder identifiers
- the first founder cell defines the primary lesion

## 10. Migration rule
A living cell may attempt migration with probability `p_migrate`.

Migration succeeds only if:
- migration is enabled by the parameter set
- a valid empty neighboring site exists

If migration succeeds:
- move the cell from its current position to the chosen target position
- update lattice occupancy accordingly

If migration fails:
- the cell remains in place

## 11. Invariants
At all times, the simulation should preserve these rules:

- no two living cells occupy the same position
- every occupied site maps to exactly one living cell
- every living cell has a valid position
- dead cells do not remain in occupancy
- clone references remain valid after mutation and division updates
- lesion references remain valid after local growth and distant seeding updates

## 12. First-version simplification
The first implementation should avoid unnecessary biological complexity. Do not add necrosis, treatment response, nutrient fields, or multi-compartment ecology until the baseline engine is working and testable.
