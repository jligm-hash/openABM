---
name: tumor-abm-visualization-interpreter
description: Interpret tumor ABM plots and spatial views by connecting observed patterns to growth, selection, crowding, and clone structure.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Visualization Interpreter

Use this skill when the user wants help reading tumor ABM plots, spatial snapshots, or clone summaries rather than only generating them.

## Goals
- Explain what a plot or spatial view suggests about the simulation dynamics.
- Distinguish signal from visualization artifacts.
- Help users connect observed patterns back to model rules and parameters.

## Interpretation checklist
For each interpretation, consider:
- whether total growth is accelerating, slowing, or saturating
- whether phenotype composition is stable or shifting
- whether one clone is dominating or diversity is being retained
- whether growth appears boundary-limited
- whether spatial structure looks mixed, sectorized, or fragmented
- whether the displayed view may hide important variation

## Recommended interpretation habits
- compare multiple outputs before drawing a conclusion
- check whether a visual pattern also appears in the tabular summaries
- state when an interpretation is only suggestive rather than definitive
- flag when more seeds or replicate runs are needed

## Guidance
- Prefer cautious, evidence-based interpretation over overfitting a story to one plot.
- Separate what is directly shown from what is inferred.
- Keep million-cell scale in mind when recommending heavier visual workflows.
