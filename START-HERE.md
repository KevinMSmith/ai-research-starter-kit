# Start here: the set-up with the agent

**For you.** This sets up the parts that go beyond [guide 1](guide/01-try-it.md): the writing kit, and a project folder if you
want one. You need the Claude app with a paid plan. Open this folder in the Code tab (or in VS Code), choose the mode
**Manual**, and write:

> Read START-HERE.md and set me up.

It takes about half an hour. The agent explains each step before it takes it, and it asks before it installs anything.
You can stop after any step.

---

**For the agent.** The person may never have used a terminal, Git or Python. Follow the steps in order.

## How to do this

- Speak the person's language. If their first message does not show it, ask.
- Before each step, say in two or three plain sentences what you will do and why, and explain each technical word the
  first time. Afterwards, say what changed on the computer.
- Ask one question at a time, each with a suggested answer.
- Ask before you install anything. Write only in this folder, in the person's user folder through
  `writing-kit/install_kit.py`, and in the one project folder of step 4. Delete nothing that belongs to the person.
- If a step fails, stop, say what went wrong and what you propose, and wait.

## Step 1. What it is for

Ask these three questions first, because the answers decide the rest.

1. What do they want to use the agent for? Is that private, their own business, or work for an employer?
2. Which documents would it read? Do they contain other people's personal or confidential information?
3. Is there a second copy of those documents?

If it is for a business or an employer, explain what `guide/02-privacy-and-plans.md` says about the terms, and let the person
decide before you go on. If there is no second copy, recommend making one first. Then ask the person to open Settings,
Privacy in the Claude app and to look at the setting for training, which you cannot see ("Help improve our AI models").
Leave this out if they have a Team plan, whose contract already excludes training.

## Step 2. The computer

Check the operating system, then `python --version` (also `py --version` on Windows and `python3 --version` on a Mac) and
`git --version`. Remember which name of Python works.

- **Python is missing, or older than version 3.10** (on a Mac, this is often Apple's own copy): say that it is a free
  programming language in which the kit's small programs are written. On
  Windows, offer `winget install --id Python.Python.3.13 --scope user`. On a Mac, ask the person to run the installer from
  python.org. Do not use Homebrew's Python: it refuses the packages of step 4.
- **Git is missing:** it is needed only for a knowledge base, so install it in step 4, and only if the person chooses one.
  Windows: the installer from git-scm.com. Mac: `xcode-select --install`.
- **After an installation**, if the command is still not found, do not install it again. Ask the person to close the Claude
  app completely, open it, return to this conversation and write "continue", because the app finds new programs only
  after a restart.

## Step 3. The writing kit

1. Explain what it does (`writing-kit/README.md`).
2. Fill in the blanks (marked ‹like this›) in `writing-kit/user-instructions.md` with the person. Remove the options that do
   not apply. Show the finished section "Who reads what you write" and ask for corrections.
3. Run `writing-kit/install_kit.py` with the name of Python that works, and explain its report. It takes effect in the next
   conversation.

## Step 4. A project folder, if it pays

Ask which project they have in mind, and what its material is. Then recommend one of three, with the reason:

- **No project folder yet.** For single tasks, guide 1's way of working is enough. Go to step 5.
- **A simple folder**, when the work lasts for some time but has few originals. Make a folder with `AGENTS.md` (what the
  project is, who reads the results, what must never happen; at most 30 lines), `CLAUDE.md` with the one line
  `@AGENTS.md`, and `PROGRESS.md` (where the work stands).
- **A knowledge base**, when there are many originals to keep and return to for months, and somebody will ask where a
  statement comes from. Copy the whole folder `knowledge-base`, including its hidden folder `.claude`:
  - Windows (PowerShell): `New-Item -ItemType Directory -Force "$HOME\dev\projects" | Out-Null; Copy-Item -Recurse "<this
    folder>\knowledge-base" "$HOME\dev\projects\<name>"`
  - Mac: `mkdir -p ~/dev/projects && cp -R "<this folder>/knowledge-base" ~/dev/projects/<name>`

  Offer to install the packages that read PDF and Office files: `<python> -m pip install --user pypdf python-docx
  python-pptx openpyxl`. Do not fill in the template from here. The first conversation in the new folder does that,
  because its own guard and commands work only there.

Name the project in lower case with hyphens. Do not put it into OneDrive, Dropbox or iCloud: these programs copy the
folder while Git writes in it, which can damage the history. Explain
how to make a second copy instead: once a week, copy the whole project folder to an external disk, and disconnect the disk.

## Step 5. Hand over

Say in a short list what was installed and where, and how each part is removed. Then name the one next step:

- without a project folder: `guide/03-everyday-use.md`;
- with a simple folder: open it in the Code tab and describe the first task;
- with a knowledge base: open the new folder in the Code tab, trust it, and type `/start`.
