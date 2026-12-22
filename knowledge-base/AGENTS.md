# ‹Project name›

‹One paragraph, kept current: what this project is, who it is for, what it should produce, and where it stands. For
example: "The renovation of our summer house, 2027: the quotations, the e-mails with the builder, the drawings and my
own notes, so that every decision and every price can be found again and traced to a document."›

`PROGRESS.md` says where the work stands and is read first. `DECISIONS.md` holds the decisions with their dates and
reasons. `log/` holds the history, one file a month.

## How much structure this project uses

**Level: ‹light, or full›.** The set-up asked the author and wrote the answer here.

- **Light** is the default: the originals, each original as text, and one page, `kb/summary.md`, that says what the
  material holds. Detailed notes on a source are made when the source is first used, not in advance. *Why:* in the
  projects this template comes from, most of the notes made in advance were never read again.
- **Full** adds a card for every source (an index of what it holds) and pages by subject in `kb/`. It costs much more
  text to make and to check. It pays when statements go to somebody who will rely on them, for example a funder, a
  board, an authority, a publication or a court.

## The folders

Everything goes one way: from the inbox to the originals, to their text, to the knowledge pages, to the products.

| Folder | What it holds | Who writes it | Changes? |
|---|---|---|---|
| inbox (outside this folder; its place is in `tools/config.py`) | files as they arrive | the author | yes |
| `raw/` | the originals, each under a short ID, listed with a checksum in `raw/MANIFEST.md` | `tools/deposit.py` | never |
| `sources/<ID>.md` | each original as plain text with numbered paragraphs | `tools/extract.py` | made again from `raw/` |
| `sources/cards/` | full level, or when a source is first used: the card of a source | the agent | when wrong |
| `kb/` | the summary page; at the full level, pages by subject | the agent | yes |
| `products/` | what is made from it: letters, reports, slides, lessons | the agent and the author | yes |
| `research/`, `plan/` | online research with its sources; plans | the agent | yes |

`research/`, `plan/`, `products/` and `sources/cards/` do not exist yet. A folder is made when its first file is
written, not before.

## IDs

An ID says what a thing is and in which order it came. `python tools/deposit.py next K` gives the next free number. A
later version of a document is a new entry beside the old one (`D04-r2`).

| Letter | What it is | How much weight it has |
|---|---|---|
| `K` | what the author said or dictated | the author's position; the later one wins |
| `M` | a meeting or a talk: its transcript | what was said |
| `E` | an e-mail thread | what was written |
| `D` | a document: a report, a contract, an offer, a drawing, a note | as its author and date warrant |
| `R` | a paper or a book chapter | what it claims |
| `X` | data: a spreadsheet, measurements | measured, calculated or estimated, as labelled |

## The rules

1. **Originals are never changed.** Nothing in `raw/` is edited, renamed or deleted. A guard (`tools/hooks/guard_raw.py`)
   refuses the agent's attempts, and `python tools/deposit.py verify` shows any change that was made in another way.
   *Why:* "where does this come from?" must be answerable a year later.
2. **Every statement says what it rests on.** A fact, a number or a promise in `kb/` or in a product names the passage
   it comes from (`M03¶12`, paragraph 12 of the third meeting), or stands under the heading `### Inferred`. *Why:* a
   capable model fills gaps in fluent language; this makes each gap visible.
3. **What a person said and what the agent concluded stay apart.** *Why:* a guess that is written as the author's
   opinion will be repeated as the author's opinion.
4. **Every number has its unit and its basis**: measured, calculated, estimated, or stated by somebody.
5. **The later word wins.** When a later decision contradicts an earlier one, the later one stands, `DECISIONS.md`
   records the change, and the earlier text is kept and marked as replaced.
6. **People.** ‹Who is never named or described here, for example pupils, patients, customers.› What the agent reads is
   sent to the maker of the model.
7. **The size of the answer fits the question.** The agent does what was asked, at the size that was asked for. If it
   thinks that more is needed, it says so in one sentence. *Why:* the author must read everything it makes.
8. **Look at the result before calling it done.** A slide is rendered and looked at, a calculation is made a second
   time in another way, a program is run. A search that finds nothing is first tried on something it should find.
9. **Before something leaves this folder**, a second agent that did not write it compares each number, name and promise
   with its source, and lists what does not agree.
10. ‹Add a correction here when the author has made it twice, with its reason. Take out a rule that no longer helps.›

Agreement with a summary or a plan is not permission to start. Wait for a clear instruction.

## Names of things

| Write | Never write |
|---|---|
| | |

## How a session runs

1. `/start` reads `PROGRESS.md` and this file, checks `raw/`, and lists what is new in the inbox.
2. One task, one conversation. The next task starts in a new conversation, because the files hold the memory.
3. A decision that the agent takes alone is written down with its reason, so that the author can strike it. At most
   five questions wait for the author at any time, each with a recommendation.
4. `/close` writes the log, rewrites `PROGRESS.md` on one screen, and saves the step in Git.
5. This file stays under 200 lines. A rule for one kind of task belongs in that task's skill, and a rule that a program
   can enforce belongs in a program.

## The author

‹What the author knows well and what must be explained; the language to answer in, if it differs from the author's own
instructions in the user folder.›
