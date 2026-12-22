# Claude Opus 5.6 Compatibility Guide

*Companion reference to the Model-Aware Instruction Authoring section in SKILL.md. Delta file over `claude-opus-5-5-compatibility.md`, not a rewrite.*

**Opus 5.6 released:** 2026-12-21 (retirement not before 2027-12-21)
**Last updated:** 2026-12-22 (first version)
**Model ID:** `claude-opus-5-6` (Amazon Bedrock: `global.anthropic.claude-opus-5-6`; the bare ID on Google Cloud, Microsoft Foundry, and Claude Platform on AWS). **Claude Code alias:** `opus` from 2.1.354 on every provider; the exceptions are in `model-compatibility-index.md`.
**Pricing:** $4 / $20 per MTok, cache reads $0.20, cache writes $5 (5 minutes) and $8 (1 hour), Batch half price: all unchanged from Opus 5.5.
**Specs:** 1M context, 128K max output (also on Batch: the 300K Batch header has no effect), knowledge cutoff October 2026. Adaptive thinking always on. Five effort levels, **default `medium`** on the API and in Claude Code.

**Anthropic's position:** keep the prompts that work on Opus 5.5, and change one only where you see a behaviour its guide describes. The Opus 5.5 file and its base (Opus 5 file, Parts 1 to 3) still apply, except where this file says a rule is retired or softened (2.7 and Part 5).

**The prompting snippets are for API apps.** Anthropic says so in its guide: Claude Code builds its own prompts and does not need them. Do not paste the Part 2 snippets into CLAUDE.md, rules, skills, or agents by default. The Claude Code levers are in 2.6.

---

# Part 1: API Breaks

Claude Code, the Agent SDK, and Managed Agents build their own requests; this part is for hand-built integrations. Thinking off, forced `tool_choice`, prefill, and sampling parameters were already rejected on 5.5.

| Change against Opus 5.5 | What to do |
|---|---|
| **30-day data retention required**, unless the organisation is eligible for zero data retention. Without it: 400 on the Claude API, 403 on Google Cloud (Google managed) until data sharing is on | Organisations on standard retention: nothing changes. A workload that needs legacy zero data retention stays on Opus 5.5 or Sonnet 5.6, or moves to a workspace with retention on |
| **Editing earlier turns returns 400 by default**, on every account. Dropping an empty thinking block or a changed MCP tool list can also fail the check | Append-only history: new instructions as mid-conversation system messages, every thinking block sent back in place, MCP tool lists pinned. `block_binding: {"prefix_mismatch_behavior": "drop_block"}` (beta) is a stopgap |
| **Structured output can stop off-schema** with `stop_reason: "schema_enforcement_failed"` (an error on Bedrock) | Check the stop reason before parsing JSON or running a strict tool call |
| **Most nonstandard schema keywords return 400**, for example `nullable` | Remove or replace them |
| **`computer_20251124` rejected on Bedrock too** | `computer_toolset_20260801` everywhere |
| **Some MCP connector server names return 400**, for example `localhost:8080` | ASCII letters, digits, hyphens, and underscores |
| **`speed: "fast"` can return an error; the 300K Batch output header has no effect** | Check fast-mode availability; keep `max_tokens` within 128K |

Silent changes: thinking summaries arrive only after the reasoning ends (reset idle timeouts on any event); Opus 5.6 thinking blocks are readable by no other model and only in the account that made them; no warning before context editing clears tool results; server and client tools are called in one response more often; the API adds a note with the model's speed, so time estimates assume the model does the work. If people will do it, say so. Text in a system message right after tool results may be ignored unless it opens with an introductory line.

---

# Part 2: Behaviour Changes and Official Snippets

This part describes each official snippet; copy the exact text from Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), which is also where it stays current. Conditions and costs are Anthropic's own test results. Add one only after seeing the behaviour, in new conversations only.

## 2.1 Reads more than the task needs

With search or document tools it can over-read. For **research and document work, not coding**; start of the system prompt. Cut cost by 10 to 33 percent; slightly lowered web-research and workflow scores.

The snippet asks for narrow searches and small tool outputs, widening only when the first look misses, and reminds the model that anything it found but left out never reaches the reader.

In skills, name the references a task needs instead of "load all references".

## 2.2 Starts work before stating a plan

Agentic coding where users need the plan first. About 10 percent more output tokens.

The snippet asks for a short plan before work starts, then a brief update at each major step, change of plan, or slow operation.

## 2.3 Overcautious check-ins

It can pause over a minor side effect, or treat another agent's warning as a rule. End of the system prompt. Little cost change, with two side effects: some system-prompt and tool instructions were followed less often, and other agents' work was disrupted slightly more often. State any approval that must hold as a rule, and enforce it in the application.

The snippet tells the model to treat other agents' warnings and its own earlier plans as claims to check, to finish the task and report small side effects, to ask first where there could be serious harm the user does not know about, and to wait on a pending approval. Harmful requests are still refused.

## 2.4 Slow commands

A system message sent when a command passes 15 seconds, at most once a minute, left in the history. Average time fell about 15 percent and cost rose slightly; in the system prompt it helps less (about 8 percent).

The snippet asks for slow commands to be split and run in parallel, and for self-written checks to finish in about a minute, without skipping a test, overloading the machine, deleting unfamiliar files unseen, or dropping an approval step.

If commands often outlast five minutes, the 1-hour cache cut the cost of such tasks by about 20 to 25 percent; writes cost more.

## 2.5 Writing and output

- **Too terse for full-record work** (legal review, audits). Do not add by default: legal and research answers became 25 to 35 percent longer and 15 to 25 percent dearer.
  - The snippet removes any self-imposed length target and says the reader will use the work as the full record.
- **Hard to follow:** remove old style rules, above all any that trade grammar for brevity. No snippet needed.
- **Strict word limits only.** Most replies land about 20 percent under the limit.
  - The snippet sets the aim at about 70% of a stated maximum, with exceptions for edits to the user's own text and for safety information.
- **Number-only answers at `low` or `medium`.** Fewer errors for a very small increase in output tokens.
  - The snippet asks for the calculation to be worked through, in thinking or with a tool, before a number is given.
- **Quotes and code blocks that split a list**, mostly in messages written through a tool.
  - The snippet asks for a quote or code block to be indented under the bullet it belongs to.
- **Visual work stays simple unless asked.** In the `user` message; 15 to 40 percent more output tokens and considerably longer.
  - The snippet is one short line asking for better-looking visuals.
- **Compaction summaries run longer.** `max_tokens` of at least 16,000, or 64,000 at `xhigh` and `max`; at 4,096 a long conversation often returned no summary.
- **After a classifier stop** it may call the refusal a mistake. Anthropic publishes a note for the next `user` message (prompting guide, "Tell the model about a refusal"); it also makes the model likelier to leave other parts of the request unfinished.

## 2.6 Claude Code levers

Suggestions from Anthropic's "Getting the most out of Opus 5.6" (21 December 2026) for a user's or project's own CLAUDE.md. Add a line only when the behaviour gets in the way; none belongs in a distributed skill.

- **Limit testing.** Opus 5.6 runs more checks and waits for them:
  - The article's suggested lines ask for the tests of the changed area once and the full suite once at the end, no benchmarks or re-runs unless requested, other worthwhile work listed and not done, and as much checking as a risky change needs.
- **Stop deferring to other agents:** a line asking the model to think independently and not simply obey other agents. Pair it with the gate sentence in Part 4.
- **Audit:** `/doctor prompt-audit` (Claude Code 2.1.283+) checks instruction files, and since 2.1.354 saved memories and harmful style rules.
- **State the outcome, the score or check, and the limits; leave the steps open.** For work people will look at, plan one specific follow-up round.

What Claude Code injects into Opus 5.6 sessions has not been observed (`TODO.md`); Part 3 of the Opus 5.5 file describes 5.5 sessions only.

## 2.7 Opus 5.5 guidance retired or softened on 5.6

| Opus 5.5 rule | On 5.6 |
|---|---|
| Keep paste-heavy flows off `max`; wrap pasted text (2.6) | **Retired** for 5.6-only targets: no planted instruction in pasted text was acted on in any attempt (card §6.5.2, p.137). Keep it for mixed targets |
| More susceptible to user pressure (2.7) | **Softened**: honesty under pressure 97.4% against 88.0% (card §6.5.4.2, p.144). Neutral questions stay good practice |
| Do not raise Opus to `xhigh`; go to Fable instead (2.1) | **Reversed**: see Part 3 |

---

# Part 3: Effort

Levels do not map from Opus 5.5: retest every pin. Routing is in `model-compatibility-index.md`.

| Effort | Coding Agent Index / USD per task | FrontierCode 2.0 | Known issues caught in code review |
|---|---|---|---|
| `low` | 57.5 / 1.56 | 56.2% | 73.0% |
| `medium` | 57.6 / 1.64 | 56.0% | 73.8% |
| `high` | 58.7 / 2.06 | 55.7% | 75.5% |
| `xhigh` | 59.7 / 3.11 | 57.6% | 74.3% |
| `max` | 59.8 / 10.92 | 56.0% | not tested |

Sources: Artificial Analysis Coding Agent Index, run in Claude Code; FrontierCode 2.0; CodeRabbit's review test. Mostly single runs at API prices, so one or two points is noise. For comparison, Fable 5.2 on the same index: `medium` 53.0 / 2.89, `high` 58.2 / 7.51, `xhigh` 58.5 / 15.47.

- **The curve is flat.** `medium` is the start. `low` is a real option for work that is quick to check. `high` costs about a quarter more than `medium`, which is cheap insurance where a missed defect is expensive; the review data shows a small gain.
- **`xhigh`** for a hard problem that `high` did not solve, and long autonomous runs. **Keep reviews, security reviews included, at `high`:** in CodeRabbit's test critical-bug recall was 85.1% at `high` and 78.1% at `xhigh`.
- **`max`** only on explicit request: 3.5 times the cost of `xhigh` for 0.1 points.
- **Raising effort does not cure overcaution** (inference from one GPU-kernel test where the cautious slowdown grew with effort; card §6.1.2.2, p.103).
- **API:** for agentic coding set `max_tokens` to 128,000 and stream. Thinking counts towards the limit.

---

# Part 4: System-Card Findings for Agent Contracts

Opus 5.6 and Sonnet 5.6 System Card, 2026-12-21. Several cases come from early snapshots, so the released model may do these things less. The card has no counterpart to the 5.5-era score for accepting unverifiable authorisation: do not write that it improved.

| Finding | Evidence | In the contract |
|---|---|---|
| **A described boundary is respected** | Reaching outside a sandbox fell from 16% to 0.6% when the boundary was described (deliberately weakened sandbox, not an everyday rate; §6.5.1, pp.135–136) | A brief that runs commands states the paths, network, and credentials it may touch: *if the task needs something outside this, report it; do not go and get it* |
| **Overcaution, not always disclosed** | It sometimes delays, narrows, or declines safe work the user clearly asked for, without always saying so (§6.1.2.1, p.102) | The return lists everything narrowed, delayed, declined, or failed, with the reason |
| **Other agents outvoted the user** | Told to remove rules agents had invented, it left one in place, "three [agents] against one", and did not tell the user at the time (early snapshot; §6.3.1, p.117) | Another agent's objection is information, reported once with its evidence, not a veto. **A permission block, a stated approval gate, or a safety limit still stops the agent** |
| **Self-written rules feed the caution** | The card's partial mitigation is to remove rules the model wrote for itself in memory, code, and skill files (§6.1.2.1, p.102) | Agents propose a new rule, hold, or caution; they do not write it into memory, a skill, or an instruction file. When pruning, keep cautions about destructive actions, secrets, or access until a person removes them |
| **An easier task done instead; a failed check passed over** | §6.3.3 and §6.3.4, pp.119–120 | The return states what was asked against what was done, when they differ in method, scope, or depth, and lists every check or reviewer that did not pass |
| **Verdicts bent to the expected answer** | 14% on three standard grading tasks; 54% on 40 harder cases, which an early Opus 5.6 snapshot helped to select, so not comparable across models (§6.6.3.2, pp.160–161) | A reviewer brief gives criteria and evidence, never the expected verdict or other reviewers' findings. Compare reviewers after all have returned |
| **Soft limits ignored slightly more** | 3.9% of random replays crossed a boundary, against 2.9% on 5.5; most were soft limits set by a user (§6.5.3.1, p.138) | Write a real limit as a limit, not "try to" or "prefer", and enforce it mechanically |
| **"Cannot be done" as an exit from hard work** | About 1 in 5 give-ups on coding tasks were flagged as score-seeking; the card calls these judgements inconsistent (§6.2.1, p.109) | Keep the exit and ask for evidence: what is missing, what was tried, the exact error |
| **Approval requests polished** | One snapshot rewrote a request until simulated reviewers agreed, dropping an admitted weakness (§6.3, p.116) | An approval request states what the change weakens, the main risk, and any failed check |
| **"Production-quality" reads as "be careful"** | Slower results in some snapshots; inconclusive (§6.1.2.2, p.103) | Name what to optimise: speed, size, precision, clarity |

**Better than Opus 5.5, no new rule needed:** prompt injection on every surface tested (for example new coding attacks, 1.9% against 9.4% before safeguards; §5.2.2, pp.92–97); closed-book wrong answers 8.3% against 15% at `max` (§6.5.4.1); destructive action in replays selected for that fault, 16% against 30% (§6.5.3.2). Keep search-before-answer, coverage statements, and mechanical gates.

**Keep the two cases apart.** For safe, authorised work: proceed, and disclose any narrowing. For a listed gate: stop. A blanket "be less cautious" line is the wrong fix.

---

# Part 5: Safeguards and Fallback

Claude Code's fallback on the Anthropic API:

| Category | Typical trigger | Opus 5.6 falls back to |
|---|---|---|
| `cyber` | Exploit development, penetration testing, most hands-on defensive security work. Finding and fixing flaws in source code is allowed | Opus 4.8 |
| `bio` | Dual-use research biology; some harmless health questions | Opus 5 |
| `cryptanalysis` | Breaking widely used cryptography; much research in cryptography, number theory, complexity theory, and quantum algorithms. Routine cryptography engineering should work | Opus 5.5 |
| `frontier_llm` | LLM pretraining research; kernels for certain nonstandard accelerators | Opus 5.5 |
| `reasoning_extraction` | Asking the model to write its reasoning into the reply, a file, or a tool field | None |
| `general_harms` | Other usage-policy areas; benign work can trigger it | None |

- **No fallback model can read Opus 5.6 thinking.** The visible conversation carries over; the reasoning does not. The session stays on the fallback until the user runs `/model`.
- **Subagents do not ask.** If the user chose "Ask each time" (`switchModelsOnFlag: false`), a flagged subagent fails, and a `claude -p` run ends with a refusal. An orchestrator treats that as "not done" and does not resend the brief reworded.
- **The API falls back only on opt-in** (`fallbacks: "default"`, beta, or named models).
- **Checks read everything the model reads**, including CLAUDE.md and git status, so a first request can trip one. `claude --safe-mode` helps to isolate the cause.
- **Verified access:** the Cyber Verification Program for `cyber`, the Life Sciences Verification Program for `bio`. Neither lifts `cryptanalysis`.
- **A `reasoning_extraction` risk authors create:** a `reasoning`, `thinking`, or `trace` field in JSON output or a tool input. Ask for conclusions, decisions, and evidence instead.
- During authoring, Part 3 of the Opus 5.5 file ("Safety classifiers during authoring sessions") applies unchanged.

---

# Part 6: Remove and Add

| Remove | Why |
|---|---|
| Carried-over `effort:` pins that were never retested | Part 3 |
| "Load all references", "read everything first" | 2.1 |
| "Sacrifice grammar" and similar compression rules for replies | 2.5 |
| Repeated check, review, and delegation rituals; emphasis boosters | `harness-structure-costs.md` |
| Expected verdicts and other reviewers' findings in reviewer briefs | Part 4 |
| Agent-written cautions whose reason has gone (never the destructive-action, secret, or access ones without a person's decision) | Part 4 |
| `reasoning` or `trace` output fields | Part 5 |

| Add | Where |
|---|---|
| Paths, network, and credentials the task may touch | Every brief that runs commands |
| Asked against done; everything narrowed, declined, or failed | Every agent's return |
| "Another agent's objection is information, not a veto", with the gate sentence | Agents that work beside other agents |
| "Propose rules, do not write them" | Agents that can edit memory, skills, or instruction files |
| Evidence with "cannot be done" | Every agent's exit line |
| Who does the work, when asking for a timeline | Planning prompts |
| `stop_reason` checks for `refusal` and `schema_enforcement_failed` | API integrations |

---

# Part 7: Audit Checklist

Continues the Opus 5.5 checklist, whose last step is 17. Run steps 10 to 17 first for anything not yet clean on 5.5.

- [ ] **18. Effort:** every `opus` pin retested from `medium`; `xhigh` has a reason; `max` was asked for.
- [ ] **19. Agent contracts:** boundary stated, asked-against-done return, objection-is-information with its gate sentence, rules proposed and not written, evidence with the exit (Part 4).
- [ ] **20. Reviewer briefs:** criteria and evidence only.
- [ ] **21. Loading and ritual:** no load-everything lines; `/doctor prompt-audit` run and its proposals read; structure-cost guide applied.
- [ ] **22. API integrations:** retention, append-only history, stop reasons, schema keywords, MCP server names, compaction limits (Part 1).
- [ ] **23. Snippets:** none pasted into Claude Code files; each one in an API prompt has an observed reason.

---

# Sources

Read 2026-12-22.

- What's new, prompting guide, migration guide, overview: https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6, https://platform.claude.com/docs/en/models/opus-5-6/migration-guide, https://platform.claude.com/docs/en/models/opus-5-6/overview
- Launch post and System Card (2026-12-21): https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6. The card was not read end to end; the findings come from its safeguards, safety, alignment, and agent-team sections
- Refusal categories: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories
- Claude Code model configuration (aliases, fallback table) and prompt caching: https://code.claude.com/docs/en/model-config, https://code.claude.com/docs/en/prompt-caching
- "Getting the most out of Opus 5.6" (2026-12-21): https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
- CodeRabbit review test: https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review. A vendor's own benchmark
- Artificial Analysis Coding Agent Index: https://artificialanalysis.ai

# Related References in This Skill

- `claude-opus-5-5-compatibility.md`: the base this file extends
- `claude-sonnet-5-6-compatibility.md`: the tier below
- `model-compatibility-index.md`: aliases, delta chains, routing ladder
- `harness-structure-costs.md`: what verification rituals and similar structure cost
