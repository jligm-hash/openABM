# Parameters

This document defines the formal parameter set for the tumor growth agent-based model defined by this project.

## Purpose
The parameter set controls the biological behavior, spatial behavior, and runtime behavior of the simulation. A complete simulation run should be reproducible from a single parameter object or configuration file.

## Parameter groups

### 1. Spatial parameters
These parameters define the spatial structure of the model.

- `space_mode`
  - defines the spatial representation
  - first-version default: `sparse_3d_lattice`

- `neighborhood_mode`
  - defines the allowed neighboring positions for interaction or movement
  - allowed values: `von_neumann_6`, `moore_26`
  - first-version default: `moore_26`

- `origin_position`
  - initial coordinate of the founding tumor cell
  - first-version default: `(0, 0, 0)`

- `migration_mode`
  - defines how a cell chooses a movement target
  - first-version default: `local_empty_neighbor`

- `daughter_placement_mode`
  - defines how a daughter cell chooses a local placement target after division
  - allowed values: `uniform_empty_neighbor`, `surface_biased`
  - first-version default: `uniform_empty_neighbor`

### 2. Kinetic parameters
These parameters define the per-step cell behavior.

- `p_birth`
  - probability that a living cell attempts division during one simulation step

- `p_death`
  - probability that a living cell dies during one simulation step

- `p_migrate`
  - probability that a living cell attempts migration during one simulation step

- `p_mut`
  - baseline mutation rate associated with a successful division event

### 3. Evolutionary parameters
These parameters define mutation and selection behavior.

- `p_driver`
  - probability that a successful division produces a driver mutation

- `passenger_model`
  - defines how passenger mutations are assigned
  - examples: `bernoulli`, `poisson`
  - first-version default: `poisson`

- `selection_coefficient`
  - fitness advantage applied to advantaged cells
  - used to modify division probability or another defined fitness-related process

- `initial_phenotype`
  - phenotype of the founding cell
  - first-version default: `neutral`

- `enable_metastasis`
  - enables rare distant lesion founding during successful division events
  - first-version default: `False`

- `p_seed_lesion`
  - probability that a qualifying division event produces a daughter in a distant new lesion rather than a local daughter placement
  - first-version default: `0.0`

- `surface_seeding_only`
  - when enabled, only cells with at least one empty neighbor may found a distant lesion
  - first-version default: `True`

- `min_driver_count_for_seeding`
  - minimum number of driver events required before a cell can found a distant lesion
  - first-version default: `0`

- `seeding_distance`
  - target offset used when proposing a new lesion founder position outside the currently occupied tumor bounds
  - first-version default: `8`

- `seeding_retry_limit`
  - maximum number of attempts used to find an empty distant founder position
  - first-version default: `16`

### 4. Simulation control parameters
These parameters define execution limits and reproducibility.

- `random_seed`
  - fixed seed for reproducible runs

- `snapshot_interval`
  - number of steps between recorded simulation snapshots

- `max_steps`
  - maximum number of simulation cycles

- `max_cells`
  - maximum allowed tumor cell count before forced termination

- `termination_mode`
  - defines which stopping conditions are active
  - may include one or more of:
    - `max_steps`
    - `max_cells`
    - `extinction`
    - `no_available_expansion`

## Required first-version parameter set
The minimum parameter set for the first implementation is:

- `space_mode = sparse_3d_lattice`
- `neighborhood_mode = moore_26`
- `origin_position = (0, 0, 0)`
- `migration_mode = local_empty_neighbor`
- `daughter_placement_mode = uniform_empty_neighbor`
- `p_birth`
- `p_death`
- `p_migrate`
- `p_mut`
- `p_driver`
- `passenger_model = poisson`
- `selection_coefficient`
- `initial_phenotype = neutral`
- `enable_metastasis = False`
- `p_seed_lesion = 0.0`
- `surface_seeding_only = True`
- `min_driver_count_for_seeding = 0`
- `seeding_distance = 8`
- `seeding_retry_limit = 16`
- `random_seed`
- `snapshot_interval`
- `max_steps`
- `max_cells`
- `termination_mode`

## Parameter object requirement
The simulation implementation should collect all run settings into a single parameter object such as `SimulationConfig`, so that:

- runs are reproducible
- the UI can present a clean control panel
- presets can be saved and compared
- experiments can be repeated without hidden state

## Design note
The first implementation should keep the parameter set small and explicit. The current metastasis controls are intentionally narrow: they only support surface-biased local placement and rare distant lesion founding on the existing single sparse lattice. Broader ecological or treatment-related parameters should be added only after the core engine is stable.
