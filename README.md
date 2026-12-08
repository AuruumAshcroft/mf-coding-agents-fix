# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/AuruumAshcroft/mf-coding-agents-fix/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/AuruumAshcroft/mf-coding-agents-fix/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

## The sentence

> Before using any library call, check it against the installed version's source or docs, and if you cannot verify it, say so instead of guessing.

## What it fixes

**Hallucinated APIs.** Coding agents routinely invent plausible-looking
library functions, arguments, and signatures that do not exist in the
installed version, then build code on top of them. The failure only
surfaces later as a runtime error, a failed import, or a silent wrong
result — after the agent has already declared the task done.

## Why this line works

- **It names a concrete, checkable behavior:** verify the call against
  the installed version's source or docs — not "be careful" or "double
  check", but a specific source of truth the agent can actually consult.
- **It closes the loop the agent would otherwise skip:** when
  verification is impossible, the line forces an admission ("say so")
  instead of letting the agent silently guess and move on.
- **It is paste-ready unchanged:** it reads as a rule in a system prompt
  or `CLAUDE.md`, short enough (144 characters) to remember and act on.
