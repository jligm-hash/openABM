# Skills

Distributable agent skills for tumor agent-based modeling (ABM) work.

Each subfolder is one installable skill. Copy it into a project's skills directory (for Claude Code, `.claude/skills/`) and keep the `SKILL.md` file inside the copied folder.

## Skills

| Skill | Purpose |
| --- | --- |
| `tumor-abm-architect` | Design the structure of a tumor growth ABM: phases, modules, inputs, outputs, extension points |
| `tumor-abm-rule-designer` | Define cell types, mutation behavior, spatial rules, and progression logic |
| `tumor-abm-visualizer` | Turn simulation outputs into growth curves, slice plots, and 3D views |
| `tumor-abm-gif-visualizer` | Generate animated GIFs from simulation outputs |
| `tumor-abm-experiment-designer` | Plan experiments, parameter ranges, controls, and reproducible run batches |
| `tumor-abm-parameter-sweeper` | Design efficient parameter sweeps with batching and seed strategy |
| `tumor-abm-summary-analyzer` | Define summary statistics and postprocessing views for run comparison |
| `tumor-abm-visualization-interpreter` | Connect observed spatial and growth patterns to model mechanisms |
| `tumor-abm-abc-calibration-designer` | Plan ABC and calibration workflows: priors, summaries, acceptance, reproducibility |

## Skill format

Every skill is a folder containing a `SKILL.md` file with YAML front matter:

```yaml
---
name: tumor-abm-architect
description: Design the structure of a tumor growth agent-based model.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---
```

The `description` field controls when the agent loads the skill, so keep it specific and action-oriented.

## Using the skills together

The skills are designed to compose:

- **Design:** `tumor-abm-architect` → `tumor-abm-rule-designer`
- **Run:** `tumor-abm-experiment-designer` → `tumor-abm-parameter-sweeper`
- **Inspect:** `tumor-abm-visualizer` → `tumor-abm-gif-visualizer` → `tumor-abm-summary-analyzer` → `tumor-abm-visualization-interpreter`
- **Calibrate:** `tumor-abm-abc-calibration-designer`

See the repository [README](../README.md) for installation instructions and the [design documents](../docs/) for the model specifications the skills assume.
