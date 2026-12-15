---
name: tumor-abm-abc-calibration-designer
description: Plan ABC and calibration workflows for tumor ABM experiments, including priors, summary statistics, acceptance criteria, and reproducible batch organization.
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Edit
  - Bash
disable-model-invocation: false
---

# Tumor ABM ABC Calibration Designer

Use this skill when the user wants to structure an Approximate Bayesian Computation or calibration workflow around the tumor ABM.

## Goals
- Define calibration questions clearly before launching expensive batches.
- Choose summary statistics that connect simulated outputs to the calibration target.
- Keep priors, seeds, and output organization explicit and reproducible.

## ABC workflow checklist
For each calibration workflow, define:
- the target biological or empirical quantities
- the parameters to calibrate
- the prior ranges or candidate parameter sets
- the simulation outputs to compare
- the summary statistics to compute
- the distance metric or acceptance rule
- the number of runs, seeds, and batch layout
- the output directory and result-tracking structure

## Recommended first-version defaults
- start from a small prior space or a narrow candidate grid
- use compact summary statistics before heavy postprocessing
- keep seed handling explicit and reproducible
- organize outputs so accepted and rejected runs can be traced later
- estimate runtime and storage before launching a large batch

## First workflow outline
Use this as the first documentation-only ABC workflow before implementing any batch runner:

1. **Choose the calibration target**
   - define the observed or desired tumor behavior in compact terms
   - examples: final tumor size, clone diversity, lesion count, or metastatic burden

2. **Choose a small candidate space**
   - start with a narrow grid or prior table rather than a large unconstrained search
   - candidate parameters can include `p_birth`, `p_death`, `p_mut`, `p_driver`, `selection_coefficient`, `enable_metastasis`, `p_seed_lesion`, and `seeding_distance`

3. **Run replicate simulations**
   - use explicit seeds for each candidate parameter set
   - keep each run output directory traceable to the candidate ID and seed
   - estimate storage before increasing snapshot frequency or maximum cell count

4. **Extract compact summaries**
   - from `growth_curve.csv`: final living cell count, growth trajectory shape, final clone count, final lesion count
   - from `clone_table.csv`: largest clone fraction and top-clone dominance
   - from `lesion_table.csv` plus the latest snapshot: lesion count, largest lesion fraction, founder clone IDs, and parent-lesion lineage

5. **Compute a simple distance**
   - compare simulated summaries against the target summaries
   - use normalized absolute differences for a first version so metrics with different scales remain comparable
   - keep the weights explicit, especially when mixing growth, clone, and lesion summaries

6. **Accept or rank candidates**
   - either keep the top `k` closest candidates or accept candidates below a predefined distance threshold
   - retain rejected candidates too, so the search space can be reviewed later

7. **Review before scaling up**
   - inspect accepted runs in the UI using growth plots, clone summaries, lesion summaries, and lesion-colored spatial snapshots
   - only expand the prior space after the first small candidate set produces interpretable behavior

## Recommended first summary statistics
- final living cell count
- final clone count
- largest clone fraction
- top 5 clone fraction
- final lesion count
- largest lesion fraction
- founder clone IDs for seeded lesions
- parent-lesion lineage for seeded lesions

## Recommended candidate table columns
- `candidate_id`
- parameter columns such as `p_birth`, `p_death`, `p_mut`, `p_driver`, `selection_coefficient`, `p_seed_lesion`
- `seed`
- `run_name`
- `output_dir`
- summary statistic columns
- `distance`
- `accepted`

## Guidance
- Prefer calibration plans that make the summary-stat choice explicit rather than implicit.
- Keep million-cell scale and output storage in mind when designing ABC workflows.
- Separate model-design questions from inference-design questions so the calibration objective stays clear.
- Treat this first workflow as a reproducible design pattern, not as a required engine feature.
