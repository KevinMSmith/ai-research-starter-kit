---
name: start
description: Open a session in this project. Reads where the work stands and the rules, checks that the originals are unchanged, lists what is new in the inbox, and reports in a few sentences.
disable-model-invocation: true
argument-hint: "[what to do first]"
---

# Open the session

1. Read `PROGRESS.md`, then `AGENTS.md`.
2. If `PROGRESS.md` lists set-up steps for the agent, this is a new project: carry them out first, with the author, and
   skip the rest of this list until they are done.
3. Run `git status --short` and `python tools/deposit.py verify`. If files are left unsaved, or the check reports a
   problem, explain it first. Leave unsaved files alone when another conversation may still be working on them.
4. List the files in the inbox (its place is in `tools/config.py`) that are not in `raw/MANIFEST.md` yet.
5. Report in at most ten sentences: where the work stands, what waits for the author, what is new. Say so if
   `PROGRESS.md` names a date that has passed or something that is no longer true. Then do what the author asked
   ($ARGUMENTS), or wait.
