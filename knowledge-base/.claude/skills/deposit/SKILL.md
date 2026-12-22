---
name: deposit
description: Use when a file is in the inbox of this project, or the author names a file to keep, for example a transcript, a dictation, a letter, a contract, an e-mail, a paper or data. Copies it unchanged into raw/ under an ID, makes its text, brings the summary page up to date, and saves the step.
---

# Deposit: from the inbox into the project

1. **Identify** each file: what it is, its date, and its ID letter from the table in `AGENTS.md`. The next number comes
   from `python tools/deposit.py next <LETTER>`. If the letter is not clear, choose the nearest one and say so.
   Leave a file that does not belong to this project in the inbox, and tell the author: an original is not removed again
   once it is deposited.
2. **Copy** with `python tools/deposit.py add "<file name in the inbox>" <ID> "<what it is, in one line, with its date>"`,
   then `python tools/deposit.py verify`. The one-line description is the index of the project's sources, so make it
   specific. The script refuses a file that is already deposited. The inbox keeps its copy; the author may empty it.
3. **Make the text** with `python tools/extract.py <ID>`. If a package is missing, the script names the command that
   installs it. Look at the result. A scan or a photograph gives no text, and pictures inside Word and PowerPoint files are
   counted but not read. Read such a picture, and a kind of file that the script does not know, yourself if you can. Write
   what you read into `sources/<ID>-read.md`, in numbered paragraphs, with the note "read by the agent, not checked", and tell
   the author which files this concerns.
4. **Read the text**: all of it up to about 50 pages; of a longer one, the contents and the parts that matter here, and
   write in the summary how much was read.
5. **Update what the project knows.** At the light level, bring `kb/summary.md` up to date: what is new, what changed,
   what disagrees with an earlier source, each statement with its passage (`E03¶4`). At the full level, write the card
   first (`templates/card.md`), then the pages (skill `integrate`).
6. **Save** once for all files of this round, with a message that names the IDs, for example "Deposit E03: the builder's
   answer of 3 March".
7. **Report** in two or three sentences what is new, and anything that contradicts an earlier source.
