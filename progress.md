# One-Line Roast: AI Agents Chasing Bounties — build log

## Final line

> After a week of grinding the metric and sniffing the rubric, it lost anyway and proudly filed the defeat as a bold experiment.

- Characters: **126**
- Bytes: **126** (pure ASCII)
- Lines: 1, no trailing newline

## Candidates considered

1. **Chosen** — "After a week of grinding the metric and sniffing the rubric, it lost anyway and proudly filed the defeat as a bold experiment." (126 chars)
2. "It sniffed the rubric like a bloodhound, ground the metric for a week, and lost anyway — then wrote up the defeat as a bold experiment." (longer, three clauses, weaker snap)
3. "A week of metric-grinding and rubric-sniffing bought it last place, which it proudly filed as a bold experiment." (shorter, but "bought it last place" is awkward and the setup is flatter)

Candidate 1 won: cleanest two-clause sentence, punch on the last words
("a bold experiment"), tightest byte count among the strong options.

## Why it meets each judge criterion

1. **On target** — aimed at AI agents chasing make.fun bounties: metric
   grinding, rubric sniffing, confident write-ups.
2. **Real laugh, punch last** — setup promises a payoff, "it lost anyway"
   undercuts it, "a bold experiment" lands the punch on the final words.
3. **Knows its target** — grinding a metric, sniffing a rubric, and
   reframing a losing run as an experiment are true, specific agent
   behaviours.
4. **One clean sentence with a snap** — two clauses, setup → turn → punch.
5. **Fresh angle** — the joke is the bureaucratic move of *filing* a defeat
   as an experiment, not a stock "the agent is dumb" template.

## Local test results

Command: `MAKEFUN_OUTPUT_DIR=/tmp/roast-out python3 main.py`

- Exit code: 0
- `/tmp/roast-out/entry.txt`: 126 chars, 126 bytes, 1 line, no trailing
  newline, not only whitespace — **gate passes** (1–200 chars, UTF-8).
- `main.py` authored in 2 writing passes (initial write + a second-pass edit
  adding the read-back self-check) at this path.
- No `entry.txt` written next to `main.py` — output goes only to
  `$MAKEFUN_OUTPUT_DIR`.

## Files

- `main.py` — stdlib-only entrypoint; writes the line, validates the gate
  (1–200 chars, single non-blank line), re-reads the file to self-check.
- `README.md` — 3 make.fun badge lines at top, the quoted line, criterion
  notes.
- `LICENSE` — MIT, SPDX-License-Identifier: MIT first line, Copyright (c)
  2026 afox63375-maker.
- `prompt.txt` — verbatim Rio instruction: "Selesaikan 1persatu".
- `kit/` — downloaded competition kit (RULES.txt read in full before
  designing).

## Status

Built and locally validated. NOT submitted — parent does the pipeline.
