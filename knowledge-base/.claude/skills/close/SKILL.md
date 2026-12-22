---
name: close
description: Use when a piece of work is finished, before the conversation ends. Writes the log, rewrites the page that says where the work stands, checks the originals, and saves everything in Git.
---

# Close a piece of work

The record is in the files, not in the conversation. Without this step the next conversation starts without a memory.

1. **The log.** Add one block to `log/<year>-<month>.md` in the shape of `templates/log-block.md`: what was asked, what
   was made, what was decided without asking and how to undo it, and what is open. Take the date and time from the
   computer (`date`), not from memory.
2. **Where the work stands.** Rewrite `PROGRESS.md` on one screen: the present state, what was checked, and at most five
   questions for the author, each with a recommendation. Remove what is no longer true. History belongs in the log.
3. **Corrections.** If the author corrected something for the second time, now or in an earlier session, put it where it
   will act: a step of one task in that task's skill, a thing that a program can check in a program, otherwise one line
   in `AGENTS.md`. Ask the author whether it holds for all their projects; if so, it belongs in their own instructions
   in the user folder.
4. **Check** with `python tools/deposit.py verify` and `git status --short`.
5. **Save**: one commit that says what and why, naming the files, and `git push` if there is an online copy.
6. **Tell the author** in at most ten sentences what was done, what to look at first, and what to decide.
