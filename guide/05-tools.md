# 5. Tools and faults

*To look things up in. What each program is for, how to install it, and what to do when something fails. Read on the
makers' pages in December 2026.*

You need only the first program to begin. Add the others when a task asks for them. The agent can install most of them
for you: "Explain what Python is, then install it for me and check that it works."

| Program | What it is for | When you need it |
|---|---|---|
| **Claude app** | the agent, in the Code tab | from the beginning |
| **Python** | runs the small programs of the kit | for the writing kit and for a knowledge base |
| **Git** | keeps every earlier version of your files | for a knowledge base |
| **VS Code** | a free editor from Microsoft that shows a folder and the agent side by side | if you read and change many text files yourself |
| **A GitHub account** | an online copy of a project and its history | when you want a second copy or work with others |
| **A dictation program** | speech becomes text in any program | when typing holds you back |
| **A transcription program** | a recording becomes text with its speakers | when meetings are part of the material |

## Installing

**The Claude app.** [claude.com/download](https://claude.com/download) for Windows and Mac; there is a trial version for
Linux. The agent is in the tab **Code** at the top of the bar on the left, and it needs a paid plan.

**Python.** Windows: `winget install --id Python.Python.3.13 --scope user`, which the agent can run. Mac: the installer from
[python.org](https://www.python.org/downloads/). The Python of the program Homebrew refuses the kit's additional
packages, so use the installer.

**Git.** Windows: [git-scm.com/downloads/win](https://git-scm.com/downloads/win); accept every suggestion of the installer. Mac: open the
program Terminal and type `xcode-select --install`.

**VS Code, instead of the app.** Install it from [code.visualstudio.com](https://code.visualstudio.com), press `Ctrl+Shift+X`
(`Cmd+Shift+X` on a Mac), search for **Claude Code**, and install the extension published by Anthropic. Open your folder with **File**, **Open
Folder**, and trust it. Open any file and press the Claude icon at the top right. It is the same agent, with the same
commands. VS Code also has a chat window of its own, GitHub Copilot, which is a different service; you do not need it.

**GitHub.** An account at [github.com](https://github.com/signup) is free and includes private projects. A copy there
contains everything that is saved in the project, also the originals and all earlier versions, and GitHub belongs to
Microsoft. Do not use it for a project that holds other people's personal or confidential documents; use an external disk
instead. For other projects, say to the agent: "Set up a private copy of this project on GitHub, explain each step, and show
me that it is private before you send anything."

## Dictation

Speaking gives the agent more background than typing, because it costs less effort. Try the function that you already
have: `Windows key + H` on Windows, and the microphone key on a Mac or a phone. If you use it daily, a separate program such as
[Wispr Flow](https://wisprflow.ai) handles names and mixed languages better, after you have added your own words to its list.
It has a free level with a weekly limit. Look in its privacy settings for the choice about training, and remember that
the sound is processed on the maker's computers.

## Recordings of meetings

Tell the people in the room first, and say why.

- **Teams and Zoom** make a transcript themselves when the organiser switches it on.
- **[Meetily](https://meetily.ai)** transcribes on your own computer, so the sound is not uploaded. If you connect an outside AI
  service for its summaries, the text is sent there. The free edition does not
  separate the speakers.
- **A recording that you already have**: each knowledge base contains `tools/transcribe.py`, which transcribes on your own
  computer and separates the speakers. Say: "Install what `tools/transcribe.py` needs, as its description says, and test
  it on a short recording." It has been tested on Windows only. An hour of sound takes roughly half an hour on an
  ordinary laptop.

## When something fails

Describe to the agent what you see, or paste a picture of the message. If the agent itself does not start:

| What you see | What to do |
|---|---|
| The Code tab asks you to upgrade | The account that you signed in with has no paid plan. Check it under Settings |
| "Error 403" | Sign out and in again. At work, the network may block the service; ask the IT department whether it blocks `claude.ai` |
| "SSL certificate verification failed" | The network at work inspects encrypted connections. Ask the IT department which certificate Claude Code should use (the setting is called `NODE_EXTRA_CA_CERTS`) |
| "Authentication required" or "Not logged in" | Sign in again in the Claude app. In VS Code, type `/login`. If it returns every day, check that the computer's clock is right |
| "You've hit your session limit" | Your plan's use for these hours is finished. Wait until the time shown, or type `/usage` to see what is left |
| In VS Code, the agent's panel does nothing | The folder is in Restricted Mode. Press **Manage** in the bar at the top, and then **Trust** |
| `python` opens the Microsoft Store | Use `py` instead of `python`, and tell the agent |
| The agent asks for permission all the time | Choose the mode Auto when you know its habits. A second AI program then checks each action instead of you |

## Terms used

- **Extension**: a small addition that is installed inside another program.
- **Package**: a ready-made piece of Python that does one thing, for example reading a PDF file.
- **Terminal**: a window in which you type commands instead of pressing buttons. The agent uses it for you.
