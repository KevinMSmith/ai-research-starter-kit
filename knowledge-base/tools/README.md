# tools — the scripts

The agent runs them for you, from the project folder. They need Python 3.10 or later.

| Script | What it does | Needs |
|---|---|---|
| `deposit.py` | `add` copies a file from the inbox into `raw/` under its ID, checksums it and lists it in `raw/MANIFEST.md`; `verify` proves that nothing in `raw/` has changed; `next <CLASS>` gives the next free ID | nothing beyond Python |
| `extract.py` | renders each deposit to plain text with numbered paragraphs in `sources/<ID>.md`; replaces speaker names in Teams transcripts with "Speaker 1", "Speaker 2" unless told otherwise | `python -m pip install pypdf python-docx python-pptx openpyxl`, once, for PDF, Word, PowerPoint and Excel files |
| `transcribe.py` | transcribes a recording (m4a from a phone, mp3, wav, mp4) on this computer, with the speakers labelled, and writes a `.vtt` file in the layout of a Teams transcript and a `.txt` file with one paragraph per speaker turn beside the recording; nothing is uploaded | ffmpeg and NVIDIA's NeMo-Speech.cpp with its two models (about 800 MB, downloaded once); the description at the top of the script says how to get them |
| `config.py` | the one setting: the inbox folder | |
| `hooks/guard_raw.py` | the guard hook: Claude Code runs it before every edit and every shell command, and it refuses any that would change `raw/` | nothing beyond Python; switched on in `.claude/settings.json` |

## If the guard does not run

Claude Code starts the guard as `python` with the script's path (`.claude/settings.json`), with no shell in between,
so it does not need Git Bash. Two things can still stop it, and both are fixed in `.claude/settings.json`:

- **The command `python` is not found.** On a Mac, Python is often installed as `python3` only: change `"command":
  "python"` to `"command": "python3"`. On Windows, if `python` opens the Microsoft Store, use `"command": "py"`.
- **The setting was not read.** The project's settings are used only in a folder that you have marked as trusted. Trust
  the folder when the program asks (in VS Code, leave Restricted Mode), and start a new conversation.

Then repeat the check in `PROGRESS.md`: the agent's attempt to write `raw/guard-test.md` must be refused.

The guard sees what the agent does with its own tools and commands. It does not see what a program does by itself, such as
a Python script that opens a file in `raw/`. `python tools/deposit.py verify` finds such a change afterwards, and Git can
restore a file that was committed. Keep a copy of important originals in a second place all the same.
