# 4. A knowledge base: one folder for a long project

*About ten minutes to read, and half an hour to set up. A knowledge base is here a project folder in which the agent
keeps the originals, their text, and notes that name their source.*

## When it pays

Use it when a project lasts for months, has many documents that you come back to, and somebody will ask "where does this
come from?" Examples are a building project, a court case, an association's work, a course, a family history, or a
study with interviews.

**Do not use it for** a single text, a small program, or a question that you will not ask again. An ordinary folder with a
`PROGRESS.md` is enough there. A structure that the work does not need costs time every week.

## The method

1. **An inbox.** New files wait in one folder, just as they arrive: PDF and Office files, transcripts, photographs, your own
   dictations, and e-mails that you have saved as files.
2. **The originals.** The agent copies each file into the folder `raw/` under a short name such as `E03` (the third
   e-mail). Nothing there is ever changed. A small program refuses the agent's attempts to change it, and a second one
   shows afterwards whether anything was altered.
3. **The text.** Another small program makes a plain text with numbered paragraphs from PDF, Word, PowerPoint, Excel and
   text files, from transcripts of Teams (`.vtt`) and from e-mails (`.eml`). Classic Outlook saves e-mails as `.msg`, which the
   program cannot read, so save them there as text. Scans and photographs are read by the agent itself, and you must
   check what it read. `E03¶4` then means
   the fourth paragraph of the third e-mail, and you can open it within seconds.
4. **The notes.** The agent keeps a summary of what the material says. Each statement names its paragraph, or it is marked
   as the agent's own conclusion.
5. **The products.** Letters, reports, slides and decisions are written from the notes. Before one leaves the folder, a
   second agent compares its numbers, names and promises with the sources.
6. **The state.** `PROGRESS.md` says on one screen where the work stands. `DECISIONS.md` says what was decided, when and
   why. Git, a free program, keeps every earlier version of all this.

## Two levels

**Light** is the usual choice: originals, their text, and one summary page. Detailed notes on a document are made when it
is first used.

**Full** adds a short record for every source and pages by subject. It takes the agent far more text and you far more
checking. It pays when others will rely on the statements: a funder, a board, an authority, a publication or a court.

The reason for beginning with the light level is a measurement. It covers one month in the projects that this template comes from.
In several of them, most of the detailed notes that had been written in advance were not opened in that month. The page on
the present state was used most.

## Setting it up

You need the Claude app, and two free programs that the agent helps you to install: Python, which runs the small
programs, and Git, which keeps the versions ([guide 5](05-tools.md)).

1. Download and unpack the starter kit. Open its folder in the Code tab, as in [guide 1](01-try-it.md).
2. Write: "Read START-HERE.md and set me up." The agent asks a few questions, explains each step before it takes it,
   and makes a new folder for your project.
3. Open the new project folder in the Code tab, and type `/start`.

Commands for the rest of the time, typed in the message box:

| Command | What it does |
|---|---|
| `/start` | reads where the work stands, checks the originals, and lists what is new in the inbox |
| `/deposit` | takes the files from the inbox: original, text, summary |
| `/integrate` | full level only: brings the pages up to date from new sources |
| `/close` | writes down where the work stands and saves it |

You can also say it in your own words, for example "deposit the new e-mails".

## What it does not do

- It does not make the notes true. It makes them possible to check.
- The guard on `raw/` stops the agent's ordinary mistakes. It does not stop a program that the agent starts, or a broken
  disk. Keep a second copy somewhere else.
- It does not make a file safe to send to Anthropic. [Guide 2](02-privacy-and-plans.md) applies to everything in it.
- It does not forget. An original is not removed again once it is deposited, and Git keeps a copy even if you delete the
  file. Look through the inbox before you type `/deposit`, and take out what the agent may not read.

## Terms used

- **Git**: a free program that keeps every earlier version of the files in a folder. A saved step is called a commit.
- **Python**: a free programming language. The kit's small programs are written in it.
- **Inbox**: the folder where new files wait.
