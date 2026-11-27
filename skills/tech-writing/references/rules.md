# Technical text for people and agents

Follow these rules when you write or edit skills, agent prompts, CLAUDE.md and AGENTS.md files,
specs, references, contracts and READMEs. Code, commit messages and chat replies are out of scope, and
the language of a file follows the project's convention.

Each of these texts has two readers: the person who maintains it and the agent that acts on it. The
text must read easily for the person and keep every fact the agent needs to do the work. When the two
goals conflict, keep the fact and find a plainer way to say it.

## Content

### Name the job

Before writing, say in one sentence what the reader does after reading: follow a procedure, look up a
fact, make a decision. Open the file with that sentence, or put it in the description of a skill.

Split a file when its parts serve different jobs at different moments: instructions to follow, an
overview to orient, a changelog to look back. A CLAUDE.md that mixes facts and procedures for working in
one project is still one job.

### Write only what the reader can't know

The model and the maintainer already know good practice ("handle errors", "use clear names"). Write the
project's facts, decisions and boundaries. If a competent newcomer would do it anyway, cut it.

### Describe the current state

Write how things are now.

- **History** ("previously", "no longer", "legacy", "old keys still work") goes to the CHANGELOG if the
  project keeps one. Otherwise delete it: git already has it. Don't move it into another file.
- **Plans** ("deferred", "planned", "not implemented yet") go to a roadmap, which can be a README
  section. Instructions say only what to do now.

Example from a code-review plugin:

> Bad: "Fixing an MR is a planned extension, not a supported operation yet."
> Good: "In MR mode, don't launch the fixer."

## Structure

### Follow the reader's path

Put a choice first, then everything for each branch. Don't alternate branches paragraph by paragraph
("local… MR… task… local again… MR again").

### Put invariants in one block, at the top

An invariant is a rule whose breach does damage that is hard to undo: a wrong write, lost data, a
wrong target. Instructions that have such rules keep them in a short block near the start; everything
else is ordinary steps. Most READMEs and references have no invariants and need no block.

Emphasis (MUST, NEVER, bold for warning) is for this block only. Bold as a label at the start of a list
item is fine anywhere.

### Keep each fact in one place

A fact lives in one file, and other files link to it. A copy goes stale the day the original changes.

The exception is a section forwarded whole into another agent's prompt, such as rules a coordinator
passes to workers. Its reader can't follow links, so it carries the facts it needs. Say so in the
section's first line: "Include these rules in every worker's assignment."

### Make each section stand alone

A reader often lands on a section through a link or a search, without the text above it. A section
can rely on a link for details, but its own text must make sense without the section above:

- no numbering that runs on from the previous section;
- no "as described above";
- no "this" that points back across a heading.

Refer to a section or rule by its name, not its number: numbers shift when something is inserted.

### One item, one fact; one sentence, one thought

An item holds one fact or one step. Split an item that carries several conditions and reactions into
steps.

Aim for moderate sentences, around 15–20 words. Split a sentence because it holds two thoughts, not to
hit a number, and keep the links ("because", "so", "unless") when you do. Chopped fragments that lose
them read worse.

### Let the format follow the content

A numbered list is for steps in order, bullets for parallel items, a table for comparison, prose for
reasoning. Don't turn every line into a bullet or bold every phrase.

## Wording

### Write the shorter list, and make it complete

Pick the default from where the risk is:

- **Actions that write, delete or leave the machine**: list what is allowed; everything else is off.
- **Everything else**: list the few dangerous things, each with its reason.

A list of prohibitions is never complete, and the reader treats anything missing from it
as allowed. More than two or three "don't"s about the same thing mean you need an allow-list.

Examples from a code-review plugin that posts to GitLab, and from a coding agent:

> Bad: "Do not approve, merge, resolve discussions, edit comments, or change code or branches."
> Good: "The only write to GitLab is one coordinator comment. Everything else is read-only."
>
> Good deny-list: "Use any git command except `push` (the user reviews first) and `reset --hard`
> (it destroys uncommitted work)."

### Be concrete

Give a command, a path, a field name or a real example instead of a description. Examples in contracts
and templates hold real values, and the rules about the fields live in the text next to them.

### Use one term per concept

Call one thing by one name throughout: once it is a "job", it doesn't turn into a "check" or a "task".
If a term needs an "X is not Y" clarification, the name is wrong: rename it. If the name is fixed by
code or an external API, define it once where it is introduced.

### Give the reason when it isn't obvious

One clause is enough. A reason lets the reader handle cases the rule didn't foresee.

## Editing

### A correction is not an appendix

When an agent got something wrong, decide where the fix belongs:

| What went wrong | Fix |
|---|---|
| An existing rule was unclear | Rewrite that rule |
| A new invariant appeared | Add it to the invariants block |
| The agent tripped over a name or structure | Change the name or structure, not the text |
| A one-off slip | Write nothing. The same slip twice is not a one-off |

### Rewrite the section, not the sentence

After an edit, reread the whole section. It should read as if written in one go; if the new piece
doesn't fit, restructure. Look for something to merge or cut while you are there: a file that only
grows is decaying.
