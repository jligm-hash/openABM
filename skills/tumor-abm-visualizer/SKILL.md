---
name: tumor-abm-visualizer
description: Turn tumor ABM simulation outputs into growth curves, slice plots, 3D views, and user-facing exploration workflows.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Visualizer

Use this skill when the user wants to visualize tumor growth simulation outputs or design a user-facing exploration page.

## Goals
- Present simulation outputs in a form that helps users understand dynamics and spatial structure.
- Keep visualization logic separate from the simulation engine.
- Support both quick plots and future interactive interfaces.

## Recommended outputs
- tumor size vs time
- phenotype composition over time
- clone counts or clone fractions
- 2D slices across x, y, or z axes
- 3D scatter or point-cloud views
- exportable summary tables

## UI guidance
- Put controls in a sidebar or a compact input panel.
- Keep simulation execution separate from rendering.
- Verify that counts shown in plots match the simulation state.
- Prefer simple views first, then add more advanced 3D tooling if needed.

## Interpretation guidance
When presenting results, explain:
- what changed over time
- whether selection appears visible
- whether growth is boundary-limited
- which outputs are raw counts versus derived summaries
