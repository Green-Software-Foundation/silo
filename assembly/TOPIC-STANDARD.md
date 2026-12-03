# Topic Definition Standard

This standard governs how every SILO Assembly Topic is designed: its definition, its candidate template and its Discover questions. A Topic is ready to open only when it has passed every step below. Each rule comes from a defect found while designing Topics 1 to 5.

The aim is not that Discover finds nothing new. That is its job. The aim is that participants never see a defect the design could have caught.

## The process

1. **Register.** Add the Topic's decisions to [DECISION-REGISTER.md](DECISION-REGISTER.md) first. Each decision has one owning Topic and comes from a GitHub issue. A question with no issue behind it needs the lead's agreement before it is added.
2. **Draft.** Write the definition from its register rows, in the Topic 1 layout. Then write the candidate template. Write the Discover questions last, one per decision or group of closely related decisions.
3. **Dry-run.** Run the Topic against synthetic responses (see [Dry-run](#dry-run)). Fix what breaks.
4. **Check.** Run `python3 assembly/tools/lint_topic.py assembly/topics/<n>` and fix every error.
5. **Review.** Someone who did not draft the Topic reviews it against every rule below and records the result in the Topic's pull request. The drafter does not review their own Topic.
6. **Learn.** Any defect the review finds that no rule covers becomes a new rule in this standard, in the same pull request.

## Rules

### Ownership and scope

- **R1 One owner.** No two Topics decide the same thing. If a draft needs another Topic's answer, it states its own answer independently and leaves the combination to the integration Topic.
- **R2 Atomic.** No decision, option or rule depends on another Topic's outcome. Topics refer to architectural elements by name without assuming whether they are part of SILO.
- **R3 Traced.** Every decision traces to a register row and a GitHub issue.

### Decisions and options

- **R4 Self-contained options.** No option points to something the Topic does not define, such as "a defined contract" or "plausible ranges". Define it, or rewrite the option.
- **R5 No hedges.** No option is "either", "it depends" or "whatever works". A middle option says who does what.
- **R6 One requirement per decision.** If a decision could be answered as two requirements with different costs, such as "state accuracy" and "meet an accuracy", split it.
- **R7 No overlap within a Topic.** No two decisions place or decide the same thing, such as a check's location in one decision and its owner in another.
- **R8 Obligations on targets or outcomes only.** A decision places obligations on a conformance target, or describes an outcome SILO must deliver. Never on a context element.
- **R9 Starting positions keep options open.** A starting position must not remove one of the decision's own options. If it would, make it a ground rule instead and reframe the decision.
- **R10 Checkable.** Every requirement can be checked at what SILO receives or exposes. "How often a value is made available" is checkable; "how often a reading is taken" is not.

### Vocabulary

- **R11 Shared terms.** Every term is in the shared vocabulary or the Topic's own term list, used as defined, and matches GLOSSARY.md.
- **R12 Category placement.** Every list of categories (domains, conformance targets) has a rule for where an ambiguous item goes, so the same item lands in the same place in every candidate.

### Candidate template

- **R13 Satisfiable rules.** No two template rules can be met only by breaking one of them. Where rules can collide, the template says which gives way, or makes the collision a difference between candidates.
- **R14 Tested limits.** Word limits are set from a realistic dry-run answer, not by feel.
- **R15 Pairing disclosed.** "Where This Came From" says when a candidate pairs answers no response held together.
- **R16 Out-of-scope lines.** How It Works and every table row say what belongs to other Topics and must be left out.

### Discover questions

- **R17 One question.** Each bold line asks exactly one question. Further asks go in the guidance line.
- **R18 Plain language.** No term a typical participant would need defining, unless the guidance line defines it.
- **R19 Experience-anchored.** The guidance asks participants to draw on what they have built, run or reported ("drawing on…", "describe a time…").
- **R20 Load.** Four questions at most per Topic. Count the questions open in any one week across parallel Topics and check them against the participant time estimate.

### Sources and style

- **R21 Sourced.** Every figure or factual claim in participant-facing material is traced to the GSF website or a GSF GitHub repository, and checked against that source. Internal documents are never sources.
- **R22 Style.** US spelling, no em dashes, decisions numbered D1, D2 within the Topic, and cross-Topic references name the Topic ("Topic 1, D2").

## Dry-run

The dry-run tests whether the definition and template can produce three valid candidates. Its material is thrown away and never reaches participants.

1. Write six to eight short synthetic responses, one per participant type: a device vendor, a software or adapter vendor, an enterprise operator, a colocation operator, a hyperscaler, a consuming-application builder, and a sceptic. Make them disagree on at least two decisions, and have at least one challenge each starting position.
2. Write a short synthesis from them: agreements, disagreements, thin evidence, deferred items.
3. Fill the candidate template three times from the synthesis.
4. Record every point where a rule could not be followed, a cell did not fit, a term was ambiguous, or two candidates placed the same thing differently. Each is a defect in the design.

## Review record

Paste this into the Topic's pull request and complete it.

```
Reviewer:
Dry-run done: yes / no
Lint clean: yes / no
Rules failed: (rule number and where)
New rules proposed:
```
