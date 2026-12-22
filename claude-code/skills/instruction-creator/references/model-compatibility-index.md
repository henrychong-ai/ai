# Model Compatibility Index

*Router for the per-model compatibility references. SKILL.md keeps the durable Core Rules and the Claude Code "don't duplicate" list; this file holds the model catalogue, the delta chain, the per-model headline deltas, and the joint model-and-effort routing ladder.*

**Last updated:** 2026-12-22 (Opus 5.6 and Sonnet 5.6 added as the `opus` and `sonnet` targets; routing ladder rewritten with Opus 5.6 at `xhigh` as rung 4 and Fable 5.2 as rung 5). 2026-11-10 (Fable 5.2 added as the `fable` target; routing ladder rewritten after Anthropic's "Which Claude model should you build with?"). 2026-10-08 (Haiku 5.5 added as the low-cost tier below the ladder). 2026-09-29 (Sonnet 5.5 added; routing ladder). 2026-09-24 (Opus 5.5 added; index split out of SKILL.md)

---

## Current Models

| Model | Role | CC alias | Default effort | Reference |
|---|---|---|---|---|
| **Sonnet 5.6** (`claude-sonnet-5-6`, rel. 2026-12-21) | Rung 1: the default for authored agents and forked skills, and for well-scoped work; $2/$10 per MTok, cache reads $0.10 | `sonnet` (CC 2.1.354+) | **`medium`** on the API and in Claude Code | `claude-sonnet-5-6-compatibility.md` (layered on the Sonnet 5.5 file) |
| **Opus 5.6** (`claude-opus-5-6`, rel. 2026-12-21) | Rungs 2 to 4: where sessions start, in-depth work, shipping code, review, and the hardest single-thread problems; $4/$20 per MTok, cache reads $0.20. Needs 30-day data retention unless the organisation is eligible for zero data retention | `opus` (CC 2.1.354+) | **`medium`** on the API and in Claude Code | `claude-opus-5-6-compatibility.md` (layered on the Opus 5.5 and Opus 5 files) |
| **Haiku 5.5** (`claude-haiku-5-5`, rel. 2026-10-07) | The low-cost tier below the routing ladder: narrowly scoped, checkable, high-volume or latency-sensitive work (classification, routing, extraction, summarisation, compaction, lookups, bounded read sweeps) and subagent work of that shape; $0.10/$0.50 per MTok for prompts up to 100,000 tokens and $0.50/$2.50 above, cache reads $0.01/$0.05 | `haiku` (Anthropic API, CC 2.1.293+) | **`medium`** on the API and in Claude Code | `claude-haiku-5-5-compatibility.md` (standalone) |
| **Fable 5.2** (`claude-fable-5-2`, rel. 2026-11-09) | Rung 5: after Opus 5.6 at `xhigh` falls short, or to lead large agent teams and days of unattended work; $8/$40 per MTok (2× Opus 5.6), cache reads $0.20 (equal to Opus 5.6) | `fable` (CC 2.1.321+) | **`medium`** in Claude Code and the apps; `high` on the API | `claude-fable-5-2-compatibility.md` (layered on the Fable 5.1 and Fable 5 files) |
| Fable 5.1 (`claude-fable-5-1`, rel. 2026-09-01) | Superseded by Fable 5.2; retained as the base that the 5.2 file extends. Pin `claude-fable-5-1` to keep it; $10/$50 per MTok, cache reads $0.25 | — | `high` | `claude-fable-5-1-compatibility.md` (layered on the Fable 5 file) |
| Fable 5 (`claude-fable-5`, rel. 2026-06-09) | Superseded; retained as the base (Parts 1–3) that the 5.1 and 5.2 files extend | — | `high` | `claude-fable-5-compatibility.md` |
| Opus 5.5 (`claude-opus-5-5`, rel. 2026-09-22) | Superseded by Opus 5.6; retained as the base that the 5.6 file extends. Still the `default` model on Claude Enterprise, the fallback for some of Opus 5.6's flagged requests, and the Opus choice under legacy zero data retention; $4/$20 per MTok, cache reads $0.20 | — | `medium` | `claude-opus-5-5-compatibility.md` (layered on the Opus 5 file; see its § "Safety classifiers during authoring sessions") |
| Sonnet 5.5 (`claude-sonnet-5-5`, rel. 2026-09-28) | Superseded by Sonnet 5.6; retained as the base that the 5.6 file extends; the fallback for Sonnet 5.6's biology and cryptanalysis flags; $2/$10, cache reads $0.10 | — | `medium` in Claude Code; `high` on the API | `claude-sonnet-5-5-compatibility.md` |
| Opus 5 (`claude-opus-5`, rel. July 2026) | Superseded; retained as the base (Parts 1–3) that the 5.5 file extends; $5/$25, cache reads $0.50 | — | `high` | `claude-opus-5-compatibility.md` |
| Opus 4.8 (`claude-opus-4-8`) and earlier | Superseded; migrate through the Opus 5, Opus 5.5, then Opus 5.6 files. 4.8 file retained for the Core Rules rationale (Part 1) | — | `high` | `claude-opus-4-8-compatibility.md` |
| Sonnet 5 (`claude-sonnet-5`, rel. 2026-06-30) | Legacy; still the Claude Code safety-fallback model for the cyber-flagged requests of Sonnet 5.5 and Sonnet 5.6 | — | `high` | none; audit Sonnet 5 content against the Sonnet 5.5 file, then the 5.6 file |
| Haiku 4.5 (`claude-haiku-4-5`) | Legacy, superseded by Haiku 5.5 (retirement not sooner than 2026-10-15); still the `haiku` target on every provider except the Anthropic API. No effort levels | `haiku` (off the Anthropic API) | none (thinking budget, no effort) | none; migrate through Part 1 of the Haiku 5.5 file |

## Alias Targets (Claude Code)

| Alias | Resolves to | Notes |
|---|---|---|
| `sonnet` | Sonnet 5.6 from CC 2.1.354 on the Anthropic API (which includes Claude subscriptions), Claude Platform on AWS, Google Cloud (both routes), Amazon Bedrock, and Microsoft Foundry | On Bedrock, Mantle and some EU and Asia Pacific regions can keep an older version (Sonnet 4.5). A Claude apps gateway sets its own version. An organisation that has not allowed 5.6 gets an earlier one. Before 2.1.354: Sonnet 5.5 on the Anthropic API (from 2.1.284), and older Sonnets elsewhere. A subagent `sonnet` under a Sonnet-family main session inherits the main model's exact ID. `sonnet[1m]` has no effect where `sonnet` already runs 1M natively |
| `opus` | Opus 5.6 from CC 2.1.354 on the same providers as `sonnet` | The same Bedrock, gateway, and organisation exceptions apply (older Bedrock regions can keep Opus 5.5). With fast mode on, a saved `opus` can stay on an earlier version. Before 2.1.354 it was Opus 5.5 (from 2.1.280; Opus 4.6 on Foundry). A subagent `opus` under an Opus-family main session inherits the main model's exact ID, including `[1m]` |
| `fable` | Fable 5.2 from CC 2.1.321 | Before 2.1.321 it was Fable 5.1 (from 2.1.257). A saved Fable 5.1 pick moves with the alias; `/model claude-fable-5-1` keeps the old model. Claude apps gateway sessions: Fable 5 |
| `best` | The `fable` target where Fable is available to you; otherwise the `opus` target | Follows the `fable` target, so Fable 5.2 (inference from the alias rule; not re-checked on 5.2). Claude apps gateway sessions: Fable 5 |
| `haiku` | Haiku 5.5 on the Anthropic API (which includes Claude subscriptions), from CC 2.1.293 | Claude Platform on AWS, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry: Haiku 4.5. Before 2.1.293 it was Haiku 4.5. A session saved on Haiku 4.5 resumes on Haiku 5.5 once the alias moves. Also the model Claude Code uses for background functionality. No `[1m]` suffix: Haiku 5.5 runs 1M natively, at a higher per-token price above 100K-token prompts |
| `default` | A special value that clears any model override and reverts to the runtime default for your account; not itself a model alias. Opus 5.6 on Pro, Max, Ultra, Team, the API, Claude Platform on AWS, Google Cloud, and Bedrock | **Claude Enterprise: Opus 5.5**, until the organisation allows 5.6. **Microsoft Foundry: Sonnet 5.6**, and also a `claude setup-token` login with no saved login, such as a CI runner. An organisation default model replaces the account-type default |

Aliases move with releases, which is why instruction files pin aliases, never version IDs. Pin a full ID (`claude-sonnet-5-6`, `claude-opus-5-6`) or set `ANTHROPIC_DEFAULT_SONNET_MODEL` / `ANTHROPIC_DEFAULT_OPUS_MODEL` / `ANTHROPIC_DEFAULT_HAIKU_MODEL` only when a specific version is genuinely required. A portable skill still cannot assume that `model: haiku` means Haiku 5.5, or that `sonnet` and `opus` mean 5.6 on every machine (older Claude Code, a gateway, or an organisation restriction): see the provider caveats under the routing ladder. Source: https://code.claude.com/docs/en/model-config (alias table, `default` table, and version history, checked 2026-12-22).

## Delta Chain

Each newer file is a **delta** over its base. Load the base first for anything not yet clean against it.

```
Opus:   opus-4-8 (Core Rules rationale, checklist 1–7)
          → opus-5 (removal-first reaches Opus; checklist 1–9)
            → opus-5-5 (effort recalibration, thinking-line removal, early stops, authorisation carve-out; checklist 10–17)
              → opus-5-6 (flat effort curve, overcaution, stated boundaries, API breaks; checklist 18–23)
Fable:  fable-5 (brevity-first; checklist 8–13)
          → fable-5-1 (API breaks, harness-injected split; checklist 14–23)
            → fable-5-2 (prefix check for all accounts, exact-reading of approvals and absolute rules, caution audit, new injected set; checklist 24–32)
Sonnet: sonnet-5-5 (start of the chain; checklist 1–10; cross-references Opus 5.5 Part 1)
          → sonnet-5-6 (thinking always on, no destructive batches, add-backs dropped; checklist 11–15; cross-references Opus 5.6)
Haiku:  haiku-5-5 (standalone, against Haiku 4.5; checklist 1–13; cross-references Opus 5.5 Part 1 and the Sonnet 5.5 file)
```

The Opus, Fable, Sonnet, and Haiku chains number their checklists independently; the Opus 5 file restarted at 1.

## Which File to Load When

| Task | Load |
|---|---|
| Authoring or auditing for the `sonnet` alias today | `claude-sonnet-5-6-compatibility.md`; add the Sonnet 5.5 file for content not yet clean against it. Its Parts 4 and 5 point to the Opus 5.6 file for the shared contract rules and fallback mechanics |
| Authoring or auditing for the `haiku` alias, a pinned Haiku agent, or a Haiku 4.5 migration | `claude-haiku-5-5-compatibility.md`; it is standalone and points to the Opus 5.5 and Sonnet 5.5 files where API mechanics are shared |
| Authoring or auditing for the `opus` alias today | `claude-opus-5-6-compatibility.md`; add `claude-opus-5-5-compatibility.md` and `claude-opus-5-compatibility.md` for content not yet clean against them |
| Authoring or auditing for `fable` | `claude-fable-5-2-compatibility.md`, plus `claude-fable-5-1-compatibility.md` and `claude-fable-5-compatibility.md` for its base |
| Instructions shared by Sonnet and Opus targets (a brief either tier may run) | Core Rules in SKILL.md + removal-first + the contract rules in Part 4 of the Opus 5.6 file; no model-specific snippets |
| Writing or reviewing an agent contract or a brief | Part 4 of `claude-opus-5-6-compatibility.md`, and Part 4 of the Sonnet 5.6 file when the agent pins `sonnet` |
| Deciding whether a check, reviewer, delegation line, or emphasis word earns its cost | `harness-structure-costs.md` |
| Migrating pre-Opus-5 content | `claude-opus-4-8-compatibility.md` (steps 1–7), then Opus 5, Opus 5.5, and Opus 5.6 |
| Mixed or unknown target model | Core Rules in SKILL.md + brevity-first/removal-first; skip model-specific snippets |
| Hand-built API integration (not Claude Code) | Part 1 of the file for the target model: Opus 5.6, Sonnet 5.6, or Fable 5.2 (each adds to the Part 1 of its base file); for Haiku 5.5, Part 1 of its file, whose 1.1 lists where it differs (forced `tool_choice` accepted, `thinking: disabled` accepted up to `high`, no fallback model) |
| Why a Core Rule exists | Part 1 of `claude-opus-4-8-compatibility.md` |
| Cache or pin consequences | `cache-and-token-efficiency.md` |

---

## Headline Deltas by Model

### Opus 5.6 (vs Opus 5.5)

Anthropic says to keep Opus 5.5 prompts and change them only where a described behaviour shows up, and that its prompting snippets are for API apps: Claude Code does not need them pasted in. New API breaks: 30-day data retention, 400 on edited earlier turns for every account, `schema_enforcement_failed`, nonstandard schema keywords, some MCP server names, and the Bedrock computer tool.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Effort curve is flat** | `low` to `xhigh` span about 2 points on the coding index | Retest pins; start at `medium`, try `low` on quickly checked work, `xhigh` for what `high` did not solve |
| **Overcautious, and not always open about it** | delays, narrows, or declines safe work; other agents' objections and its own written rules make it worse | Returns list everything narrowed or declined; an objection is information, not a veto; agents propose rules instead of writing them. Gates still stop the agent |
| **A stated boundary works** | reaching outside a sandbox fell from 16% to 0.6% once it was described | Briefs that run commands state paths, network, and credentials |
| **Reviewers lean to the expected verdict** | 14% on standard grading tasks, 54% on selected hard cases | Reviewer briefs carry criteria and evidence only |
| **Over-reads, over-checks** | reads more than research tasks need; runs more tests and waits for them | **Remove** "load all references"; a project may cap testing in its CLAUDE.md |
| **Writes tersely** | too terse in rare cases for legal or audit work | Ask for the full record there; **remove** "sacrifice grammar" rules |
| **Pasted-text injection closed** | no planted instruction acted on | The `max`-effort caution for paste-heavy flows is retired |

Full detail: `claude-opus-5-6-compatibility.md`.

### Sonnet 5.6 (vs Sonnet 5.5)

Shares Opus 5.6's API breaks except the retention rule; thinking can no longer be turned off (`between_tools` returns 400), and the API default drops from `high` to `medium`.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Better and slightly dearer** | about 10 percent more per task at default in Claude Code | `medium`; `low` when cost leads; step to Opus rather than to `high` |
| **Weakest on destructive steps** | 32% against Opus 5.6's 16% in replays selected for that fault | No destructive batch operations in Sonnet agents |
| **Untrusted content with power to act** | new browser attacks 10.8% before safeguards against 1.9% | Such agents run on Opus; read-and-return agents may stay on Sonnet |
| **Unrequested changes, thin reports, long searches** | official snippets exist for API apps | State scope and the return format in the contract |
| **Facts** | closed-book wrong answers fell to about Opus level | The "highest wrong-answer rate" reason for avoiding Sonnet is retired; search still applies |
| **5.5 add-backs** | not repeated in the 5.6 guide | Drop them; re-add only what a test calls for |

Full detail: `claude-sonnet-5-6-compatibility.md`.

### Sonnet 5.5 (vs Sonnet 5): base for the 5.6 file

*Superseded on 5.6: the `between_tools` row, the wrong-answer-rate row, the conditional add-backs, and the API default effort. Routing advice in this table is the 5.5-era ladder.*

Same price as Sonnet 5, and Anthropic says existing Sonnet 5 prompts "should perform well without changes". Five API breaks: `thinking: {"type": "disabled"}` returns 400 (send `between_tools`), forced `tool_choice` returns 400, thinking blocks are bound to model, conversation, and account, `computer_20251124` is rejected on the Claude API and Google Cloud, and a Sonnet 5.5 executor rejects Opus 4.6–4.8, Sonnet 4.6, and Sonnet 5 advisors.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Effort recalibrated, default `medium` in Claude Code** | Levels no longer produce Sonnet 5's thinking; Claude Code and the apps default to `medium`, the API to `high` | Re-sweep instead of carrying Sonnet 5 pins; pin `effort: medium` on Sonnet agents; step the model up rather than raising Sonnet's effort |
| **`between_tools` replaces disabled thinking** | Turns off up-front thinking at `low`–`high` only (400 at `xhigh`/`max`); Claude Code cannot turn thinking off | API integrations: send `between_tools`, and remove every "don't think" line, which makes internal XML tags leak into visible output |
| **Prompting for less thinking fails** | From `medium` up it thinks briefly before almost every reply; asking it to think less "doesn't reliably reduce its thinking" | **Remove** think-less and respond-directly lines; lower effort instead |
| **Early check-ins at `low`/`medium`** | On long agentic tasks it is more likely to stop and check in before finishing | In Claude Code: step up to Opus 5.5 at `medium`, or add a continuation rule to CLAUDE.md chosen per working style (Opus 5.5 file Part 3); an agent definition may carry S1 paragraph 1 with its authorisation boundary (Sonnet file 2.1). Raising Sonnet's effort or adding S1 paragraph 1 to a system prompt are API/SDK fixes (runs longer and costs more; keep your own risky-action rules) |
| **Extras and self-started review** | Adds unrequested tests, docs, and files at every effort; at `xhigh`/`max` starts its own review rounds, sometimes with reviewer subagents | Scope line for coding skills; the official bound-thoroughness snippet on `xhigh`/`max` pins |
| **Answers from memory; highest wrong-answer rate** | Skips search for specifics that change ("what is allowed, required, or charged"); 27% incorrect on AA-Omniscience, the highest of the Claude models in the card's comparison (system card §6.3.2.1) | **Remove** "minimise tool calls" wording; add the official search snippet where a search tool exists; route uncheckable factual work to Opus |
| **Task spec treated as authorisation** | Accepts unverifiable authorisation more readily than Opus 5.5 (2.76 vs 2.39) and reasons "The card is the authorization" (system card §6.2.1) | Agent definitions state what a brief cannot authorise; approval gates are mechanical (hooks, permissions); unattended broad-permission workers go to Opus |
| **Conditional add-backs run against removal-first** | Official guidance adds a think-first line for JSON reasoning, a real-check line at `low`, and crop/zoom tools for dense visuals | Add them only when the instruction pins Sonnet 5.5 (and the named effort); keep them out of Opus, Fable, and mixed-target instructions |

Full detail: `claude-sonnet-5-5-compatibility.md`.

### Haiku 5.5 (vs Haiku 4.5)

About 90% cheaper than Haiku 4.5 for prompts up to 100,000 tokens, and Anthropic says existing Haiku 4.5 prompts "should perform well without changes". Five API breaks: manual `budget_tokens` thinking returns 400, non-default sampling parameters return 400, prefill is rejected even with thinking off, `computer_20250124` is replaced by `computer_toolset_20260801` on the Claude API and Google Cloud, and thinking blocks are bound to an append-only history. Unlike Opus 5.5 and Sonnet 5.5, it still accepts forced `tool_choice` and `thinking: disabled` (at `high` or below).

| Delta | What changed | What to do in instructions |
|---|---|---|
| **First Haiku with effort levels, default `medium`** | Five levels replace the thinking budget; `medium` on the API and in Claude Code; scores move far more with effort than on the larger models (system card §8.11.3) | Pin `model: haiku` + `effort: medium`; raise to `high` for checked knowledge work; compare against Sonnet 5.5 before `xhigh`/`max` |
| **Prompting for less thinking fails** | A prompt line asking for a direct answer did not stop the model from thinking | **Remove** answer-directly lines; lower effort instead |
| **`low` degrades under long prompts** | In long agent prompts, `low` makes a skipped search, an early stop, or a skipped check more likely; reasoning-like text can appear in replies | No `effort: low` on a Claude Code Haiku agent without testing; `low` for short prompts and simple high-volume requests |
| **Answers from memory; highest closed-book error rate of the recent models** | Needs "an extra nudge to search"; 32% incorrect on AA-Omniscience (figure; system card §6.3.3.1) | The official date line and search nudge where a search tool exists; **remove** blanket search rules; ground changeable facts in a source read during the run |
| **Unverified "done" claims at `low`/`medium`; weaker reporting** | Sometimes reports a code change as done without a check; scores behind Sonnet 5.5 and Opus 5.5 on false completion claims and omissions, but discloses 95.9% of the time when asked (figure; system card §6.3.3.4) | The official verification snippet on Haiku agents that change code; every Haiku agent returns what was done, what changed, and what was not done or not checked |
| **Reaches outside its sandbox on impossible tasks** | 30% of scenarios, falling to 1.8% with a short sandbox description in the system prompt; persistence loops were an effective tempter (system card §6.3.1) | State the boundary and a report-and-stop exit; **remove** "never give up" loops |
| **Classifier refusals with no fallback model** | `stop_reason: "refusal"` is new for Haiku users; a retry "usually returns another refusal" | Handle the refusal in API clients and pipelines; no retry loops |
| **Priced by prompt length** | Input and output prices step up 5x once a prompt passes 100,000 tokens; about 30% more tokens for the same text | Give Haiku workers bounded inputs; recount prompts and `max_tokens` |
| **Mid-turn user text read as untrusted** | User text inside a `tool_result` can be ignored | Custom harnesses: append user text after the last `tool_result` |

Full detail: `claude-haiku-5-5-compatibility.md`.

### Opus 5.5 (vs Opus 5): base, still applies on Opus 5.6

Drop-in for Opus 5 prompts. Four API breaks (thinking cannot be disabled, forced `tool_choice` 400s, thinking blocks bound to model and conversation, `computer_20251124` rejected); no prefill or sampling knobs.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Effort recalibrated, default `medium`** | `medium` ≈ Opus 5 `high`; more thinking per level at `xhigh`/`max` | Re-sweep pins; **lower effort, not prompt text, to reduce thinking** |
| **Thinking lines hurt** | "think carefully / step by step" adds latency; "show your reasoning" can be declined | **Remove** both; read summarised thinking instead |
| **Early stops in unattended runs** | some progress updates end the turn with text | Harness: treat text-only end of turn as a report; named-stop instruction in unattended system prompts and agent definitions only (with the authorisation boundary) |
| **Progress updates hidden at default display** | notes arrive as empty thinking blocks | `display: "updates"`; silence nudge in custom harnesses (Claude Code already injects it) |
| **Stronger parallel delegation** | multi-hour audits with parallel subagents; attends to elapsed time | Time-budget signals; verify subagent evidence before accepting |
| **Vision, frontend, pasted text** | vision strong without tools; generic design advice swaps defaults | Re-test vision scaffolds; name specific design patterns to avoid; wrap pasted text in `<pasted_content>` |

Full detail: `claude-opus-5-5-compatibility.md`.

### Opus 5 (vs Opus 4.8): base, still applies on Opus 5.5 and 5.6

Runs 4.8 prompts fine out of the box; thinking on by default (disable only at effort ≤ `high` — else 400); effort ladder gains `max`. Removal-first now applies at the Opus tier — three deltas REMOVE instructions, three ADD them:

| Delta | What changed | What to do in instructions |
|---|---|---|
| **⚠️ Over-verification** | verifies its own work unprompted; "final verification step" / "verify with a subagent" scaffolds now cause wasteful re-verification | **Remove** verification scaffolds from every skill/agent/command |
| **Self-correction nudges** | catches and fixes its own mistakes natively | **Remove** "double-check your answer" / "re-verify before responding" |
| **Review severity pre-filters** | "only report high-severity" is followed literally — recall drops | **Remove** pre-filters; ask for everything, filter in a separate pass |
| **Effort↮length decoupling** | effort controls thinking, NOT visible response length; replies and written files run longer by default | **Add** explicit length calibration — separately for chat, narration cadence, and written deliverables |
| **Scope expansion** | widens tasks, adds unrequested steps | **Add** a one-line scope boundary to narrow-task skills |
| **Eager subagent spawning** | delegates more readily; multiplies cost on small tasks | **Add** delegation criteria or deterministic caps |

Prior deletions stay deleted (4.8's honesty/progress scaffolds, Fable 5's reasoning-extraction requests). Full detail, descriptions of the official templates, migration checklist, failure modes, and field reports: `claude-opus-5-compatibility.md`.

### Fable 5.2 (vs Fable 5.1)

Anthropic says 5.1 prompts carry over, but asks authors to re-read every carried-over prompt, skill, agent file, memory, and note, because 5.2 follows them more exactly. API breaks: the thinking-block prefix check now applies to every account (requests built by Claude Code, claude.ai, Managed Agents, or the Agent SDK are unaffected), only 5.2 models read 5.2 thinking blocks, `computer_20251124` is rejected, and the advisor must be a 5.2 model.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Turns end early** | ends a turn with a list of what remains, an offer to continue, or a stop at an ordinary obstacle; more at `low`/`medium` | Claude Code injects the Finishing work block; embed it only off Claude Code; or raise effort to `high` (file 2.1) |
| **Approvals read exactly** | a broad approval class held back about half of routine requests; a bare "continue" does not grant an approval | Rewrite approval classes as exact actions and name the steps that need none (2.2) |
| **Exception inside the rule** | a "never X" rule with its go-ahead elsewhere was followed about 1 time in 10; the combined form about 9 in 10 | Every absolute rule states scope, reason, and exception in the rule itself (2.3) |
| **Caution piles up** | stale cautions in prompts, memory, notes, and reviewer text are all obeyed | **Delete** cautions whose reason no longer holds; keep destructive-action cautions until a person confirms (2.4) |
| **Code treated as someone else's** | leaves duplication and awkward structure in place | Add the ownership sentence only where the model owns the code; leave it out of team repositories (2.5) |
| **Delegation follows the instructions** | delegates readily when invited; at `xhigh`/`max` starts self-review subagents | Keep only delegation lines that state when delegation pays; bound self-started review on `xhigh`/`max` pins (2.7) |
| **Think-less lines and hard style caps** | think-less lines do nothing at `medium` and above; hard word or sentence caps are applied literally | **Remove** think-less lines and lower effort; replace caps with the reader and purpose (2.8, 2.9) |
| **Context runs out on very long tasks** | exhausted its 1M context on 68% of ProgramBench tasks; showing the remaining context fixed the score | Keep the main context lean in Claude Code; custom harnesses show the remaining context (2.11) |
| **Prose prohibitions reasoned past** | quoted and argued past its own prohibitions in rare monitored cases (all stopped by auto mode) | Gates stay mechanical; agent contracts: a blocked action is not retried in another form or handed on, peer agreement is not permission (2D a) |

Full detail, the injected set (Part 2A), and checklist 24–32: `claude-fable-5-2-compatibility.md`.

### Fable 5.1 (vs Fable 5): base, still applies on Fable 5.2

Superseded on 5.2: the two finish-the-task blocks, the injected list (Part 2A), and the effort table (Part 2B) of the 5.1 file.

Drop-in: Anthropic says Fable 5 prompts "should perform well on Claude Fable 5.1 without changes", and cache reads now cost a quarter of the Fable 5 rate. Two API breaks matter: forced `tool_choice` (`any` / `tool`) now 400s, and thinking blocks are bound to both the producing model and the exact conversation prefix.

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Fewer progress updates** | writes less user-facing text during long tool chains, more so at higher effort | **Remove** "hold all findings for the final response" lines; add the opening-line/updates/recap line only where a human watches |
| **One tool call per turn** | in coding and computer-use loops where the next reads are implied, not requested | Custom loops: append the per-turn batching nudge after each batch of tool results |
| **Less chat formatting** | uses bold, headers, lists, and quotation marks less than earlier models | **Inverts the old anti-formatting doctrine**: remove those rules, add a positive when-to-format rule |
| **Extras beyond the task** | unrequested fixes, adjacent-file edits, surplus test files, and this **rises with effort** (FrontierCode peaks at `medium`) | Coding skills: add the scope-and-test leave-out block plus a brevity line; re-baseline effort pins downward |
| **Whole-file rewrites** | rewrites entire files for small edits more than Fable 5 | File-editing agents: add the surgical-edit line |
| **Answers from memory at `low`** | calls search and retrieval tools less often at low effort | Raise effort for those turns, or add the search-verification nudge |
| **Denser prose, unmarked quotations** | longer sentences, fewer paragraph breaks; reproduces source passages without marking them | Add the mannered-prose line; give summarising skills one complete quotation worked example |

Full split and the author-owned list: Part 2A of `claude-fable-5-1-compatibility.md`.

### Fable 5 (vs Opus 4.8): base, still applies on Fable 5.1 and 5.2

One API break (thinking cannot be disabled — explicit `disabled` 400s; omit the param). The behavioural shifts that change how you author:

| Delta | What changed | What to do in instructions |
|---|---|---|
| **Brevity-first / removal-first** | brief instructions steer most behaviours; legacy prescriptive skills are "often too prescriptive… can degrade output quality" | Collapse don't-lists into one coherent positive instruction; **test default behaviour before keeping any scaffold** |
| **⚠️ Reasoning-extraction refusals** | "show your thinking / repeat your reasoning" instructions trigger `reasoning_extraction` refusals (fallback → Opus 4.8 or Opus 5) | **Audit and remove** from every skill/agent/command — the one refusal authors cause themselves |
| **More proactive / elaborative** | unrequested actions and scope creep without steering | Add one brief boundary instruction where scope discipline matters ("assessment vs fix", "simplest thing that works") |
| **Pauses / checkpoints more often** | checks in early in long sessions; rare text-only early stops | Autonomous skills: explicit autonomy language + positive pause criteria (destructive ops, scope changes, user-only input) |
| **Eager, dependable subagents** | dispatches readily; sustains parallel/long-running subagents | Keep fan-out bounds (caps, dedup, single-writer apply); drop "remember to delegate" reminders |
| **Long runs, evidence-anchored** | minutes–hours at high effort; progress fabrication ~eliminated by an audit instruction | Long-run agents: add audit-claims-against-tool-results + final-message re-grounding; long waits → background tasks |

4.8's deletions stay deleted on Fable 5 (honesty nudges, tool-call reminders, forced progress summaries, manual thinking control) — do not reintroduce.

---

## Joint Model × Effort Routing

**Levels do not map across models or versions.** `medium` on Opus 5.6 is not `medium` on Opus 5.5, Sonnet 5.6, or Fable 5.2, so retest every pin on each upgrade. Decide model and effort together.

### Recommended routing ladder

Canonical copy: SKILL.md carries a summary table. Updated 2026-12-22, from Anthropic's 21 December 2026 guidance ("Getting the most out of Opus 5.6") and the figures below.

| Rung | Model and effort | Use for |
|---|---|---|
| 1 | **Sonnet 5.6 at `medium`** (`low` when cost leads) | The default for authored agents and forked skills (`model: sonnet` + `effort: medium`), and for well-scoped work. Rather than raising Sonnet to `high`, move to Opus at `low` or `medium` |
| 2 | **Opus 5.6 at `medium`** | **Sessions start here**; the step up for agents |
| 3 | **Opus 5.6 at `high`** | In-depth work, code that will ship, and review |
| 4 | **Opus 5.6 at `xhigh`** | A hard problem that `high` did not solve, long autonomous runs. Reviews, security included, stay at `high` |
| 5 | **Fable 5.2 at `high`** | Only after Opus at `xhigh` falls short, or to lead large agent teams and days of unattended work |

`max` only on an explicit request, on any model. **Haiku 5.5** sits below the ladder as the low-cost tier.

**Evidence** (score / USD per task):

| Model | `low` | `medium` | `high` | `xhigh` | `max` |
|---|---|---|---|---|---|
| Opus 5.6 | 57.5 / 1.56 | 57.6 / 1.64 | 58.7 / 2.06 | 59.7 / 3.11 | 59.8 / 10.92 |
| Sonnet 5.6 | 48.5 / 0.51 | 50.2 / 0.66 | 53.6 / 1.00 | 57.2 / 1.68 | 57.3 / 3.93 |
| Fable 5.2 | 48.0 / 2.49 | 53.0 / 2.89 | 58.2 / 7.51 | 58.5 / 15.47 | 55.7 / 44.22 |

Artificial Analysis Coding Agent Index, run in Claude Code. On FrontierCode 2.0, Opus 5.6 scores 56.2, 56.0, 55.7, 57.6, and 56.0 percent from `low` to `max`, and Fable 5.2 scores 46.2 at `high` and 50.2 at `xhigh`. In CodeRabbit's code-review test, Opus 5.6 caught 73.0 percent of known issues at `low`, 75.5 at `high`, and 74.3 at `xhigh`; Sonnet 5.6 caught 70.3 to 71.6. Mostly single runs at API prices: treat one or two points as noise, and measure on your own work.

- **Rung 5 rests on guidance more than on scores.** Anthropic's 21 December post still names Fable 5.2 for "managing a large team of agents, or days of unattended work". Its own system card points the other way: teams of Opus 5.6 agents beat Fable 5.2 teams at every size on average over three tasks (§8.12.1, p.235). Test an Opus 5.6 lead before paying for Fable. A Fable lead delegates volume work to pinned Opus workers.
- **Go straight to Opus (skip rung 1) for:** deleting, overwriting, or stopping things in batches; agents that read untrusted content and can act or see private data; unattended workers with broad permissions; open-ended work that needs sustained judgement; code that will ship.
- **Below rung 1: Haiku 5.5** (`model: haiku` + `effort: medium`) for narrowly scoped, checkable, high-volume or latency-sensitive work: classification, routing, extraction, summarisation, compaction, lookups, bounded read sweeps, and subagent work of that shape. `high` for checked knowledge work; compare against Sonnet before going higher. Coding and implementation stay on rung 1. No `low` pin on a Claude Code Haiku agent without testing, and keep each request under 100,000 prompt tokens, where its prices step up 5x. Not for complex agentic coding, open-ended judgement, uncheckable factual answers, GUI computer use on untrusted content, or unattended broad-permission workers. Evidence, measured against Sonnet 5.5: Part 3 of `claude-haiku-5-5-compatibility.md`.
- **Zero data retention:** Opus 5.6 needs 30-day retention unless the organisation is eligible for an exemption, and Fable 5.2 was not available under zero data retention at its release. Otherwise use Opus 5.5 or Sonnet 5.6.
- **Provider caveat:** from Claude Code 2.1.354 `sonnet` and `opus` are 5.6 on every provider, with the exceptions in Alias Targets above. `haiku` is Haiku 5.5 only on the Anthropic API; elsewhere it is Haiku 4.5, which has no effort levels, unless `ANTHROPIC_DEFAULT_HAIKU_MODEL` names a Haiku 5.5 ID the provider serves. Keep the aliases in instruction files.
- **Effort pins:** main-thread skills and commands carry no pin; any agent or forked skill that pins `model` pins `effort` with it. An unpinned agent on the session's model inherits the session effort; since Claude Code 2.1.317 an unpinned agent on a different model uses that model's saved effort or its default, and `CLAUDE_CODE_SUBAGENT_EFFORT` (2.1.316) overrides both for non-fork agents with no pin. Pin effort anyway so the level does not depend on per-user settings. Agent and `context: fork` pins are cache-safe. A per-call `effort` on the Agent tool (2.1.292+), like a per-call `model`, replaces the agent's pin; conversation forks ignore both. Pass them to a pinned agent only for a deliberate one-off change you state to the user.

### Escalation order

1. Give the model a way to verify its own work (tests, a checker, a source to compare against).
2. Change one step on the ladder: from Sonnet to Opus, then `medium` to `high` to `xhigh`.
3. Move to **Fable 5.2 at `high`** when Opus 5.6 at `xhigh` still falls short.

### Supporting patterns

- **Checkable batches:** run them at `low` and re-run only the failures at a higher level.
- **Split by task kind:** keep code edits and judgement calls on the main model; send search and log reading to Haiku or Sonnet subagents at their default effort.
- **Orchestrator with parallel workers:** suits work bigger than one context window, not chains of dependent steps.
- **Model switches cost:** a switch pays a cache write on the whole conversation, and most switches lose the thinking blocks (Opus 5.6's are readable by no other model).
- **Explore runs on the session model:** define an `Explore` agent with `model: haiku` to keep it cheap.
- **Literal-model wording:** write prompts and tool descriptions precisely enough for the most literal model that may run them.

| Dominant constraint | Better pick |
|---|---|
| Latency-sensitive or interactive | **Sonnet 5.6 or Opus 5.6 at `low`**, where a person reads every response (Anthropic rates Sonnet "Fast", Opus "Moderate"); **Haiku 5.5** ("Fastest") where the task is narrowly scoped and checkable |
| Routine high-volume | **Haiku 5.5 at `medium`** for narrowly scoped, checkable work; **Sonnet 5.6 at `medium` or `low`** for anything that involves coding or judgement |
| Capability ceiling, latency-tolerant | **Opus 5.6 at `xhigh`**, then **Fable 5.2 at `high`** |
| Drawings, screenshots, 3D, or mouse control | **Opus 5.6** (Anthropic: its clearest lead) |

**Per-model effort starting points:**
- **Sonnet 5.6:** `medium`; `low` for mechanical, high-volume, or cost-led work. Above that, prefer Opus.
- **Opus 5.6:** `medium`; `low` for quickly checked work; `high` for rung 3; `xhigh` for rung 4.
- **Haiku 5.5:** `medium`; `high` for checked knowledge work, longer agent tasks, and strict instruction following.
- **Fable 5.2:** `high`. Claude Code starts it at `medium`, so set the level. `xhigh` doubles the cost for 0.3 points on the index above.
- **Opus 5.5 and Sonnet 5.5** (where still used): `medium`; their evidence is in their own files.

**Cache safety is the third axis.** See `cache-and-token-efficiency.md`. On Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, and Fable 5.1 and later, an effort change keeps the cache with an API key or a Claude subscription, and from Claude Code 2.1.347 also on Amazon Bedrock, Google Cloud's Agent Platform, and a Claude apps gateway (not with `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or under HIPAA; docs read 2026-12-22). A model change never does.
