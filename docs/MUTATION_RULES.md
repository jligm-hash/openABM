# Mutation Rules

This document defines the formal mutation rules for the tumor growth agent-based model defined by this project.

## Purpose
Mutation rules determine how genetic variation is introduced during tumor growth, how that variation affects clone identity, and how mutation history can be used to reconstruct lineage relationships.

The first implementation should keep mutation logic explicit, conservative, and compatible with later lineage analysis.

## 1. Mutation timing
Mutation is evaluated only when a successful cell division occurs.

This means:
- no mutation is assigned to cells that do not divide
- no mutation is assigned when division fails because of spatial constraints
- mutation events are tied to lineage propagation through reproduction

## 2. Mutation categories
The first implementation should distinguish two categories of mutation:

### 2.1 Passenger mutations
Passenger mutations:
- do not directly change cell fitness in the first version
- contribute to lineage burden and evolutionary history
- are used for lineage and clone interpretation

### 2.2 Driver mutations
Driver mutations:
- may alter clone identity
- may increase cell fitness
- may shift phenotype from `neutral` to `advantaged`
- should be rare relative to passenger mutations

## 3. Mutation rates
The simulation parameter set should define:

- `p_mut`
  - baseline mutation rate associated with a successful division event

- `p_driver`
  - probability that a successful division includes a driver mutation event

- `passenger_model`
  - defines how passenger mutation counts are generated
  - recommended first-version default: `poisson`

## 4. Passenger mutation rule
After a successful division, passenger mutations are assigned according to the configured passenger model.

### Recommended first-version default
Use a Poisson-based passenger mutation count.

A successful division event produces:
- zero or more passenger mutations
- mutation identifiers that can be stored in a registry or lineage structure

Passenger mutations should:
- increment the passenger burden of the affected lineage
- be recorded in mutation metadata
- not change phenotype directly in the first implementation

## 5. Driver mutation rule
After a successful division, evaluate whether a driver mutation occurs.

### Driver event behavior
If a driver mutation occurs:
- assign a new driver mutation identifier
- increment `driver_count`
- update clone or lineage metadata
- assign or confirm the `advantaged` phenotype for the affected lineage
- apply the configured selection effect in future simulation steps

## 6. Clone update rule
Mutation handling must remain consistent with clone tracking.

### Without driver mutation
- daughter inherits the parent clone identity
- mutation history extends within the same clone lineage

### With driver mutation
- daughter may become the founder of a new clone
- the new clone should retain a parent link to the originating clone
- clone metadata must record the step of origin and mutation cause

## 7. Mutation registry requirement
The implementation should maintain a mutation registry or equivalent lineage structure.

The registry should support:
- unique mutation identifiers
- parent mutation references where applicable
- mutation type (`passenger` or `driver`)
- step created
- associated clone or lineage identity

This follows the mutation-lineage pattern used in public spatial tumor models such as the open-source SCIMET project (https://github.com/cancersysbio/SCIMET), where each new mutation is recorded as an event on a lineage rather than only as a per-cell counter.

## 8. Mutation assignment scope
The implementation should define clearly whether mutation events are assigned to:
- the daughter only
- the parent only
- both parent and daughter via lineage update logic

### Recommended first-version default
Assign new mutation events to the daughter lineage created during division.

This is simple, explicit, and easy to reason about in lineage reconstruction.

## 9. Mutation invariants
At all times, the mutation system should preserve these rules:

- every mutation identifier is unique
- every driver mutation is represented in clone or phenotype state
- mutation metadata remains linked to a valid lineage or clone
- lineage ancestry remains reconstructable from stored data
- mutation counts are never negative

## 10. First-version simplification
The first implementation should avoid:
- multiple driver classes with different fitness effects
- epistatic interactions
- treatment-induced mutation logic
- spatially varying mutation rates
- mutation repair or reversal logic

These can be added later if needed.

## 11. Recommended first-version behavior summary
For each successful division:
1. create daughter cell
2. assign passenger mutations using the configured passenger model
3. evaluate driver mutation using `p_driver`
4. if driver occurs, create or update clone identity and mark lineage as advantaged
5. store mutation metadata for later lineage reconstruction

## 12. Design note
Mutation handling should support both biological interpretation and downstream visualization. Even if the UI does not show full mutation trees at first, the simulation should preserve enough structured information to recover lineage relationships later.
