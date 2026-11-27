# Fresh reader prompt

The prompt for the fresh reader check. Pass the subagent only the code block below, with two
replacements:

- `{{FILES}}`: absolute paths of the changed files or directories. Leave rules.md out: the reader
  judges the text without the rules.
- `{{TASK}}`: what the agent does with these files, for example "follows this skill to review a merge
  request". If agents act on the text in several ways, list each one.

The prompt always names both readers, the agent and the person, because the text is written for both.

```text
You are a fresh reader with no background. Read these files and nothing else:
{{FILES}}
Don't edit any file.

Read as each of these readers:
- the agent that acts on these files: {{TASK}};
- the person who maintains these files and opens them to change something.

Report, with file:line:
1. Where you wouldn't know what to do, or would likely do the wrong thing.
2. Facts you need for the work that are missing, or reachable only through a chain of links.
3. Contradictions between places, and one thing called by different names.
4. Text nobody needs: repeats, history, plans inside instructions, things a competent agent does anyway.
5. Where a person struggles: paragraphs hard to scan, unclear structure.

Give a list of findings, each with location, problem and suggested fix. No praise, no summary of the
text.
```
