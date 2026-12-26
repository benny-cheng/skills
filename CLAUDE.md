# AGENTS instructions

This repository is the `benny-cheng` Claude Code plugin (marketplace: `skills`). Its product is `skills/`: one set,
`ai-bdd`, that carries a requirement from the first conversation to merged code using BDD (its
DISCOVERY step is addyosmani's `interview-me`, kept verbatim), plus
five addyosmani skills kept verbatim outside the pipeline, plus ten general engineering
skills, also from addyosmani. These instructions are for working on
this repository; the skills themselves are what consuming projects install. `AGENTS.md` is a
symlink to this file.

## Naming

- Write the six steps in capitals in prose: **DISCOVERY → SPEC → PLAN → IMPLEMENT → REVIEW →
  VERIFY**. Write skills as code tokens: `interview-me`, `/implement <ticket>`.
- Keep artifact tokens literal, never translated or paraphrased, even in English text:
  `intent.md`, `- Q-<n>：`, `#### Question`, `## Open Questions`, `## 缺口`, `← 推論`, `@ready`.
- 需求方 is the **originator**, the person whose intent `intent.md` records. Only `interview-me` asks
  them about requirements; `plan` asks the user technical questions only.
- **Seam** means the one boundary the acceptance tests drive, as `plan` defines it; do not use it
  for an arbitrary module interface.

## Environment Setup

- Nothing to install. The scripts and tests use the Python 3 standard library only.
- `claude` CLI is needed for `claude plugin validate`.
- There is no CI. Every check below is run by hand before committing.

## Commands

- **Validate the plugin (the gate):** `claude plugin validate .`
- **Audit one skill:** `python3 ~/.claude/skills/skill-rules/scripts/audit_skill.py skills/<name>`
  (`skill-rules` lives in the dotfiles repo, installed at `~/.claude/skills/`)
- **Run all unit tests:** `python3 -m unittest discover -s tests`
- **Run one test file:** `python3 -m unittest discover -s tests -p test_check_dsl.py`
- **Check spec.md shape and coverage:** `python3 skills/formulation/scripts/check_spec.py [root]`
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
  - DISCOVERY: `interview-me` (addyosmani, verbatim)
  - SPEC: `spec`, delegating `story-splitting`; then `spec-by-example`, run by the user, writes
    acceptance journeys for the originator to confirm (it never writes `spec.md`)
  - Standalone, any step: `feature-mapping`, `example-mapping` (draw a requirement as a
    plain-text map readable in the terminal; write no files)
  - PLAN: `plan`, delegating `data-models`, `api-and-interface-design`, `formulation`
    (which delegates `gherkin-and-dsl`)
  - IMPLEMENT: `implement`, delegating `behavior-driven-development`; `archive` once all of a
    feature's tickets are merged
  - REVIEW, VERIFY: planned, no skills yet
  - Outside the pipeline: `incremental-implementation`, `test-driven-development`, `context-engineering`,
    `source-driven-development`, `doubt-driven-development` (manual `/<name>` only)
  - General engineering, also outside `ai-bdd`, triggered automatically: `ci-cd-and-automation`,
    `code-review-and-quality`, `code-simplification`, `constraint-driven-development`,
    `debugging-and-error-recovery`, `deprecation-and-migration`,
    `observability-and-instrumentation`, `performance-optimization`, `security-and-hardening`,
    `shipping-and-launch`
- `docs/` — what the skills are built on
  - `bdd.md`, `example-mapping.md`, `feature-mapping.md`, `tdd.md`, `sdd.md` — transcriptions of
    outside sources
  - `ai-sdlc.md` — this project's position: why six steps, which parts are not BDD
- `tests/` — stdlib unit tests for the skill scripts; `_load.py` loads a script by path
- `README.md` — each skill's responsibilities and the table of artifacts between steps
- `RESOURCES.md` — every outside source and the skill projects individual skills borrowed from

## Architecture Boundaries

Each step reads only the file the previous step wrote, and knows nothing else about it:

```
interview-me → intent.md → spec → spec.md → plan → plan.md ＋ tasks.md → implement → 程式碼
```

Every arrow is a place intent can be lost, so an artifact's format is settled before downstream
work starts.

1. No skill calls the next step. Every step is a user-typed `/<skill>`; a skill may only delegate
   helpers inside its own step. Nothing is handed over in the conversation — only through files.
2. DISCOVERY is `interview-me`: it asks the originator until the intent is clear and, with their
   consent, saves the intent statement to `specs/ongoing/<date>-<feature>/intent.md`. It writes no
   `spec.md` and no FR/AC.
3. SPEC reads only `intent.md` and is the only writer of `spec.md`: a one-sentence problem statement,
   stories with AC → FR → NFR → Question, boundaries, success metrics and out of scope, written as
   things stand. It writes no glossary: `docs/CONTEXT.md` belongs to the consuming project. No status field, no sign-off
   gate. Without `intent.md` it stops and points at `/interview-me`.
4. SPEC never asks anyone. A hole becomes a `- Q-<n>：…` item under the story's `#### Question`
   (or `## Open Questions`); the user answers it by updating `intent.md` and re-running `/spec`.
5. Every FR and AC comes from a line of `intent.md`. `spec.md` carries no source markers, so
   nothing mechanical checks this — the rule and review hold the line.
6. PLAN reads only `spec.md` and the project. It writes `plan.md` (technical decisions, the three
   designs, the execution plan), `contracts/database.dbml` and `contracts/api.yaml` (only what this
   feature adds or changes), the `.feature` files, then `tasks.md` (one section per ticket, in
   dependency order). It never changes `spec.md` and touches `.feature` files only through
   `formulation`, which sees only `spec.md` and the seam so scenarios stay in business language.
   Technical questions (the seam first) are asked here; `spec.md`'s open `- Q-<n>` items and any
   requirement hole go to `## 缺口` and back to `spec`. Stories with open questions are not ticketed.
7. IMPLEMENT writes only its own ticket's section of `tasks.md`, never `plan.md` or another
   ticket's section — that is what lets tickets run in parallel. A ticket done in a worktree is
   merged back by its own session: regenerate generated files, union append-only conflicts,
   re-run the gate on the merged code.
8. Artifacts, `intent.md` included, go to the consuming repo's `specs/ongoing/<date>-<feature>/`,
   one directory that can be deleted whole; `archive` `git mv`s it to `specs/sleeping/` (finished
   work and its history) and never moves it back. A change to a delivered feature opens a new
   `specs/ongoing/<date>-<feature>/`; its `spec.md` is a delta — `**基於**：V<n>`, `## Current Behavior`,
   and only the changed FR/AC, each marked （新增）（修改）（刪除）. `archive` checks the version, folds the
   delta into `docs/specs/<feature>/spec.md` and bumps its `**版本**`. Executable
   `.feature` files and `features/dsl.md` stay in `features/`.
9. Only `archive` writes the consuming project's `docs/`, and never `docs/CONTEXT.md`: it may create `docs/DOMAIN-MODEL.md`,
   `docs/DATABASE-SCHEMA.md`, `docs/TECH.md` or change only their `<!-- ai-bdd:begin … -->` blocks,
   and writes `docs/specs/<feature>/spec.md` — whole on first delivery (V1), then by folding each
   delta in — the feature's current state.

These boundaries matter more for an agent than for a person: a human who finds a hole while
writing a spec stops and asks; an agent supplies a plausible answer and continues.

## Skill Authoring Standards

- Read `~/.claude/skills/skill-rules/` before adding or editing a skill, and run `audit_skill.py` after.
  The general engineering skills are exempt: they keep the layout they came with.
- A skill taken from another project carries a `NOTICE` (or its own licence files) naming the source.
- Skill directory name is the skill's identifier; the frontmatter `description` decides when it
  triggers. Get both right.
- The six verbatim addyosmani skills (`interview-me` and the five outside the pipeline) keep their
  original text; only the responsibility card, when-to-use
  and `## Skill Boundaries` are this project's.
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
  - Edit the text of the six verbatim addyosmani skills beyond the parts this project owns.
  - Record a project opinion in a transcription under `docs/`.

## References

- [`README.md`](README.md) — skill responsibilities and the artifact table
- [`docs/ai-sdlc.md`](docs/ai-sdlc.md) — why the pipeline looks the way it does
- [`docs/bdd.md`](docs/bdd.md) — Discovery, Formulation, Automation as Cucumber defines them
- `~/.claude/skills/skill-rules/SKILL.md` — house style for skills (kept in the dotfiles repo)
- [`RESOURCES.md`](RESOURCES.md) — outside sources
