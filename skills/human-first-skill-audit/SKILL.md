---
name: human-first-skill-audit
description: Audits skill files for human readability, plain language, unexplained terms, hard sentences, repeated or conflicting rules, history notes, and reading length. Use when asked to audit, review, or check skill files for readability or human-first writing. Never edits files.
---

# Human-first skill audit

Read the skill as a person would. Check whether the owner, a reviewer, or the next maintainer could follow every line.

Report problems only. Never edit the skill. Do not judge whether its method is correct. Do not add new rules. The skill owner decides what to change.

## 1. Read the skill

Read every text file in the skill from start to finish. Do not rely on excerpts.

Include:

- `SKILL.md`
- Supporting Markdown files
- Text files in `scripts/`, `tests/`, and other folders

Skip files that are not readable text, such as images or PDFs, and files created automatically by a tool. Record each skipped file and the reason.

Note each file's purpose before auditing its wording.

## 2. Measure readability

If `scripts/readability.py` exists in this skill, run it on every Markdown file. Use the same command for all files:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/readability.py FILE [FILE ...]
```

Record the grade and word counts it reports. Treat each grade as a signal, not a verdict. The script estimates syllables with simple rules, so each grade is accurate to about half a grade.

Flag for review:

- Any numbered step over 150 words.
- Any section without numbered steps over 150 words.
- Any section or step under 60 words that holds a complex instruction.

Use 60 to 150 words as a guide, not as a pass or fail rule.

If the script is missing or cannot run, say so in the report. Do not invent reading-level numbers.

## 3. Check six kinds of slip

The six are: banned words, history inside the skill, machine shorthand, unexplained terms, hard sentences, and repeats and clashes.

For every finding, record the file and line number, the wording now, and a plain alternative. If no alternative works without adding a new rule, say so.

### Banned words

Use writing rules stated in the skill or its supporting files. Then use any banned-word list supplied by the requester or team. Do not invent a banned-word list.

Flag a banned word only when the rule applies to that file and wording. Suggest a plain alternative.

### History inside the skill

Flag dates, approvals, settled decisions, version notes, and notes about what is still open when they describe the skill's history rather than how it works now.

Say whether the information belongs in a handoff, changelog, or decision record. If the note contains a current rule, identify the section where that rule should live instead. Do not remove the current rule in the report.

### Machine shorthand

Flag bare codes, unexplained tags, layer numbers, internal labels, and instructions about how an AI should read another file.

Do not flag a code that the skill defines and uses consistently. If the code is needed for the machine but not for people, suggest a plain explanation or a clearly labelled machine-only section.

### Unexplained terms

Flag internal names, test numbers, acronyms, and team terms that a new reader would not understand from the skill.

Suggest a short definition on first use, or say which existing glossary should define it. Do not invent a definition.

### Hard sentences

Flag a sentence when it has unclear ownership, several nested clauses, more than one instruction, heavy jargon, or a long list that makes the action hard to find.

Rewrite it in plain language without changing the rule. Keep commands and code intact unless the problem is the surrounding explanation.

### Repeats and clashes

Flag rules repeated in more than one place or rules that disagree across files.

Name the repeated or conflicting locations. If the skill already names an authority, use it. Otherwise, do not choose a winner. Recommend one place for the rule to live and mark the conflict for the owner.

## 4. Write the report

Use this structure:

```markdown
# Human-first skill audit

## Bottom line

[Overall reading judgment. Name the most serious slip first.]

## Measurements

| File | Reading level | Word-count notes |
|---|---:|---|
| [file] | [grade or unavailable] | [sections or steps over 150, or none] |

## Banned words

| Where | Wording now | Plain alternative |
|---|---|---|
| [file:line, or None] | [word or wording] | [alternative or why none is safe] |

## History inside the skill

[Use the same table. Say where a history note belongs when relevant.]

## Machine shorthand

[Use the same table.]

## Unexplained terms

[Use the same table.]

## Hard sentences

[Use the same table.]

## Repeats and clashes

[Use the same table.]

## What to leave alone

[Odd-looking lines that are clear, necessary, or correctly machine-specific, with a short reason.]

## Recommendation

[Which findings to fix now and which can wait. Do not add new rules.]
```

Put the bottom line first. Use one group for each kind of slip, even when a group has no findings. Write short sentences. Use plain words. Do not use em dashes.

After the report, stop. Make no edits and no further recommendations unless the owner asks.

## This audit does not

- Edit any file.
- Judge whether the skill's method is right.
- Decide which conflicting rule wins unless the skill already names an authority.
- Add rules. If a fix needs a new rule, say so and leave it to the owner.
