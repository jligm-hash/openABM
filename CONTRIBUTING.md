# Contributing to openABM

Thank you for your interest in openABM. This project is meant to be a shared, open resource for
tumor agent-based modeling, and contributions of all sizes are welcome — from fixing a typo to
adding a new skill or tutorial section.

By contributing, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md) and to release your
contribution under the [Apache License 2.0](LICENSE).

## Ways to contribute

- Report errors, unclear rules, or broken links by opening an issue.
- Improve the design documents in [`docs/`](docs/) or the math notes in [`docs/math/`](docs/math/).
- Add or refine an agent skill under [`skills/`](skills/).
- Add an example workflow or a tutorial section.
- Improve the GitHub Pages site (`index.html`, `tutorial.html`, `agents.html`, `references.html`,
  `assets/`).
- Review pull requests and help other contributors.

## Before you start

1. Search existing issues and pull requests to avoid duplication.
2. For anything larger than a small fix, open an issue first so the approach can be discussed.
3. Keep changes focused. One pull request should address one problem or feature.

## Development workflow

1. Fork the repository and clone your fork.
2. Create a branch:

   ```bash
   git checkout -b feature/my-change
   ```

3. Make your changes.
4. Preview the documentation site locally:

   ```bash
   python3 -m http.server 8000
   # open http://localhost:8000/
   ```

5. Check for accidental personal paths, credentials, or third-party code before committing.
6. Commit with a clear message, push to your fork, and open a pull request.

## Adding a new skill

A skill is a folder under `skills/` containing a `SKILL.md` file with YAML front matter:

```yaml
---
name: tumor-abm-my-skill
description: One specific sentence describing when the agent should load this skill.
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

Checklist for a new skill:

- [ ] Folder name matches the `name` field and is lowercase with hyphens.
- [ ] `description` says clearly **when** to use the skill (this controls loading).
- [ ] The skill is self-contained and does not assume private repositories or local paths.
- [ ] It does not copy third-party code; cite public sources instead.
- [ ] Add the skill to [`skills/README.md`](skills/README.md).
- [ ] Add an entry to [`skills/manifest.json`](skills/manifest.json).
- [ ] Optionally add a card to `index.html` under the skill catalog.

## Editing the design documents

The documents in `docs/` are implementation-agnostic specifications. When changing them:

- keep the wording independent of any single simulator or programming language;
- update the matching math note in `docs/math/` if a rule or equation changes;
- keep public citations current and never include local paths or private notes;
- explain *why* a rule changed in the pull request description.

## Editing the site

The site is plain HTML, CSS, and JavaScript with no build step. Please:

- keep pages accessible (semantic headings, `alt` text, visible focus states);
- keep the light and dark themes working;
- update `llms.txt` if you add a major page or resource;
- check that internal links and TOC anchors resolve.

## Style guide

- Write in clear, direct English.
- Use sentence case for headings.
- Use fenced code blocks with a language tag (`bash`, `python`, `yaml`, `text`).
- Prefer explicit parameter names and reproducible examples.
- Avoid marketing language and overclaiming; state assumptions and limitations.

## Pull request checklist

- [ ] The change is focused and the motivation is described.
- [ ] Local links and anchors resolve.
- [ ] Any affected index or manifest is updated.
- [ ] No personal paths, credentials, or third-party code are added.
- [ ] If AI tools were used, the contribution has been reviewed and verified by a human.
- [ ] The site still previews correctly if HTML/CSS/JS changed.

## Review process

A maintainer will review the pull request, request changes if needed, and merge once the checklist
is satisfied. Small fixes are usually merged quickly. Larger additions may take longer so the design
and wording can be aligned with the rest of the repository.

## AI-assisted contributions

AI tools are welcome as assistants. Contributors remain responsible for the accuracy, licensing, and
quality of everything they submit. Please review generated text and code carefully, and do not paste
unverified claims or third-party code.

## Questions

Open an issue with the `question` label or start a discussion if the repository has discussions
enabled. Thank you for helping make openABM useful to others.
