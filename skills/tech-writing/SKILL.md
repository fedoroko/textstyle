---
name: tech-writing
description: "Rules and checks for technical text that people and agents both read: skills, agent prompts, CLAUDE.md and AGENTS.md, specs, references, contracts, READMEs. Use it whenever you write, edit, rewrite or review such a file, even for a one-line change, and whenever the user asks to clean up, shorten or review agent docs."
---

# tech-writing

The rules are in [rules.md](references/rules.md); this file says how to apply them. The steps are the
same for a one-line fix and for a full cleanup; the size of the change only decides which checks run.

## Invariants

- **A review changes nothing.** When the user asked only for a review, leave every file as it is.
- **The design isn't yours.** Moving, merging or cutting text, including moving a fact to another
  file, is yours to do. Creating, renaming or deleting files, and changing field names, contract values
  or status meanings, needs the owner: propose it to the user.

## Steps

1. **Read.** Read [rules.md](references/rules.md), then everything the change touches: the whole section
   you change, and the files that use the same names (grep for them). For a cleanup, every file in
   scope.
2. **Audit the facts.** For a change beyond one section, first list the facts in scope: rules, steps,
   values, names. For a large cleanup, keep the list in a scratch file outside the repository. For each
   fact ask who needs it now, and for what. Delete what nobody needs instead of moving it. If you can't
   name who needs a fact but can't rule it out either, ask the owner. If you can't ask, keep the fact
   and list it as an open decision.
3. **Write** by the rules. When the change fixes an agent's mistake, place it by
   [A correction is not an appendix](references/rules.md#a-correction-is-not-an-appendix). A sentence
   that can't be made concrete usually hides a decision nobody made: list it as an open decision
   instead of papering over it.
4. **Check** by [Checks](#checks).
5. **Tell the user** only what the result doesn't show: open decisions, facts you deleted from
   existing text, design proposals, and checks you skipped. Don't narrate how you applied the skill.
   If you rewrote text someone else wrote, ask them to check that it still says what they meant. For
   a cleanup, add a few lines on the main changes; the diff holds the rest.

**Review only.** Do steps 1 and 2, then run the lint and the fresh reader on the text as it is. The
findings are the result: give each one as file:line, the rule by its heading in rules.md, and the
suggested fix.

## Checks

Count the sections the change touches across all files.

| Check | One section | More than one section, or a new file |
|---|---|---|
| Kept facts are still there | — | yes |
| Deletion test | yes | yes |
| Lint | yes | yes |
| Fresh reader | — | yes |

**Kept facts are still there.** Go through the list from step 2: every fact you kept must still be in
the text.

**Deletion test.** For each sentence ask: what breaks if it goes? If nothing, delete it.

**Lint.** Run `python3 <skill dir>/scripts/lint.py <files or directories>`, where `<skill dir>` is the
directory you loaded this SKILL.md from. It exits with 1 only on broken links, and reports:

- marker words for history, plans, emphasis and blanket prohibitions (`legacy`, `currently`, `MUST`,
  `never`, `instead of`; the full list is `MARKERS` in the script). Each hit must earn its place.
  Reworded history ("old names still work") has no marker word, so the fact audit has to catch it;
- sentences over 30 words, code and paths not counted: split the ones that hold two thoughts;
- broken relative links and anchors;
- sentences repeated across files: keep one and link to it.

If the script can't run, do these checks by hand.

**Fresh reader.** Launch a subagent with no context and give it the prompt from
[fresh-reader.md](references/fresh-reader.md). Not every finding needs a fix, and each fix adds text:
fix what would make a reader act wrongly or miss a fact. A gap in the design is an open decision. If the host has no subagents, tell the user this check was skipped.
