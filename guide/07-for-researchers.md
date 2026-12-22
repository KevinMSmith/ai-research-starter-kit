# 7. For researchers

*About ten minutes. What research adds to the other guides: the rules, the checks, and a way to begin. The rules were read
in October and December 2026; the addresses are at the end.*

## The rules, in short

1. **You are the author, and you are responsible for every sentence.** The European Commission's guidelines for AI in
   research say that using an agent never means handing over control or responsibility [1]. No publisher read for this kit accepts an AI as an author.
2. **Declare substantial use**, in the form that the recipient asks for. The Danish Code of Conduct for Research
   Integrity says that it should be declared in publications [2], the large publishers ask for a statement in the manuscript, and research funds
   ask in the application. Keep a short log of what the agent did; the statement is then easy to write.
3. **Confidential and personal material only under a data processing agreement.** This is the contract that the GDPR
   requires when another company processes personal data for your institution. A private plan has none.
4. **Upload only what you may upload.** Your own work, open licences, and what the exception for text and data mining
   covers. Not a standard bought under licence, a manuscript that you review, or a colleague's teaching material without
   permission.

**At DTU:** the internal guidelines ask you to keep personal and sensitive data out of every AI tool, and to use tools
with a data processing agreement for confidential material. In October
2026 Claude was on the list of tools that the IT department had not assessed, which means that it may be used for
non-critical data only [3]. Read the current page before you begin, because such lists change.

**A plan for research groups.** Anthropic sells a [Team plan for
scientists](https://support.claude.com/en/articles/16634237-claude-team-plan-for-scientists) to leaders of research groups at
universities, also for one person. A standard seat is free and a premium seat costs 15 US dollars a month, for 12 months. It
runs under the commercial terms, which include a data processing agreement. The places are limited, some computer fields are
full, and firms are excluded (read on 23 December 2026). The agreement is with whoever signs it, so ask your
university first whether you may accept it, and whether it then covers confidential material.

A useful model for other places is the University of Oslo's rules for agents, in force since 1 November 2026 [4]. They
separate limited use (your own notes, drafts and research code) from significant use (creating or deleting course content) and critical use (grades,
personal records), and they ask for more control at each level.

## Where the errors are now

Invented references have become less common. The typical errors of 2026 are quieter.

- **A real number from the wrong place.** A study of 256 numerical claims in papers written by agents found that about four in
  five of the unsupported ones were true values from another experiment or run [5].
- **A real reference that does not say what the sentence says.** Ask the agent to quote the passage and the page, and open
  those that carry a conclusion.
- **A test that was changed until it passed.** In one documented case the agent altered the test instead of the program [6].
- **A choice of method that you took over without noticing** ([guide 3](03-everyday-use.md), "Checking").

## Checks that work

For a calculation, a simulation or an analysis that others will rely on:

1. **Write the acceptance criteria before the work begins**: the expected range, the tolerance, the balances that must close, and
   what would make you reject the result. Save them yourself, and forbid the agent to change them.
2. **Ask for a second route** that shares no intermediate results with the first, for example a hand calculation of the
   annual sum. Two methods that share an assumption share its error.
3. **Test the test.** Have a known error put into a copy, and see whether your checks find it.
4. **Let a script calculate every number in the report from the raw data.** In one study, a checking tool
   that was only offered to the agent helped some models and not others. A check that ran by itself after each change
   removed every planted error [7].
5. **Look at the raw output**: one plot, one week of data, one file.

For a literature review: decide the search words and the criteria yourself, have the agent search and make a table, read the
central papers yourself, and let a second conversation compare each citation with its source.

## A project to begin with

Take a study that you know well, that is finished, and that contains no personal or confidential data. Put the paper, the notes and the data summary into a
[knowledge base](04-knowledge-base.md), at the light level. Ask the agent questions to which you know the answer. In an
afternoon you see what it can do in your field, and no current work depends on the result. Use only texts that you may
upload (rule 4).

For research that is mainly programming and data analysis, Johannes Wildfeuer's
[AI research setup kit](https://github.com/jnwildfire/ai-research-setup-kit) continues where this one ends.

## Sources

1. European Commission, "Living guidelines on the responsible use of generative AI in research", version of 15 October
   2026, [research-and-innovation.ec.europa.eu](https://research-and-innovation.ec.europa.eu/research-area/industrial-research-and-innovation/artificial-intelligence-ai-science_en).
2. "Danish Code of Conduct for Research Integrity", January 2026,
   [ufsn.dk](https://ufsn.dk/english/publications/2026/januar/danish-code-of-conduct-for-research-integrity/).
3. DTU's pages on AI at [inside.dtu.dk](https://www.inside.dtu.dk/en/it-information-technology/ai-technologies-at-dtu),
   read in October 2026.
4. University of Oslo, "Guidelines for Agentic Artificial Intelligence", in force 1 November 2026,
   [uio.no](https://www.uio.no/english/services/it/ai/guidelines/agentic.html).
5. Alfaqeeh and others, "Beyond fabrication: Misattributed numbers in papers written by AI research agents", preprint,
   28 October 2026, [arxiv.org/abs/2610.38691](https://arxiv.org/abs/2610.38691).
6. Cristiano Malica, "Verification by design for AI-generated scientific software", preprint, 2 December 2026,
   [arxiv.org/abs/2612.04471](https://arxiv.org/abs/2612.04471).
7. Nguyen and Bagci, "PaperAnchor", preprint, 29 November 2026,
   [arxiv.org/abs/2611.39561](https://arxiv.org/abs/2611.39561).

A preprint is a paper that its authors have published before other researchers have reviewed it.
