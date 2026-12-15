---
name: tumor-abm-parameter-sweeper
description: Design efficient parameter sweeps for tumor ABM runs, including ranges, batching, seed strategy, and output organization.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Parameter Sweeper

Use this skill when the user wants to explore how tumor ABM behavior changes across parameter values or small parameter grids.

## Goals
- Define efficient and interpretable parameter sweeps.
- Avoid wasteful batch designs that produce more runs than insight.
- Keep sweep outputs organized for later comparison.

## Sweep checklist
For each sweep, define:
- which parameters will vary
- the exact values or ranges
- the number of seeds per condition
- the output directory structure
- the metrics used to compare conditions
- the total expected run count
- whether the sweep is feasible at the target scale

## Recommended first-version defaults
- prefer one-dimensional sweeps before full grids
- use a small number of carefully chosen values
- keep seeds separate from parameter choices
- aggregate derived metrics after runs complete
- estimate total runtime and storage before launching

## Guidance
- Prefer small interpretable sweeps over combinatorial explosions.
- Treat speed and storage efficiency as default constraints for large runs.
- Make sure the sweep design supports fair comparisons across seeds and conditions.
