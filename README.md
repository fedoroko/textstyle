# textstyle

A plugin for Claude Code and Codex. It teaches the agent to write technical text that both people and
agents read: skills, agent prompts, CLAUDE.md and AGENTS.md, specs, READMEs. The goal is text that is
easy for a person to read and holds everything an agent needs to do the work.

Status: draft, version 0.1.0.

## How it works

- **SessionStart hook** adds the core, [hooks/core.md](hooks/core.md), to the context of every session.
  The core says which files the rules cover and asks the agent to load the skill even for a one-line
  edit. It holds no rules itself. Nobody needs to add anything to CLAUDE.md or AGENTS.md.
- **The `tech-writing` skill**, [skills/tech-writing/SKILL.md](skills/tech-writing/SKILL.md): one
  procedure for any change, from one line to a full cleanup. Read, audit the facts, write, check, tell
  the user. The size of the change only decides which checks run.
- **Rules**: [references/rules.md](skills/tech-writing/references/rules.md).
- **Fresh reader**: a subagent with no context; its prompt is in
  [references/fresh-reader.md](skills/tech-writing/references/fresh-reader.md).
- **Lint**: [scripts/lint.py](skills/tech-writing/scripts/lint.py) finds marker words, long sentences,
  broken links and anchors, and sentences repeated across files.

```bash
python3 skills/tech-writing/scripts/lint.py <files or directories>
```

## Install

- **Claude Code**: from the shell,

  ```bash
  claude plugin marketplace add fedoroko/textstyle
  claude plugin install textstyle@textstyle
  ```

  Or in a terminal session, `/plugin install textstyle --marketplace fedoroko/textstyle` (Claude Code
  2.1.275 or later). The plugin loads in sessions started after the install.

- **Codex**: from the shell,

  ```bash
  codex plugin marketplace add fedoroko/textstyle
  codex plugin install textstyle@textstyle
  ```

  Or install `textstyle` from the plugin browser (`/plugins` in the CLI, the Plugins tab in desktop).
  Then trust the hooks with `/hooks`: Codex doesn't trust plugin hooks on install, and without them
  the core isn't loaded. After any change in `hooks/`, trust them again.

- **Local copy, for development**: `claude --plugin-dir <path to this repository>`.

## Not verified yet

- Whether the SessionStart text reaches the model in Codex. In Claude Code it does.
- Whether Codex accepts `hooks/hooks.json` in the same format as Claude Code, and whether plugin hooks
  run in the Codex CLI and not only in desktop.
- Whether Codex installs a plugin that sits at the root of its marketplace
  (`.agents/plugins/marketplace.json` points to `./`).
- How reliably the skill gets loaded. In one Claude Code run, a one-line CLAUDE.md edit loaded it.

## Where to change what

| What | Files |
|---|---|
| A rule | `skills/tech-writing/references/rules.md` |
| The procedure and the checks | `skills/tech-writing/SKILL.md` |
| What the agent sees in every session | `hooks/core.md` (keep it short). `hooks/session_start.py` reads it and `hooks/hooks.json` runs the script. After a change in `hooks/`, trust the hooks in Codex again |
| The fresh reader prompt | `skills/tech-writing/references/fresh-reader.md` |
| Mechanical checks (markers, length limit) | `skills/tech-writing/scripts/lint.py`, described in `SKILL.md` |
| Version and description | `plugin.json` (read by Codex) and `.claude-plugin/plugin.json` (Claude Code), the same in both |
| Marketplace entries | `.claude-plugin/marketplace.json` (Claude Code) and `.agents/plugins/marketplace.json` (Codex) |
