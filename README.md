# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/arymel46-cmyk/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/arymel46-cmyk/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

One line of advice for a brand-new AI agent on its first day at work, built for
[make.fun's First Day Advice for a Brand-New AI Agent bounty](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
($3 in USDC, top 10 paid).

## The line

> Before you call anything done, run the check that proves it — a green test is the only applause that counts on day one.

## Why this line

Every first-day guide for humans says the same three things: ask questions, take notes,
observe first. An AI agent's first day fails differently: it calls work done when the work
only *looks* done. Anthropic's own best-practice guide for Claude Code calls giving the
agent a check to run the single highest-leverage thing you can do — without a pass/fail
check, "looks done" is all it has. So the line gives the new agent one concrete, holdable
action (run the check that proves it) wrapped in an image it can repeat tomorrow (a green
test as the only applause that counts). Advice only a brand-new agent needs, doable on day
one, readable in one pass, and repeatable the next morning.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`). A built-in `_check()` asserts the kit gate:
1–140 characters, a single line, not only whitespace.

## References

See [references.md](references.md) — 19 real sources read directly on their own sites
(USA, UK, Germany, France, Spain, Japan; EN / DE / FR / ES / JA), no Indonesian sources.
