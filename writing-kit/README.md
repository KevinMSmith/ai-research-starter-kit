# The writing kit: the agent writes for you

*About five minutes to read, and ten to install.*

## The problem

An agent writes, unless told otherwise, for a reader who already knows what it knows. This is typical:

> "Sync fails > 2 GB, use chunked upload or bump the quota."

A reader from outside the field needs this:

> "Files larger than 2 GB are not copied to the online folder. You can either let the program send them in smaller pieces,
> which costs nothing, or buy more space."

The kit tells the agent once who you are, what you know, and what must be explained. It then applies in every
conversation on the computer.

## What it installs

The files go into the folder `.claude` in your user folder, where Claude Code keeps its settings.

| File | What it does |
|---|---|
| `user-instructions.md` | says who you are, how much work you want, and how a new project begins; every conversation reads it first |
| `output-styles/plain-teaching.md` | twelve rules for clear writing, with an example |
| `skills/plain/SKILL.md` | the command `/plain`: explain the last answer, or a document, again for a newcomer |
| `agents/second-reader.md` | a second agent that reads a finished text as a newcomer and lists what it could not follow |

## Installing it

It needs Python ([guide 5](../guide/05-tools.md)). Open the kit's folder in the Code tab and write:

> Fill in `writing-kit/user-instructions.md` with me. Ask one question at a time. Then run `writing-kit/install_kit.py` and
> explain what it reports.

The program keeps what is already in your own instructions and makes a copy of the settings before it changes them. It
begins to work in the **next** conversation. To remove it, write to the agent: "Run
`writing-kit/install_kit.py --uninstall`."

Without Python, ask the agent to fill in the text with you. Then open **Settings** in the Claude app, find the instructions
for Claude, and paste the text there without its first paragraph. Those instructions apply to the chat. For the Code
tab, ask the agent to copy the most important sentences into the `AGENTS.md` of your project folder.

## Making it yours

- **Name your field precisely**, so that the agent does not explain your own profession to you.
- **Add little.** Every conversation reads all of it, and an outdated line is followed as well. Before you add a line, ask whether you have
  really corrected this twice.
- **Change the copy in this folder, and install it again.** The program replaces only the text that
  the kit put there before, and keeps what you wrote yourself.
- **Before you send a long text to somebody**, write: "Ask the second-reader agent to read ‹file›. The reader already
  knows ‹…›." It lists much more than it should if you do not say what the reader knows.
