# openABM

Open, reusable resources for building **agent-based models (ABMs) of tumor growth and evolution**.

This repository collects two kinds of public material:

- **Agent skills** — installable `SKILL.md` files that teach a coding agent how to design, run, visualize, and calibrate a tumor ABM workflow.
- **Design documents** — specification-style Markdown that defines a simulation loop, parameter set, cell rules, mutation/migration behavior, outputs, and the underlying math.

The goal is to give researchers, students, and developers a clear, modular starting point for their own tumor ABM projects, rather than a single monolithic implementation.

## Repository layout

```text
openABM/
├── README.md
├── CONTRIBUTING.md             # How to contribute
├── CODE_OF_CONDUCT.md          # Community expectations
├── LICENSE                     # Apache License 2.0
├── index.html, tutorial.html,  # GitHub Pages documentation site
│   agents.html, references.html
├── assets/                     # Site CSS and JS
├── llms.txt                    # Compact map for AI agents
├── skills/                     # Distributable agent skills
│   ├── README.md
│   ├── manifest.json           # Machine-readable skill index
│   └── tumor-abm-*/
│       └── SKILL.md
└── docs/                       # Core model design documents
    ├── README.md
    ├── SIMULATION_LOOP.md
    ├── PARAMETERS.md
    ├── CELL_RULES.md
    ├── MUTATION_RULES.md
    ├── MIGRATION_RULES.md
    ├── TERMINATION_RULES.md
    ├── OUTPUTS_AND_VISUALIZATION.md
    └── math/
        ├── README.md
        ├── CELL_BEHAVIOR_MATH.md
        ├── MUTATION_MATH.md
        ├── MIGRATION_MATH.md
        └── METASTASIS_MATH.md
```

## Documentation site

A static documentation site is included at the repository root and is designed to be served with GitHub Pages from the `main` branch / root:

- [`index.html`](index.html) — overview, skill catalog, quick start
- [`tutorial.html`](tutorial.html) — step-by-step tutorial from question to calibrated model
- [`agents.html`](agents.html) — guide for AI agents (loading order, decision flow, guardrails)
- [`references.html`](references.html) — private origin repository, public references, citation

It has no build step and no external dependencies (plain HTML, CSS, and a small JS file).

**Preview locally:**

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

**Deploy later:** in GitHub, open **Settings → Pages**, set **Source** to *Deploy from a branch*, choose branch `main` and folder `/ (root)`, then save. The `.nojekyll` file is already present so files are served as-is.

For agents, [`llms.txt`](llms.txt) provides a compact index of the site, skills, and documents.

## Skills

Each folder under [`skills/`](skills/) is one installable skill. Copy the folder into a project's `.claude/skills/` directory (or the equivalent skills directory for your agent) and keep `SKILL.md` inside it.

| Skill | What it helps you do |
| --- | --- |
| [`tumor-abm-architect`](skills/tumor-abm-architect/SKILL.md) | Design the structure of a tumor growth ABM: phases, modules, inputs, outputs, extension points |
| [`tumor-abm-rule-designer`](skills/tumor-abm-rule-designer/SKILL.md) | Define cell types, mutation behavior, spatial rules, and progression logic |
| [`tumor-abm-visualizer`](skills/tumor-abm-visualizer/SKILL.md) | Turn simulation outputs into growth curves, slice plots, and 3D views |
| [`tumor-abm-gif-visualizer`](skills/tumor-abm-gif-visualizer/SKILL.md) | Generate animated GIFs for growth, clonal evolution, and spatial structure |
| [`tumor-abm-experiment-designer`](skills/tumor-abm-experiment-designer/SKILL.md) | Plan experiments, parameter ranges, controls, and reproducible run batches |
| [`tumor-abm-parameter-sweeper`](skills/tumor-abm-parameter-sweeper/SKILL.md) | Design efficient parameter sweeps with batching and seed strategy |
| [`tumor-abm-summary-analyzer`](skills/tumor-abm-summary-analyzer/SKILL.md) | Define summary statistics and postprocessing views for run comparison |
| [`tumor-abm-visualization-interpreter`](skills/tumor-abm-visualization-interpreter/SKILL.md) | Connect observed spatial and growth patterns to model mechanisms |
| [`tumor-abm-abc-calibration-designer`](skills/tumor-abm-abc-calibration-designer/SKILL.md) | Plan ABC and calibration workflows: priors, summaries, acceptance, reproducibility |

### Install a skill

1. Copy the desired folder from `skills/` into your project.
2. Place it under `.claude/skills/` (or your agent's skills directory).
3. Keep the `SKILL.md` file inside the copied folder.

```text
your-project/
└── .claude/
    └── skills/
        └── tumor-abm-architect/
            └── SKILL.md
```

## Design documents

The [`docs/`](docs/) folder contains implementation-agnostic specifications that can guide any compatible tumor ABM engine:

- [SIMULATION_LOOP.md](docs/SIMULATION_LOOP.md) — discrete simulation loop and process order
- [PARAMETERS.md](docs/PARAMETERS.md) — spatial, kinetic, evolutionary, and control parameters
- [CELL_RULES.md](docs/CELL_RULES.md) — cell state and behavior rules
- [MUTATION_RULES.md](docs/MUTATION_RULES.md) — driver/passenger mutation and clone inheritance
- [MIGRATION_RULES.md](docs/MIGRATION_RULES.md) — local movement and distant lesion seeding
- [TERMINATION_RULES.md](docs/TERMINATION_RULES.md) — stopping conditions
- [OUTPUTS_AND_VISUALIZATION.md](docs/OUTPUTS_AND_VISUALIZATION.md) — output files and visualization specification
- [docs/math/](docs/math/) — equation-oriented notes for cell behavior, mutation, migration, and metastasis

Start with [`docs/README.md`](docs/README.md) for reading order and scope.

## Suggested workflow

1. Read `docs/SIMULATION_LOOP.md` and `docs/PARAMETERS.md` to understand the model.
2. Load `tumor-abm-architect` and `tumor-abm-rule-designer` to plan an implementation.
3. Use `tumor-abm-experiment-designer` and `tumor-abm-parameter-sweeper` to design runs.
4. Use `tumor-abm-visualizer`, `tumor-abm-gif-visualizer`, and `tumor-abm-summary-analyzer` to inspect results.
5. Use `tumor-abm-abc-calibration-designer` when moving from exploration to calibration.

## For AI agents

The repository is designed to be loaded and used by AI coding agents as well as by people.

- **[`agents.html`](agents.html)** — decision flow, loading order, prompt templates, guardrails, verification checklist.
- **[`llms.txt`](llms.txt)** — compact, machine-readable map of the site, skills, and documents.
- **[`skills/manifest.json`](skills/manifest.json)** — structured index of skill names, descriptions, and paths.
- **[`tutorial.html`](tutorial.html)** — step-by-step tutorial that an agent can execute with a user.

Recommended agent loop:

1. Restate the question, baseline, and outcome metric.
2. Load only the skill matching the current phase.
3. Treat `docs/` as the source of truth and cite the section used.
4. Keep configs, seeds, and outputs explicit and reproducible.
5. Separate what is shown from what is inferred.

Agents should not copy third-party simulator code or invent biological mechanisms. See the full guardrails in [`agents.html`](agents.html#guardrails).

## History

openABM is the public continuation of a longer line of work on spatial tumor agent-based modeling.

- **2023–2024 — Model foundations.** Work began on the core simulation design: the discrete update loop, cell state, division/death, mutation and selection, migration, and the output schema. The rules were iterated against prototype simulations and informed by public spatial tumor models, especially [SCIMET](https://github.com/cancersysbio/SCIMET).
- **2025–2026 — Agentic workflows and public documentation.** The model rules and analysis patterns were turned into reusable agent skills for AI-assisted model construction, experimentation, visualization, and calibration. The skills, implementation-agnostic specifications, math notes, tutorial, GitHub Pages site, and agent indexes were consolidated for public release.

Earlier drafts, the reference simulator, and experimental notes live in the private `jligm-hash/agent-skills-for-ABM` repository (cited below). openABM publishes the reusable skills and specifications from that work.

## Scope and status

This repository is intentionally documentation-first: it publishes the reusable skills and model specifications, not a bundled simulation binary or package. The documents describe a reference design that you can implement in Python, C++, or another stack.

## Contributing

This project is intended to be a shared, open resource. Contributions of all sizes are welcome — from fixing a typo to adding a new skill or example.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guide. In short:

1. Open an issue describing the problem or idea before a large change.
2. Fork the repository and create a focused branch.
3. Make the change and update any affected index (`skills/README.md`, `skills/manifest.json`, site pages, or docs).
4. Open a pull request using the checklist in `CONTRIBUTING.md`.

Ways to contribute:

- report gaps, unclear rules, or broken links;
- improve the design documents or math notes;
- add or refine an agent skill;
- add an example workflow or tutorial section;
- improve the GitHub Pages site and its accessibility;
- review pull requests from other contributors.

All participants are expected to follow the [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## References and acknowledgements

### Originating repository (private)

The skills and design documents here were adapted from the private `jligm-hash/agent-skills-for-ABM` repository maintained by the openABM authors. It contains the original skill drafts, the reference simulator, and working design notes. It is cited with gratitude; because it is private, no public link is provided. No simulator source code, run data, or internal notes from that repository are included here.

### Public references

The design is informed by open, publicly available work. These projects are acknowledged with respect; listing them does not imply that their code is included or that their authors endorse openABM.

- [SCIMET](https://github.com/cancersysbio/SCIMET) — spatial tumor-evolution and ABC framework; direct conceptual reference for simulation phases and mutation-lineage records.
- [CancerSim](https://github.com/mpievolbio-scicomp/cancer_sim) — Python package for stochastic cancer simulation.
- [SITH](https://github.com/phillipnicol/SITH) — spatial model of intratumor heterogeneity.
- [SMITH](https://github.com/ICCB-Cologne/SMITH) — stochastic simulator of subclone evolution.
- [ODD protocol](https://doi.org/10.18564/jasss.4259) — standard for describing agent-based models (Grimm et al., JASSS).
- [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) — license of this project.

### AI assistance

Generative pre-trained transformer (GPT) models from OpenAI were used as assistants for drafting, editing, code examples, and documentation review during the preparation of this repository. All content was reviewed and curated by the authors, who remain responsible for its accuracy. We gratefully acknowledge their help.

See [`references.html`](references.html) for the web version of these references.

## Citation

If you use openABM in your work, please cite the repository and the public references above.

```bibtex
@software{openabm2026,
  title   = {openABM: Open agent skills and design documents for agent-based models of tumor growth},
  author  = {{openABM contributors}},
  year    = {2026},
  version = {1.0},
  url     = {https://github.com/jligm-hash/openABM},
  license = {Apache-2.0}
}
```

## License

Released under the [Apache License 2.0](LICENSE).
