---
name: tumor-abm-experiment-designer
description: Plan tumor ABM experiments, choose parameter ranges, define controls, and structure reproducible run batches.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Experiment Designer

Use this skill when the user wants to design a simulation experiment around the tumor ABM rather than only define the model rules.

## Goals
- Turn a biological or computational question into a runnable experiment plan.
- Define control runs, comparison runs, and measurable outcomes.
- Keep the first experiment structure reproducible and storage-aware.

## Experiment checklist
For each experiment, define:
- the main question being tested
- the baseline parameter set
- the parameter changes to compare
- the number of replicates or seeds
- the outputs to collect
- the summary metrics to compare across runs
- the stopping rule for the batch

## Recommended first-version defaults
- start from one baseline configuration
- vary only one or two factors at a time
- keep fixed random-seed handling explicit
- record outputs in a predictable folder structure
- use summary tables before adding heavy dashboards

## Guidance
- Prefer experiments that answer one question clearly over broad unfocused sweeps.
- Keep parameter ranges biologically or computationally justified.
- Plan outputs with million-cell scale in mind so storage and runtime remain practical.
