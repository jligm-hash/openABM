# Formal Simulation Loop

This document defines the formal simulation loop for the tumor growth agent-based model defined by this project.

## 1. Parameter definition
Before simulation starts, define a parameter set `P` containing:

### Spatial settings
- lattice mode
- neighborhood mode (`6` or `26`)
- migration rule

### Kinetic rates
- birth rate `p_birth`
- death rate `p_death`
- mutation rate `p_mut`
- migration rate `p_migrate`

### Evolutionary settings
- driver mutation probability
- passenger mutation probability or count model
- selection coefficient

### Control settings
- random seed
- snapshot interval
- maximum simulation steps
- maximum tumor size
- termination rule

## 2. State initialization
Initialize simulation state `S`:

- create the first tumor cell
- place it at the origin or initial seed position
- initialize lattice occupancy
- initialize clone / lineage registry
- initialize step counter `t = 0`
- initialize output containers for snapshots and summary statistics

## 3. Simulation step
For each cycle, perform one discrete update step.

### 3.1 Select active cells
- collect the current living cells
- choose update order, typically randomized each step

### 3.2 Apply cell processes
For each active cell, evaluate in this order:

1. **death**
   - cell may die with probability `p_death`
   - if death occurs, remove the cell from occupancy and skip remaining actions for that cell

2. **birth / division**
   - if the cell survives, evaluate division with probability `p_birth`
   - division can occur only if a valid neighboring site is available under the spatial rule

3. **mutation**
   - if division occurs, assign mutation events to daughter and/or parent lineage
   - update clone identity and fitness state if a driver mutation occurs

4. **migration**
   - evaluate movement with probability `p_migrate`
   - migration can occur only if a valid target site is available
   - update occupancy after movement

### 3.3 Update derived state
After all active cells are processed:

- update total cell count
- update clone counts
- update phenotype counts
- update spatial bounds or tumor radius if needed

## 4. Snapshot and output
At every snapshot interval, record:

- current step `t`
- total living cell count
- neutral / selected cell counts
- clone counts
- spatial occupancy summary
- optional slice or 3D visualization data

## 5. Termination check
After each step, test whether any termination condition is met:

- `t >= max_steps`
- total cell count `>= max_cells`
- no living cells remain
- no further valid expansion is possible
- optional biological endpoint is reached

If no termination rule is satisfied, increment `t` and continue.

## 6. Finalization
When termination occurs:

- stop the simulation loop
- assemble final outputs
- return simulation result object, summary statistics, and visualization-ready data

## Compact loop form

```text
define parameters P
initialize state S
t = 0

while not terminated(S, P, t):
    active_cells = select_cells(S)
    for cell in active_cells:
        if death(cell, P):
            remove(cell, S)
            continue
        if birth(cell, P, S):
            daughter = divide(cell, S)
            mutate(cell, daughter, P, S)
        if migrate(cell, P, S):
            move(cell, S)
    update_state(S)
    record_snapshot_if_needed(S, t)
    t = t + 1

finalize_outputs(S)
```

## Recommended process order
For the first version, the recommended per-cell order is:

**death → birth/division → mutation → migration**

This keeps the model clear and stable for implementation.

## Reference alignment
This structure is informed by public spatial tumor-evolution models, in particular the open-source SCIMET simulation code (https://github.com/cancersysbio/SCIMET). The loop follows the same general pattern: discrete steps, randomized cell order, local division and death, and mutation recorded during division.

No third-party source code is copied into this repository. The shared ideas are the simulation phases and process order described above; the equations and rules here are written independently.
