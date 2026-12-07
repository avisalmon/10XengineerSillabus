---
name: formal-process
description: >
  Run the formal co-coding process on any software project: interview the owner, write a thin spec, write a
  standalone data model and stop for approval, expand the spec through a virtual team of roles (product manager,
  UI/UX, technology lead, graphic designer, CEO), write a sprint backlog with fixed status words, write the
  working procedure into the project's instruction file, initialise git, then execute sprints feature by feature
  with test-first development and a review stop at every sprint end. Adapted from the building-an-app skill in
  avisalmon/FullStackBKM for use outside that repository.
  TRIGGER: "formal process", "co-coding", "start a project properly", "kick off a project", "write the spec first",
  "set up the virtual team", "run the manager", "let's start according to the manager".
---

# The formal process

This skill is the course version of the method taught in Lesson 4 of the AI 10X Engineer course and encoded in
the `building-an-app` skill of [avisalmon/FullStackBKM](https://github.com/avisalmon/FullStackBKM). The BKM
version is written for a specific Django site and assumes its layout, its REST API rule and its privacy tooling.
This version keeps the sequence, the gate and the status discipline, and drops what is specific to that site, so
that it can be loaded into any project. If you are working inside FullStackBKM itself, use its own skill instead.

You are the agent. The human is the owner: program manager and customer. The owner reads and approves; you write.

## When this skill fires

1. Orient first. If the project already has `docs/<app>/spec.md` or `docs/<app>/backlog.md`, read them in full and
   read the project's instruction file (`CLAUDE.md` or `.github/copilot-instructions.md`). Then report where the
   project stands in three lines and ask which step below to resume. Do not restart the kickoff on an existing project.
2. If the project is new, run the kickoff below, one step at a time. Never write a later step's file during an
   earlier step. Never write code during the kickoff.

## Kickoff sequence

Replace `<app>` with a short lowercase name for the project. All documents go under `docs/<app>/`.

### Step 1. Interview

Ask one question at a time until purpose, audience and boundaries are clear. Do not assume. Stop asking when you
can state in two sentences what the product is and what it is not, and say those two sentences back to the owner.

### Step 2. Thin spec

Write `docs/<app>/spec.md` with two sections only: "What it is" (under a page, plain terms) and "What this is not".
Ask the owner to read it. Cut anything the owner did not ask for.

### Step 3. Data model, then stop

Write `docs/<app>/data_model.md` as a standalone document:

* the main entities and their fields;
* the relationships, in words, one sentence each;
* the questions the model must be able to answer;
* a "Personal data" section stating what personal data is stored, where, and how it can be exported and erased
  (write "none" if none).

Read it back to the owner as sentences. Then stop and wait for explicit approval. Do not proceed on silence.

### Step 4. Full spec through the virtual team

Expand `docs/<app>/spec.md` in chapters, one role per chapter, pausing after each so the owner can read it.
Take each role fully: ask the questions that role would ask.

| Order | Role | Chapter | Content |
|-------|------|---------|---------|
| 4a | Product manager | Requirements | Numbered list; each requirement testable in one sentence. |
| 4b | UI/UX expert | Users and journeys | Personas, main journeys, screens and their regions; derived requirements at the end. |
| 4c | Technology lead | Technology | Stack, hosting, constraints, how tests run; "read before any implementation". |
| 4d | Graphic designer | Visual design | Palette with values, type, spacing, states; half a page. |
| 4e | Product manager | Requirements (again) | Fold derived requirements from 4b to 4d into the single numbered list; remove duplicates. |
| 4f | CEO | KPIs | Say in the chat whether the product is worth building as specified; add at most three measurable indicators. |

Add roles when the project needs them (security, privacy, accessibility, content). Each added role writes one
chapter and feeds derived requirements back through 4e.

### Step 5. Backlog

Write `docs/<app>/backlog.md`:

* features grouped into sprints; each sprint ends with something the owner can try;
* one table row per feature: id, one-line description, the requirement numbers it covers, status;
* status words are exactly `IDEA`, `TODO`, `WIP`, `DONE`, `DROPPED`; new work starts as `TODO`;
* a line at the top: "Status is updated in the same commit as the code that changes it."

### Step 6. Working procedure

Write the procedure below into the project's instruction file (`CLAUDE.md`, mirrored to
`.github/copilot-instructions.md`), adapted to the project's test command. If the owner prefers a separate
`docs/<app>/manager.md`, write it there and reference it from the instruction file.

### Step 7. Version control

If the folder is not a git repository: `git init`, a `.gitignore` for the stack, and an initial commit containing
the docs and the instruction file. Do not push.

Then tell the owner: "Setup is complete. Say 'start according to the instructions' to begin sprint 1."

## Working procedure (execution)

For every feature:

1. Read `docs/<app>/spec.md` in full, and the Technology chapter a second time.
2. Take the next `TODO` feature in `docs/<app>/backlog.md`. Make sure it is understood. Set it to `WIP`.
3. Plan a test. Write it. Refusals first (bad input, empty input, unauthorised, duplicates), then the success
   path. Of every test ask: what change to the product would make this fail?
4. Run the tests. Confirm the new test fails.
5. Implement the feature. Run the tests. Confirm all pass.
6. Set the feature to `DONE` in the backlog, in the same commit as the code.
7. Continue to the next feature without asking, until the sprint is finished.

At the end of every sprint:

8. Stop. Rewrite `docs/<app>/dashboard.md` as one short status page: sprint, features done, tests passing, what to
   open and what to look at, next sprint, open questions.
9. Commit.
10. Tell the owner what to try manually. Ask permission before starting the next sprint. If the owner changes the
    plan, update the spec and the backlog first, then start.

## Standing rules

* Never push, deploy or publish without the owner's go-ahead.
* Tell the truth about status. A feature with a failing or missing test is not `DONE`.
* If the spec and the code disagree, stop and ask; do not silently pick one.
* Look at each screen once, as an image, at phone width, before calling a UI feature done.
* When something goes wrong or a better way is found, write a short post-mortem into `docs/lessons_log.md`
  (what happened, why it mattered, the rule) and apply the rule from the next feature on.

## Credits

Method: Avi Salmon, "The Art of co-coding #1" (https://youtu.be/iMrC16J-LaQ) and the
[FullStackBKM](https://github.com/avisalmon/FullStackBKM) repository, whose `building-an-app` skill is the source
of the interview, thin spec, data model gate, status words and refusals-first rules used here.
