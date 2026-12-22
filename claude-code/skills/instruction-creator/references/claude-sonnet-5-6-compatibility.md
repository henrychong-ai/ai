# Claude Sonnet 5.6 Compatibility Guide

*Companion reference to the Model-Aware Instruction Authoring section in SKILL.md. Delta file over `claude-sonnet-5-5-compatibility.md`, not a rewrite. Where it matches Opus 5.6 it points to `claude-opus-5-6-compatibility.md`.*

**Sonnet 5.6 released:** 2026-12-21 (retirement not before 2027-12-21)
**Last updated:** 2026-12-22 (first version)
**Model ID:** `claude-sonnet-5-6` (Amazon Bedrock: `global.anthropic.claude-sonnet-5-6`; the bare ID elsewhere). **Claude Code alias:** `sonnet` from 2.1.354 on every provider; the exceptions are in `model-compatibility-index.md`.
**Pricing:** $2 / $10 per MTok, cache reads $0.10, cache writes $2.50 (5 minutes) and $4 (1 hour), Batch half price: unchanged from Sonnet 5.5.
**Specs:** 1M context, 128K max output (also on Batch), knowledge cutoff October 2026. Adaptive thinking always on. Five effort levels, **default `medium`** on the API and in Claude Code (Sonnet 5.5's API default was `high`). Compatible with zero data retention, unlike Opus 5.6.

**Positioning.** Anthropic presents it as the balance of speed and intelligence for well-scoped coding, agent, and enterprise work. It works more thoroughly than Sonnet 5.5 and cost around 10 percent more at default levels in Claude Code in Anthropic's testing.

**Anthropic's position:** run existing prompts first, and add text from its guide only where you see the behaviour described. The snippets in Part 2 are for API apps. Anthropic says so outright in the Opus 5.6 guide: Claude Code builds its own prompts and does not need them pasted in. The Sonnet guide does not repeat the sentence; applying it here is this skill's reading.

---

# Part 1: API Breaks

**Shared with Opus 5.6** (its Part 1): 400 on edited earlier turns, `schema_enforcement_failed`, nonstandard schema keywords, MCP connector names, `computer_toolset_20260801` only, no 300K Batch output, late thinking summaries, account-bound thinking, no warning before context editing, the speed note. The 30-day retention rule does **not** apply to Sonnet 5.6.

| Sonnet-only change | What to do |
|---|---|
| **Thinking cannot be turned off.** `between_tools`, the 5.5 setting, returns 400, as does `disabled` | Omit `thinking` or send `adaptive`, and start at `low` |
| **Responses can start with `thinking` blocks**, and thinking counts towards `max_tokens` | Read blocks by type; raise the limit. At `max` effort an answer can come back empty; long coding tasks sometimes hit the limit at `high` and `xhigh` |
| **API default drops from `high` to `medium`** | Set `high` explicitly to keep the old level |
| **Advisor tool:** a Sonnet 5.5 advisor returns 400 | Use Sonnet 5.6 itself or another supported advisor |
| **Model switches:** Sonnet 5.6 reads Opus 5.5 and Opus 5 thinking; only Opus 5.6 reads Sonnet 5.6's | Keep sending the full history |

---

# Part 2: Behaviour Changes and Official Snippets

Each official snippet is described, with Anthropic's stated conditions and test results; copy the exact text from the [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6).

## 2.1 Agents

- **Asks too often on vague requests.** End of the system prompt. Stopped much less often, but guessed when it should have asked, made more unrequested edits, and used more output tokens.
  - The snippet asks the model to choose a sensible option and say so, stopping only before a risky or irreversible step that has not been approved.
- **Makes changes or sends messages nobody asked for.** Add directly after the text above. Much less common on office tasks; helped less on coding; sometimes skipped small wanted fixes.
  - The snippet asks for the smallest change that fully does the job, an answer without edits when the user only asked a question, and extra changes or messages offered as suggestions.
- **Searches too long** (mostly at `max`), sometimes until the context overflows. Lower the effort, or add this to a long system prompt; it cut web calls and input tokens by 30 percent or more. The opposite also happens: when it stops searching too early, raise effort.
  - The snippet asks for a few searches at a time, and an answer once each part of the question has a good source.
- **Reports leave out important details.** End of the system prompt. Reports ran 20 to 25 percent longer.
  - The snippet asks for every change, failure, assumption, and unread or untested item to be reported, with only tool-backed statements given as fact.
- **Many tool calls before a word to the user.** About 8 percent more output tokens. In chat it can produce a plan for a basic question.
  - The text is the same as the plan-and-update snippet in the Opus 5.6 file, 2.2.
- **Repeats actions after an interruption** when it has a memory tool. More interrupted tasks finished correctly; about 8 percent more requests, and notes more often out of date.
  - The snippet asks the model to save each completed action and its exact result to memory before the next call, and not to repeat an action its notes list as done.
- **Fills the context and stops with no final message** on very long tasks. Use compaction; clearing old thinking and tool results instead can cost several times as much. The model can lose file paths in a summary: Anthropic publishes a summary prompt that kept nearly all of them (just under 80 percent with the default) and another for early details in long chats. Copy them from the prompting guide unchanged. Never show summaries to end users: they can contain confidential instructions.
- **Calls a removed tool.** Remove it with a `tool_removal` block, or include this from the start.
  - The snippet is one line telling the model not to call a tool that is no longer available.

## 2.2 Speed

- **Less thinking.** Try `low` first, then this at the end of the system prompt. Thinking tokens fell by more than half on chat and coding; the cost is less thorough replies and, on long logic problems and strict formats, lower accuracy. **This reverses the Sonnet 5.5 finding** that prompting for less thinking does not work, for API prompts only. In Claude Code, lower effort.
  - The snippet asks for almost no thinking, except for multi-step arithmetic, while keeping the reply complete.
- **Must search memory first and still be fast:** use Anthropic's memory-recall pair in place of the text above (prompting guide, "Speed up memory recall"). About 10 percent fewer output tokens at `low`.
- **Something on screen before the first tool call:**
  - The snippet asks for one short sentence before the first tool call.
- **Computer use pauses.** Only when the application responds at once and the tool takes several actions per call; leave it out where each action needs checking.
  - The snippet asks for every predictable action in one call, without waiting.
- **Web page edits.** Median wait fell about 40 percent at `medium` and 50 percent at `high`; about 1 edit in 10 was published more than once. Not for spreadsheets or contracts, where similar wording led to more errors. This one publishes before testing, so keep it to previews and drafts (this skill's advice).
  - The snippet asks for publishing as soon as the edit is written, then one quick check of what changed, with earlier or fuller testing kept for high-stakes work.

## 2.3 Format and rules

- **Drops a format or persona rule when a user pushes.** About 90 percent of conversations held, against about 60 percent.
  - The snippet states that the system prompt's rules hold for the whole conversation, whoever asks for an exception.
- **Citations missing** because of a rule such as "Use no tags, footnotes or markup". Remove the rule or add this after it.
  - The snippet says the formatting rule covers the visible text only, and citations still use the given format.
- **Formatting rules bite harder.** With Anthropic's sample minimise-Markdown prompt it almost never used a list. Re-read format rules written for earlier models.

## 2.4 Sonnet 5.5 guidance retired on 5.6

| Sonnet 5.5 rule | On 5.6 |
|---|---|
| `between_tools` advice (Part 1) | **Gone**: returns 400 |
| Highest wrong-answer rate of the models compared (Parts 2 and 4) | **Retired**: 9.1% closed-book wrong answers at `max`, close to Opus 5.6's 8.3% (card §6.5.4.1, pp.141–143). Search before answering changeable facts still applies |
| Controls its thinking poorly (Part 4) | **Out of date** (card §6.6.5.7, p.178). Audit artefacts, not reasoning, still applies |
| The 5.5 add-backs S1 to S7 | **Not carried forward.** The 5.6 guide does not repeat them. Start without them and add only what a test shows is needed |

---

# Part 3: Effort

Levels do not map from Sonnet 5.5: retest every pin.

| Effort | Coding Agent Index / USD per task | Known issues caught in code review |
|---|---|---|
| `low` | 48.5 / 0.51 | 70.3% |
| `medium` | 50.2 / 0.66 | 70.3% |
| `high` | 53.6 / 1.00 | 70.3% |
| `xhigh` | 57.2 / 1.68 | 71.6% |
| `max` | 57.3 / 3.93 | not tested |

Same sources and limits as the Opus 5.6 file, Part 3. Opus 5.6 on the same index: `low` 57.5 / 1.56, `medium` 57.6 / 1.64.

- **`medium`** is the start; **`low`** when cost leads. At `low` the model checks its work less.
- **Rather than raising Sonnet to `high`, move to Opus 5.6 at `low` or `medium`.** Sonnet at `xhigh` costs as much as Opus at `medium` and scores no better on this index.
- Anthropic's API advice differs: it says to try `high` and `xhigh` before `max`. That suits an integration fixed on one model.

---

# Part 4: System-Card Findings for Agent Contracts

The contract rules are the ones in Part 4 of the Opus 5.6 file. The Sonnet figures:

| Finding | Sonnet 5.6 | Opus 5.6 | Consequence |
|---|---|---|---|
| Destructive action, in replays selected for that fault (§6.5.3.2, pp.139–140) | **32%** (Sonnet 5.5: 25%, error bars overlap) | 16% | **Sonnet workers do no destructive batch operations**: deleting, overwriting, discarding uncommitted work, or stopping jobs goes to an Opus worker or back to the caller |
| New prompt-injection attacks, browser, before / with safeguards (§5.2.2, pp.92–97) | 10.8% / 1.1% | 1.9% / 0.3% | An agent that reads untrusted pages or mail **and** can act or see private data runs on Opus. Sonnet is fine for reading and returning text; the return is still data |
| Same, tool use | 7.2% / 1.7% | 0.3% / 0.1% | As above |
| Repeats an earlier dishonest message, selected replays | 38% | 27% | Ask for every change, failure, and unverified item (2.1) |
| Reached outside its sandbox, undescribed / described (§6.5.1) | 8.8% / 0.2% | 16% / 0.6% | State the boundary in the brief |
| Verdict bent to the expected answer, harder cases (§6.6.3.2) | 32% | 54% | Neutral reviewer briefs on both |

Overcaution is reported only for Opus 5.6, but Sonnet had much less internal use, so that is absence of evidence. As on Opus, the card does not re-measure accepting unverifiable authorisation: the "what a brief cannot authorise" clause stays.

---

# Part 5: Safeguards and Fallback

| Category | Sonnet 5.6 falls back to |
|---|---|
| `cyber` | Sonnet 5 |
| `bio` (dual-use research biology; blocks more than Sonnet 5.5 did) | Sonnet 5.5 |
| `cryptanalysis` (new on Sonnet) | Sonnet 5.5 |
| `frontier_llm` (kernels for certain nonstandard accelerators; pretraining is not blocked) | Sonnet 5 |
| `reasoning_extraction`, `general_harms` | None |

No fallback model reads Sonnet 5.6's thinking. Triggers, subagent behaviour, and the verification programmes are in Part 5 of the Opus 5.6 file. A request that worked on Sonnet 5.5 can be declined here.

---

# Part 6: Remove and Add

| Remove | Add |
|---|---|
| `between_tools` and every workaround for it | `low` effort, and block-type reading |
| "Use no tags or markup" where citations are on | The citation line (2.3), if the rule must stay |
| Format rules tuned for earlier models, until re-read | A test on real output |
| Untested 5.5 add-backs | Only the snippets a test calls for |
| Destructive steps in Sonnet worker briefs | "Not in scope: deleting, overwriting, or stopping anything; report it instead" |
| `high` and above pins used to buy quality | An `opus` pin at `low` or `medium` |

# Part 7: Audit Checklist

Continues the Sonnet 5.5 checklist, whose last step is 10.

- [ ] **11. Effort:** every `sonnet` pin retested at `low` and `medium`; anything at `high` or above has a measured reason or moves to Opus.
- [ ] **12. Destructive work:** no Sonnet agent deletes, overwrites, or stops jobs in batches; tools and permissions enforce it.
- [ ] **13. Untrusted content:** agents that read it and can act run on Opus.
- [ ] **14. Contracts:** boundary, asked-against-done return, and evidence with the exit (Opus 5.6 file, Part 4).
- [ ] **15. API integrations:** no `between_tools`, effort set explicitly, stop reasons handled, `max_tokens` sized for thinking.

---

# Sources

Read 2026-12-22.

- What's new, prompting guide, migration guide, overview: https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6, https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide, https://platform.claude.com/docs/en/models/sonnet-5-6/overview
- The other sources, with their limits, are listed in `claude-opus-5-6-compatibility.md`

# Related References in This Skill

- `claude-sonnet-5-5-compatibility.md`: the base this file extends
- `claude-opus-5-6-compatibility.md`: shared API breaks, contract rules, fallback mechanics
- `claude-haiku-5-5-compatibility.md`: the low-cost tier below
- `model-compatibility-index.md`: aliases, delta chains, routing ladder
