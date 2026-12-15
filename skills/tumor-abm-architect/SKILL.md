---
name: tumor-abm-architect
description: Design the structure of a tumor growth agent-based model, including simulation phases, modules, inputs, outputs, and extension points.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Architect

Use this skill when the user wants to plan or scaffold a tumor growth agent-based model in Python.

## Goals
- Define the simulation process clearly.
- Separate model, space, engine, analysis, and UI responsibilities.
- Keep the implementation aligned with the reference design documents in `docs/`.
- Prefer modular Python code over monolithic research scripts.

## Default workflow
1. Identify the closest reference pattern in the design documents.
2. Define the simulation phases:
   - initialization
   - time-step update
   - mutation and clone updates
   - sampling / snapshot
   - termination
   - postprocessing
3. Define the main modules and their file responsibilities.
4. Keep the first version minimal and executable.
5. If a web UI is requested, keep it thin and separate from the simulation core.

## Modeling guidance
- Prefer explicit state objects.
- Prefer sparse 3D occupancy for early Python implementations.
- Reuse concepts from the example files without copying their single-file structure.
- Keep room for later extensions like metastasis, ABC summaries, and calibration workflows.
