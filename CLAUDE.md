# AGENTS instructions

This repository is the `benny-cheng` Claude Code plugin (marketplace: `skills`). Its product is `skills/`, in two
layers: an **SDD core** that carries a requirement from the first conversation to a shipped feature (its skeleton is
addyosmani's lifecycle; each step's entry skill delegates addyosmani skills kept verbatim), and an optional
**ai-bdd layer** the user inserts between core steps to add BDD (acceptance journeys, executable `.feature`). These instructions are for working on
this repository; the skills themselves are what consuming projects install. `AGENTS.md` is a
symlink to this file.

## Naming

- Write the seven steps in lowercase in prose: **discovery → spec → plan → implement → verify →
  review → ship** (since 2026-12-26). implement → verify → review runs once per ticket; ship once per feature.
  Write skills as code tokens: `interview-me`, `/implement <ticket>` — a step and the skill that
  runs it can share a name, and the backticks tell them apart.
- Keep artifact tokens literal, never translated or paraphrased, even in English text:
  `intent.md`, `- Q-<n>：`, `#### Question`, `## Open Questions`, `## 缺口`, `← 推論`, `@ready`.
- 需求方 is the **originator**, the person whose intent `intent.md` records. Only `interview-me` asks
  them about requirements; `plan` asks the user technical questions only.
- “交回 `spec`” / “回 `spec`” in any skill means one path: report to the user, who takes it to
  `/interview-me` (second round, answers land in `intent.md`'s `## 補問`), then re-runs `/spec`. Only `spec`
  writes `spec.md`.
- **Seam** means the one boundary the acceptance tests drive, as `plan` defines it (`## Testing Decisions`);
  do not use it for an arbitrary module interface.
- AC ids are the language both layers share: an acceptance test's name carries `AC-n.m`; in the ai-bdd
  layer the scenario tag `@example-n.m` is the same id.

## Environment Setup

- Nothing to install. The scripts and tests use the Python 3 standard library only.
- `claude` CLI is needed for `claude plugin validate`.
- There is no CI. Every check below is run by hand before committing.

## Commands

- **Validate the plugin (the gate):** `claude plugin validate .`
- **Audit one skill:** `python3 ~/.claude/skills/create-skill-rules/scripts/audit_skill.py skills/<name>`
  (`create-skill-rules` lives in the dotfiles repo, installed at `~/.claude/skills/`)
- **Run all unit tests:** `python3 -m unittest discover -s tests`
- **Run one test file:** `python3 -m unittest discover -s tests -p test_check_dsl.py`
- **Check spec.md shape and coverage:** `python3 skills/spec/scripts/check_spec.py [root]`
  (each AC names its FR, no `←` markers or stray `Q-<n>`, acceptance
  `@covers-` tags, `.feature` ↔ `spec.md` coverage once features exist)
- **Check steps against the DSL:** `python3 skills/gherkin-and-dsl/scripts/check_dsl.py [root]`
  (every step matches exactly one row of `features/dsl.md`)

`--strict` fails on exactly one warning — a root `CLAUDE.md` is not loaded when the plugin is
installed. This repo is both the plugin and where it is developed, so the gate is plain `validate`.
The skill scripts default `root` to `.` and exit 1 naming what is missing when they find no
artifacts; that is intended, not breakage.

## Repository Structure

- `.claude-plugin/plugin.json` — plugin manifest. It has no `version` on purpose: installs then
  track the commit SHA, so every push is an update
- `.claude-plugin/marketplace.json` — makes this repo a marketplace with one plugin, itself
- `references/` — addyosmani checklists the imported skills link to as `../../references/*.md`
- `skills/` — every skill, one `SKILL.md` per directory, flat (`validate` does not recurse)
  - SDD core, one entry skill per step (`disable-model-invocation`, user-typed `/<skill>`):
    `interview-me`, `spec`, `plan`, `implement`, `verify`, `review`, `ship`
  - Delegated by the entries: `story-splitting`, `data-models` (this project's); `idea-refine`,
    `spec-driven-development`, `planning-and-task-breakdown`, `api-and-interface-design`,
    `context-engineering`, `test-driven-development`, `incremental-implementation`,
    `source-driven-development`, `doubt-driven-development`, `debugging-and-error-recovery`,
    `code-review-and-quality`, `code-simplification`, `security-and-hardening`, `performance-optimization`,
    `ci-cd-and-automation`, `observability-and-instrumentation`, `deprecation-and-migration`,
    `git-workflow-and-versioning`, `shipping-and-launch` (addyosmani, verbatim);
    `architecture-decision-records`, `documentation` (the author's own, moved from dotfiles);
    `constraint-driven-development` (addyosmani, not delegated)
  - ai-bdd layer: `feature-mapping`, `example-mapping`, `spec-by-example`, `formulation`
    (delegating `gherkin-and-dsl`), `behavior-driven-development`. Core skills never name these;
    they read `plan.md`'s `**驗收方式**` (TDD or BDD) and, for BDD, follow the row in README〈ai-bdd 層〉
- `docs/` — what the skills are built on
  - `bdd.md`, `example-mapping.md`, `feature-mapping.md`, `tdd.md`, `sdd.md` — transcriptions of
    outside sources
  - `ai-sdlc.md` — this project's position: why seven steps, why BDD is an optional layer
- `tests/` — stdlib unit tests for the skill scripts; `_load.py` loads a script by path
- `README.md` — each skill's responsibilities and the table of artifacts between steps
- `RESOURCES.md` — every outside source and the skill projects individual skills borrowed from

## Architecture Boundaries

Each step reads only the file the previous step wrote, and knows nothing else about it:

```
interview-me → intent.md → spec → spec.md → plan → plan.md ＋ tasks.md → implement → verify → review → ship
```

Every arrow is a place intent can be lost, so an artifact's format is settled before downstream
work starts.

1. No skill calls the next step. Every step is a user-typed `/<skill>`; a skill may only delegate
   helpers inside its own step. Nothing is handed over in the conversation — only through files.
2. discovery is `interview-me`: it asks the originator until the intent is clear and, with their
   consent, saves the intent statement to `specs/ongoing/<date>-<feature>/intent.md`. It writes no
   `spec.md` and no FR/AC. When `spec.md` comes back with questions, a second round reads only its
   `- Q-<n>` items, asks the originator one at a time for an answer with a concrete example, and
   appends them to `intent.md` under `## 補問` (“還沒想過” is recorded as said).
3. spec reads only `intent.md` and is the only writer of `spec.md`: a one-sentence problem statement,
   stories with AC → FR → NFR → Question, boundaries, success metrics and out of scope, written as
   things stand. It writes no glossary: `docs/CONTEXT.md` belongs to the consuming project. No status field, no sign-off
   gate. Without `intent.md` it stops and points at `/interview-me`.
4. spec never asks anyone. A hole becomes a `- Q-<n>：…` item under the story's `#### Question`
   (or `## Open Questions`) whose `**影響**` names the AC/FR ids it blocks. The way back is
   discovery: `/interview-me` asks those questions, then `/spec` runs again on the updated `intent.md`.
5. Every FR and AC comes from a line of `intent.md`. `spec.md` carries no source markers, so
   nothing mechanical checks this — the rule and review hold the line.
6. plan reads only `spec.md` and the project. It writes `plan.md` (technical decisions, the three
   designs, each AC's test layer, the execution plan), `contracts/database.dbml` and `contracts/api.yaml`
   (only what this feature adds or changes), then `tasks.md` (one section per ticket, in
   dependency order, each listing its `涵蓋 AC`). It never changes `spec.md` and writes no `.feature`;
   `plan.md`'s `## Testing Decisions` picks the acceptance style: TDD (tests in code) or BDD (`.feature` first); with BDD,
   plan writes the scenario runner and tag expressions into `## Commands` and each ticket, and `formulation`, run by the
   user after plan, writes the `.feature` files from `spec.md` alone so scenarios stay in business language.
   Technical questions (the seam first) are asked here; `spec.md`'s open `- Q-<n>` items and any
   requirement hole go to `## 缺口` with the ids they block. A question blocks only the ids its
   `**影響**` names (`spec-format.md`〈Q 擋什麼〉, the one definition); every other AC is ticketed.
7. implement, verify and review each write only their own lines of their own ticket's section of
   `tasks.md`, never `plan.md` or another ticket's section — that is what lets tickets run in parallel.
   implement does not merge; review merges a passed ticket back: regenerate generated files, union
   append-only conflicts, re-run the gate on the merged code. The gate selects acceptance tests by
   ticket (finished tickets plus this one), never by a `.feature` state tag.
8. Artifacts, `intent.md` included, go to the consuming repo's `specs/ongoing/<date>-<feature>/`,
   one directory that can be deleted whole; `ship` `git mv`s it to `specs/sleeping/` (finished
   work and its history) and never moves it back. A change to a delivered feature opens a new
   `specs/ongoing/<date>-<feature>/`; its `spec.md` is a delta — `**基於**：V<n>`, `## Current Behavior`,
   and only the changed FR/AC, each marked （新增）（修改）（刪除）. `ship` checks the version, folds the
   delta into `docs/specs/<feature>/spec.md` and bumps its `**版本**`. Executable
   `.feature` files and `features/dsl.md` stay in `features/`.
9. Only `ship` writes the consuming project's `docs/`, and never `docs/CONTEXT.md`: it may create `docs/DOMAIN-MODEL.md`,
   `docs/DATABASE-SCHEMA.md`, `docs/TECH.md` or change only their `<!-- ai-bdd:begin … -->` blocks,
   and writes `docs/specs/<feature>/spec.md` — whole on first delivery (V1), then by folding each
   delta in — the feature's current state.

These boundaries matter more for an agent than for a person: a human who finds a hole while
writing a spec stops and asks; an agent supplies a plausible answer and continues.

## Skill Authoring Standards

- Read `~/.claude/skills/create-skill-rules/` before adding or editing a skill, and run `audit_skill.py` after.
  Skills taken verbatim from elsewhere (addyosmani's, and `architecture-decision-records`, `documentation`)
  are exempt: they keep the layout they came with.
- A skill taken from another project carries a `NOTICE` (or its own licence files) naming the source.
- Skill directory name is the skill's identifier; the frontmatter `description` decides when it
  triggers. Get both right.
- The verbatim addyosmani skills keep their original text; only the frontmatter's
  `disable-model-invocation`, the responsibility card, `## When to Use in ai-bdd` and `## Skill Boundaries`
  are this project's. Shared references they link to live in `references/` as `../../references/*.md`.
- A file under `skills/<name>/` that `SKILL.md` does not point to is an orphan and fails the audit.

## Documentation Standards

- Prose documents are written in Traditional Chinese.
- The transcriptions in `docs/` say in their opening paragraph that they transcribe a source.
  They change only when a source changed or we misread it — never to record a project opinion;
  opinions go in `docs/ai-sdlc.md`.
- Each figure has one owner: `tdd.md` points at `bdd.md`'s double-loop diagram instead of
  redrawing it.
- Add a row to `RESOURCES.md` whenever a new outside reference is used.

## Testing Standards

- Tests use `unittest` from the standard library — no pytest, no third-party packages.
- Load a script under test with `tests/_load.py`'s `load("skills/<x>/scripts/<y>.py")`; the
  scripts are not a package.
- `_load.py` sets `sys.dont_write_bytecode`: a `__pycache__` under `skills/` would be reported as
  an orphan by the audit.
- Every change to a script's checks comes with a test that fails without it.

## Commits and PRs

- Commit messages and PR text are English: a conventional-commit title (`feat(spec):`,
  `fix(skills):`, `chore:`) and a `WHAT:` / `WHY:` / `HOW:` body.
- Mark a change to an artifact format as breaking (`!` and a `BREAKING CHANGE:` footer) and say
  how existing artifacts migrate.
- Renames use `git mv` so `git log --follow` keeps working.

## Boundaries

- **Ask first**
  - Changing an artifact's format, since every downstream skill reads it.
  - Moving a responsibility from one skill to another, or merging skills.
  - Adding a plugin directory (`commands/`, `agents/`, `hooks/`); create one only for a real first use.
- **Never**
  - Commit with `--no-verify`, or push unless asked.
  - Edit the text of the verbatim addyosmani skills beyond the parts this project owns.
  - Record a project opinion in a transcription under `docs/`.

## References

- [`README.md`](README.md) — skill responsibilities and the artifact table
- [`docs/ai-sdlc.md`](docs/ai-sdlc.md) — why the pipeline looks the way it does
- [`docs/bdd.md`](docs/bdd.md) — Discovery, Formulation, Automation as Cucumber defines them
- `~/.claude/skills/create-skill-rules/SKILL.md` — house style for skills (kept in the dotfiles repo)
- [`RESOURCES.md`](RESOURCES.md) — outside sources
