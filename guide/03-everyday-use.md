# 3. Everyday use

*About ten minutes. What to say to the agent, how to check its work, and how to make next week easier than this week.*

## One round of work

```mermaid
flowchart LR
  A[Say what you want and why] --> B[The agent makes a plan]
  B --> C[You correct the plan]
  C --> D[The agent does the work]
  D --> E[You check what matters]
  E --> F[Save it, and write down what was learned]
```

*The diagram shows one task from the request to the saved result. You take part at three places: at the start, at the
plan, and at the check.*

**Say what you want, in full.** Two minutes of dictation are better than one typed line. Tell it:

- what you want to have at the end, and who will read it;
- what it is for, because the purpose decides what belongs in it;
- what you already know, believe or have decided;
- how you will judge whether it is good.

You need not describe the steps. A current model usually finds a better way of working than one that is prescribed.

**Ask for a plan when the task is large.** "Read the documents, tell me how you would do this, and wait." Correcting a
plan takes a minute; correcting twenty finished pages takes an evening. For a small task, let it begin.

**Keep one conversation for one task.** A long conversation becomes slower and more expensive, and earlier instructions are
forgotten. When the task is finished, begin a new conversation with the button **New** at the top left. What must last
belongs in a file.

**Save the state.** End with: "Write in `PROGRESS.md` where this stands, what you decided without asking me, and what is
open." The next conversation begins with: "Read `PROGRESS.md` and continue." The ending `.md` means a plain text file, which
opens in any text program, for example Notepad on Windows.

## Checking

You cannot check everything, and you need not. Check in proportion to what an error would cost.

| What it is | What to check |
|---|---|
| A note for yourself | Read it once |
| A text that others will read | Every number, name, date and promise, against the original |
| A calculation | Make it a second time in another way, for example by hand with round numbers |
| A decision about money, health, law or safety | A person who knows the subject. The agent helps you to prepare the questions |

Four habits find most errors.

1. **Ask where each statement comes from**, and open some of the places. An agent that must name the passage invents less,
   and you find the rest faster.
2. **Let a second agent check, and do not tell it what you expect.** Start a new conversation and write: "Compare every
   number and name in `letter.md` with the documents in this folder. List what does not agree." The conversation that
   wrote the text tends to defend it.
3. **Decide first what would convince you**, when a decision is yours. Write down your own view and the limit that decides,
   for example "we buy only if it pays back within eight years". Then ask for the best arguments for each side. In an
   experiment that Anthropic published in October 2026, 50 analysts each made four choices, and 86 per cent of the choices
   followed what the agent had secretly been told to prefer. Without influence it would have been about half. Half of the
   analysts still called the result more their own than the agent's
   ([report](https://www.anthropic.com/research/agents-judgment-calls)).
4. **Ask what it was unsure of, and what it did not do.** Agents often leave this out of a report.

Be careful with a report that says "all tests passed" or "everything is verified". Ask to see the evidence for one
example.

## When it gets something wrong

**The first time**, correct it in the conversation.

**The second time**, make it a rule: "I have corrected this twice. Write it as one line in `AGENTS.md`, with the reason."
`AGENTS.md` is a text file in the project folder that the agent reads at the beginning of each conversation.

Write few rules. The agent reads all of them in every conversation, and it follows an outdated rule as well as a good one,
so remove a rule that no longer helps. If something
must never happen, do not rely on a rule: keep the file out of the folder, or make a copy.

## Typical difficulties

| What happens | What helps |
|---|---|
| The answer is much too long, or it did more than you asked | "Do only what I asked. If more is needed, say so in one sentence." This sentence is part of the [writing kit](../writing-kit/README.md) |
| The answer is full of technical words | "Explain that again for someone outside the field." With the writing kit installed, type `/plain` |
| It agrees with everything you say | Ask for the strongest argument against your view, or ask "what would an expert who disagrees say?" |
| It keeps failing at the same thing | Stop after the third attempt. Begin a new conversation, and describe the goal instead of the repair |
| It produces more than you can read | Ask for less, and start fewer tasks at a time. Your attention is the limit, not the agent's speed |
| It says that it did something and it did not | Look at the file. Ask it to show the result, not to describe it |

## The first month

- **Week 1.** Use it for one real task that you know well. Stay in the mode Manual, and check everything.
- **Week 2.** Install the [writing kit](../writing-kit/README.md), so that the agent knows who you are and writes for you. Change to the
  mode Auto if the questions have become a formality.
- **Week 3.** If one project has many documents that you return to, set up a [knowledge base](04-knowledge-base.md). If not,
  do not.
- **Week 4.** Ask: "Read `PROGRESS.md` and the notes in this folder. Which steps do I repeat, what have I corrected more
  than once, and what have I never used? Propose what to remove first." Then decide whether the plan is worth its price.

Do some of your work without the agent, above all the thinking that is your own profession. You can check only what you
would be able to do yourself.
