# Where the work stands

A new conversation reads this file first, then `AGENTS.md`. It stays under one screen and is rewritten at the end of
every session. The history is in `log/`.

## Now

- The folder was copied from the starter kit. The set-up below has not been done yet.

## Waiting for the author

1. Answer the set-up questions below.
2. Put the first files in the inbox: three to ten documents that matter, and a few spoken or typed minutes on what the
   project is about.

## For the agent: the set-up, in this order, before anything else

Explain each step in plain words before you take it. Ask one question at a time, each with a suggested answer. If a step
is declined or fails, leave it here marked as open, say why, and go on.

1. **The questions.** The project's full name; one paragraph on what it is and what it should produce; who must never be
   named; where the inbox should be (suggest `~/dev/inbox/<project>`, where `~` means the user folder; the inbox is the folder where new files wait, under their own names, until they are deposited).
2. **The level.** Explain light and full in two sentences (`AGENTS.md`, "How much structure this project uses").
   Recommend light, unless the author says that a funder, a board, an authority, a publication or a court will rely on
   the statements. Write the answer into `AGENTS.md`.
3. **The blanks.** Fill in `AGENTS.md`, `README.md` and `tools/config.py` from the answers, and create the inbox. The
   blanks are marked ‹like this›. Leave one that the author cannot fill yet, and say which.
4. **Python's name.** Run `python --version`. If only `python3` or only `py` works, change `"command": "python"` in
   `.claude/settings.json` to that name, because this setting starts the guard, and say why. Then add
   this line to `AGENTS.md`: "On this computer Python is started with `<name>`, also where a file here says `python`."
5. **Git.** Explain that Git keeps every earlier version, so nothing written here is lost, and that a commit is one
   saved step. Run `git init`. If Git does not know the author's name and e-mail address, ask, and set them. Commit.
6. **The guard.** Explain that a small program refuses the agent's attempts to change `raw/`. Test it: use the Write tool
   to create `raw/guard-test.md`. A refusal is the right result. If the file is created, delete it and tell the author
   that the originals are not protected yet (`tools/README.md`, "If the guard does not run").
7. **Finish.** Remove this set-up list, write what was tested and when, and commit. Then ask the author to put the first
   files in the inbox and to type `/deposit`.
