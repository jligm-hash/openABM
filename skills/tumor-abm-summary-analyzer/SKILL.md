---
name: tumor-abm-summary-analyzer
description: Define summary statistics and postprocessing views for tumor ABM runs so simulation batches can be compared efficiently.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM Summary Analyzer

Use this skill when the user wants to extract compact, comparable summaries from one run or many tumor ABM runs.

## Goals
- Turn raw simulation outputs into concise summary statistics.
- Support comparison across seeds, parameter sets, or model variants.
- Reduce the need to inspect every snapshot manually.

## Summary checklist
For each analysis, define:
- which raw outputs are required
- which derived metrics will be computed
- whether the metrics are per-run or batch-level
- how replicate variability will be shown
- which summaries need tables versus plots
- which outputs should be retained at million-cell scale

## Recommended first-version summaries
- final living cell count
- time to termination
- clone count over time
- neutral versus advantaged fractions
- top-clone sizes at the end of the run
- compact per-run summary tables

## Guidance
- Prefer summaries that support direct run-to-run comparison.
- Distinguish clearly between raw counts and derived ratios.
- Avoid analyses that require storing excessive intermediate detail unless the question truly depends on it.
