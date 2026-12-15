# Termination Rules

This document defines the formal termination rules for the tumor growth agent-based model defined by this project.

## Purpose
Termination rules determine when a simulation run stops. They prevent uncontrolled runtime, define biological endpoints, and make simulation outputs comparable across runs.

## 1. Core termination principles
A simulation should stop when at least one configured stopping condition becomes true.

The first implementation should support simple, explicit, testable stopping conditions.

## 2. Required stopping conditions

### 2.1 Maximum step limit
Stop the simulation when:
- `current_step >= max_steps`

This is the primary runtime control and should always be available.

### 2.2 Maximum tumor size limit
Stop the simulation when:
- `living_cell_count >= max_cells`

This prevents uncontrolled growth and defines a useful biological or computational endpoint.

### 2.3 Extinction
Stop the simulation when:
- `living_cell_count == 0`

This indicates complete loss of the tumor population.

### 2.4 No available expansion
Stop the simulation when:
- no living cell can successfully divide or migrate under the current rules

This condition is useful when the tumor becomes spatially trapped or fully blocked under the lattice constraints.

## 3. Termination evaluation timing
Termination should be checked after each simulation step, after state updates and snapshot handling are complete.

Recommended order:
1. process active cells
2. update derived state
3. record snapshot if needed
4. evaluate termination conditions
5. continue or stop

## 4. Termination mode
The simulation configuration should allow one or more termination rules to be active at once.

Recommended first-version form:
- `termination_mode` contains a list or set of active rules

Example:
- `termination_mode = {max_steps, max_cells, extinction}`

## 5. Required first-version default
The recommended default first-version stopping rule set is:

- `max_steps`
- `max_cells`
- `extinction`

The `no_available_expansion` rule can be enabled once the spatial engine is stable.

## 6. Finalization after termination
When a termination condition is met:
- stop the simulation loop
- preserve the final state
- compute final summaries
- return the final result object
- annotate or record the reason for termination

## 7. Recommended termination reason tracking
Each simulation run should record a termination reason, such as:

- `max_steps_reached`
- `max_cells_reached`
- `extinction`
- `no_available_expansion`

This helps interpret simulation outputs and compare experiment runs.

## 8. Design note
Termination rules should remain deterministic and explicit. Avoid hidden stopping logic or biologically vague endpoints in the first implementation. The model should stop because a clearly defined computational or biological rule has been met.
