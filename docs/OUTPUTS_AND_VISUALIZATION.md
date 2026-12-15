# Outputs and Visualization

This document defines the formal output and visualization specification for the tumor growth agent-based model defined by this project.

## Purpose
The output layer should make the simulation interpretable at three levels:

1. **population dynamics**
   - how tumor size and composition change over time
2. **spatial structure**
   - how cells occupy 3D space through time
3. **evolutionary history**
   - how clones and mutation lineages emerge from cell division and mutation events

The first implementation should support growth curves, 3D spatial coordinate exports, and mutation-based lineage outputs, while keeping storage use manageable.

## 1. Output classes
The simulation should produce three output classes:

- **summary outputs**
  - compact tables for growth and composition
- **spatial outputs**
  - 3D coordinate snapshots or sampled trajectories
- **lineage outputs**
  - mutation-informed clone and ancestry information

## 2. Growth-curve outputs
Growth-curve outputs are required in the first version.

### Required fields per recorded time point
- `step`
- `living_cell_count`
- `neutral_cell_count`
- `advantaged_cell_count`
- `clone_count`
- `lesion_count`
- `new_birth_count`
- `new_death_count`
- `new_migration_count`
- `new_driver_mutation_count`
- `new_passenger_mutation_count`

### Recommended file
- `growth_curve.csv`

### Purpose
This file should support:
- tumor size vs time plots
- phenotype composition plots
- event-rate inspection over time
- validation against the simulation state

## 3. 3D spatial outputs
The first version should support 3D spatial coordinate output over time.

### Core representation
Each recorded cell entry should include:
- `step`
- `cell_id`
- `clone_id`
- `lesion_id`
- `phenotype`
- `x`
- `y`
- `z`
- `driver_count`
- `passenger_count`

### Recommended snapshot file
- `spatial_snapshot_step_<N>.csv`

This file stores the full spatial state for a selected step.

Each snapshot row should retain lesion identity so downstream tools can distinguish primary and seeded lesions without reconstructing them from coordinates alone.

### Optional combined trajectory file
- `spatial_trajectory.csv`

This file stores multiple recorded steps in one CSV table. It is useful for analysis but may become too large for long simulations.

## 4. Storage-aware spatial export policy
Because full 3D trajectories can become very large, spatial output should be configurable.

### Recommended export modes

#### Mode A: snapshot-only
- export only selected steps
- recommended for large runs
- default first-version mode

#### Mode B: interval trajectory
- export every `k` steps into one combined file
- useful for time-lapse reconstruction

#### Mode C: final-state only
- export only the final tumor configuration
- useful for quick runs or storage-limited cases

### Recommended export parameters
- `spatial_export_mode`
- `spatial_export_interval`
- `spatial_export_max_cells`
- `spatial_export_include_final_state`

### Recommended first-version default
- export snapshot CSVs every snapshot interval
- skip full trajectory export unless explicitly enabled

## 5. Alternative storage strategies
To reduce storage pressure, the implementation may support one or more of these strategies:

### 5.1 Cell subsampling
- export only a random sample of cells when tumor size exceeds a threshold
- preserve full summary outputs even when spatial subsampling is used

### 5.2 Surface-only export
- export only surface or boundary cells for visualization
- useful for large tumors when dense interior coordinates are less informative

### 5.3 Clone-aggregated spatial summaries
- export counts or centroids by clone instead of every cell
- useful for lineage-aware visualization at lower storage cost

### 5.4 Final-state compression by snapshot choice
- prefer fewer complete snapshots over a massive all-step trajectory file

## 6. Visualization requirements

### 6.1 Growth curve visualization
Required plots:
- total tumor size vs step
- neutral vs advantaged counts vs step
- clone count vs step

These plots should be available both in the future UI and from exported CSV files.

### 6.2 3D spatial visualization
Required spatial visualizations:
- 3D scatter or point-cloud view of cells
- coloring by phenotype or clone
- ability to inspect one chosen snapshot step

Optional later visualizations:
- time-lapse animation across snapshots
- surface-only rendering
- density view or voxelized occupancy map

### 6.3 2D slice visualization
Recommended 2D views:
- x-slice
- y-slice
- z-slice

These are useful alternatives when 3D rendering is too heavy or when users need simpler inspection.

## 7. Lineage outputs
The model should support lineage outputs based on mutation information.

### Lineage goal
A user should be able to trace how a cell or clone descends from earlier mutation events.

This follows the lineage reconstruction approach used in public spatial tumor models such as the open-source SCIMET project (https://github.com/cancersysbio/SCIMET), where mutation ancestry can be traced from recorded mutation events.

### Required lineage information per cell or clone
- `cell_id` or `clone_id`
- `parent_id` or `parent_clone_id`
- `mutation_label` or latest mutation identifier
- `driver_count`
- `passenger_count`
- phenotype state

### Recommended lineage files

#### Clone table
- `clone_table.csv`

#### Lesion table
- `lesion_table.csv`

Recommended fields:
- `clone_id`
- `parent_clone_id`
- `birth_step`
- `phenotype`
- `driver_count`
- `passenger_count`
- `cell_count_at_final_state`

Recommended lesion-table fields:
- `lesion_id`
- `parent_lesion_id`
- `founder_cell_id`
- `founder_clone_id`
- `birth_step`
- `seed_position_x`
- `seed_position_y`
- `seed_position_z`
- `is_primary`

#### Mutation lineage table
- `mutation_lineage.csv`

Recommended fields:
- `mutation_id`
- `parent_mutation_id`
- `clone_id`
- `step_created`
- `mutation_type`

#### Cell lineage snapshot table
- `cell_lineage_step_<N>.csv`

Recommended fields:
- `step`
- `cell_id`
- `clone_id`
- `latest_mutation_id`
- `parent_id`
- `phenotype`

## 8. Lineage reconstruction rule
The simulation should store enough mutation metadata to reconstruct ancestry later, even if full lineage expansion is not rendered in the UI by default.

Recommended first-version design:
- maintain a mutation registry
- maintain parent links for clones
- allow reconstruction of mutation ancestry from stored identifiers

This is better than storing only final clone labels, because it preserves the evolutionary path needed for later analysis.

## 9. Recommended output bundle for the first implementation
The first stable version should produce:

- `growth_curve.csv`
- `clone_table.csv`
- `lesion_table.csv`
- selected `spatial_snapshot_step_<N>.csv` files
- optional `cell_lineage_step_<N>.csv` files
- optional final-state 3D scatter data for the UI

This gives a practical balance between interpretability and storage use.

## 10. Alignment with public reference models
This output design is consistent with public spatial tumor simulations:

### Spatial coordinate export
Public C++ and Python spatial tumor simulators commonly export cell positions per snapshot as plain coordinate tables or point-cloud files, which can be reloaded for 3D plotting. This document defines its own file schema rather than importing one from another project.

### Mutation lineage logic
The open-source SCIMET project (https://github.com/cancersysbio/SCIMET) records mutation ancestry as chained labels so that lineage can be reconstructed downstream. This document adopts the same general idea but specifies an independent, explicit output format.

### Summary outputs
These models also write compact summary tables for downstream analysis rather than relying only on direct visualization.

## 11. Design note
The first implementation should prioritize outputs that are:
- easy to validate
- easy to load into Python and plotting tools
- not excessively large
- compatible with future interactive visualization

For this reason, CSV snapshots plus compact summary tables are the recommended default, with full trajectory export treated as optional.