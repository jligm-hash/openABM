---
name: tumor-abm-rule-designer
description: Help define tumor-cell types, mutation behavior, spatial rules, and progression logic for an agent-based tumor model.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Rule Designer

Use this skill when the user wants to define or refine the biological and computational rules of a tumor growth simulation.

## Goals
- Define the cell state cleanly.
- Specify division, death, mutation, and neighborhood rules.
- Keep rules simple in the first implementation and extensible later.

## Rule checklist
For each model, define:
- cell types or phenotypes
- state fields stored per cell
- lattice or space assumptions
- division constraints
- death or turnover behavior
- driver and passenger mutation logic
- clone inheritance logic
- stopping conditions

## Preferred first-version defaults
- neutral and advantaged phenotypes
- per-step division probability
- per-step death probability
- driver mutation with selection coefficient
- 6-neighbor or 26-neighbor lattice growth
- snapshots at fixed intervals

## Guidance
- Prefer clear, testable rules over biologically ambitious but unstable first drafts.
- Add complexity only when the current outputs justify it.
- Keep the rules consistent with the design documents and the current experiment goal.
