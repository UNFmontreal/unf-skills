# unf-skills

Claude skills for running the UNF (Unité de neuroimagerie fonctionnelle, Montréal).

## What is this?

Running the UNF relies on a lot of know-how that is rarely written down: how to create a user account, how to fix the reservation website, what to do when a server goes down, how to send invoices. When the person who knows leaves, that knowledge leaves too.

This repository turns that know-how into **[skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)**: short, structured instructions that [Claude](https://claude.com/claude-code) can follow to help UNF staff do a task step by step. Each skill is also plain Markdown, so it doubles as human-readable documentation.

Inspired by [Mila's skills](https://docs.mila.quebec/ai/mila_skills/).

## What's covered

Skills are grouped by area (see [issue #1](https://github.com/UNFmontreal/unf-skills/issues/1) for the full list and progress):

| Area | Examples |
|---|---|
| **IT** | create a UNF account, maintain the servers, manage the reservation website, handle IT crises |
| **Budget** | send invoices to researchers, monitor payments, manage the budget |
| **Operations** | onboard a new project, MRI safety, weekly QA, scanner downtime, usage reports |

## Repository layout

```
skills/
  <skill-name>/
    SKILL.md        # when to use it, prerequisites, steps, pitfalls, contacts
    ...             # optional scripts, templates or reference files
```

## Using the skills

1. Install [Claude Code](https://claude.com/claude-code) (desktop app or CLI).
2. Clone this repository:
   ```bash
   git clone https://github.com/UNFmontreal/unf-skills.git
   ```
3. Copy (or symlink) the skills you need into `~/.claude/skills/`, or open Claude Code inside this folder.
4. Ask Claude in plain language, e.g. *"Create a UNF account for a new student"*. Claude picks the matching skill.

## Contributing

- One task = one folder in `skills/` with a `SKILL.md`.
- Write steps someone new could follow: commands, links, who to contact, known pitfalls.
- **Never put passwords, tokens or other secrets in this repository.** Say where they are stored instead.
- Open an issue or pull request to propose a new skill.
