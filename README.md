# Working with an AI agent in your own folders

*A free starter kit for people who are not programmers. Kevin Michael Smith, December 2026. The facts and prices were
read on the makers' pages on 23 December 2026.*

A chat with an AI answers questions. An **agent** works: it opens the files in a folder on your computer, writes and
changes documents there, runs small programs, and searches the web, while you decide what is right. This kit shows how
to use one for work that is larger than a single question: a renovation, a course, a small firm's offers and
correspondence, a family history, a research project.

It uses Claude Code, the agent of the company Anthropic. The method consists of ordinary folders and text files, so it
can move to another maker's agent ([guide 6](guide/06-staying-free.md)).

## The idea

An agent forgets each conversation when the next one begins, and it writes false statements as fluently as true ones.
Three habits answer both problems.

1. **The folder is the memory.** What must last is written into files that you own, not left in a conversation.
2. **The originals stay unchanged, and every statement names where it comes from.** You can then check any sentence.
3. **You correct a mistake once.** A correction that you have made twice becomes a written rule that the agent reads.

```mermaid
flowchart LR
  A[Your documents and what you say] --> B[Originals, kept unchanged]
  B --> C[Notes that name their source]
  C --> D[Letters, reports, slides, plans]
  D -- you read, check and correct --> C
```

*The diagram shows the path of your material: from the originals, through notes that point back to them, to the things
you make.*

## Where to start

| If you want to | Read | Time |
|---|---|---|
| see whether this is useful to you | [1. Try it on one folder](guide/01-try-it.md) | 15 minutes, with nothing to install but one program |
| know what may be sent, and what it costs | [2. Privacy, terms and plans](guide/02-privacy-and-plans.md) | 10 minutes; read it before you use other people's documents |
| work with it every week | [3. Everyday use](guide/03-everyday-use.md) | 10 minutes |
| keep a long project in order | [4. A knowledge base](guide/04-knowledge-base.md) | 10 minutes, and half an hour to set up |
| look up a program or an error | [5. Tools and faults](guide/05-tools.md) | when needed |
| stay independent of one company | [6. Staying free to change](guide/06-staying-free.md) | 5 minutes |
| use it in research | [7. For researchers](guide/07-for-researchers.md) | 10 minutes |
| learn more from good sources | [8. Learning](guide/08-learning.md) | 5 minutes |

There are also [four short examples](examples/README.md), a list of [prompts to copy](prompts.md), and a
[presentation](slides/working-with-an-ai-agent.pdf) of 19 slides that explains the idea to others.

## What is in the folder

- `guide/`: the eight guides above.
- `examples/`: four invented examples from different kinds of work.
- `START-HERE.md`: instructions that the agent follows to set up the rest with you.
- `writing-kit/`: a text that tells the agent who you are, so that it writes for you ([explained here](writing-kit/README.md)).
- `knowledge-base/`: the template of a project folder.
- `prompts.md` and `slides/`.

**To get the kit:** you can read everything on [its GitHub page](https://github.com/KevinMSmith/ai-research-starter-kit)
without downloading it. To have the files on your own computer, press the green button **Code** on that page, then
**Download ZIP**, and unpack the file (on Windows, press the right mouse button on it and choose **Extract All**).

## What it does not promise

The agent makes mistakes, and it sounds equally sure when it does. You remain responsible for what you send, sign or
publish. What the agent reads is sent to its maker. For private use, the smallest paid plan costs 20 US dollars a month before
tax; a business needs another plan ([guide 2](guide/02-privacy-and-plans.md)). For a single question, an ordinary chat is
enough.

The kit was written with the agent it describes. You may copy, change and share it if you name the author
([licence](LICENSE.md)). It comes without support, but corrections are welcome under **Issues** on the GitHub page.
