# Instruction Creator: TODO & Open Items

Open work only: everything not yet done, unverified, or deferred for this skill. Finished items are removed; the history is in `references/changelog.md`.

## Claude Code behaviour to observe
- [ ] Observe what Claude Code injects into Opus 5.6 and Sonnet 5.6 sessions and subagents, across more than one session and version, then update SKILL.md's "Harness-Injected on Claude Code" and the 5.6 files. The same check is still open for Sonnet 5.5, and for Opus 5.5 in Claude Desktop and Cowork.
- [ ] Haiku 5.5 harness injection: verify which harness text Claude Code injects in Haiku 5.5 sessions and in `model: haiku` subagents (the silence nudge, the over-planning block, the finish-the-task blocks), then record it in the Haiku 5.5 file Part 6 and in SKILL.md.
- [ ] Fable 5.2 harness injection: the Part 2A set in `references/claude-fable-5-2-compatibility.md` was observed in one session on Claude Code 2.1.322. Confirm it across more sessions and versions, and check whether Claude Desktop and Cowork inject the same set.
- [ ] Confirm the `modelSettings` key Claude Code writes for Sonnet 5.5 and Sonnet 5.6 (`claude-sonnet-5-5` is inferred from the canonical-name rule, not observed).
- [ ] Verify how a `model: haiku` subagent behaves on Claude Code builds before v2.1.293 and on non-Anthropic providers (Bedrock, Agent Platform, Foundry, Claude Platform on AWS), where `haiku` is Haiku 4.5: which model actually runs, and what an `effort:` pin does on a model with no effort levels.
- [ ] Confirm with a live test that `/effort` keeps the prompt cache on Fable 5.2, Opus 5.6, and Sonnet 5.6 in Claude Code, and on Bedrock, Agent Platform, and gateways from 2.1.347. The docs say it does. Claude Cowork is not documented either way.
- [ ] Find out whether the Workflow tool's agents switch models or fail when a safety check fires. This is not documented.
- [ ] Check whether a `reasoning` or `thinking` input field on an MCP tool causes `reasoning_extraction` refusals on the 5.6 models. The refusal-categories page names that shape; untested.
- [ ] Confirm whether `/claude-api build-eval` and `/claude-api hillclimb` can drive a `claude -p` runner to evaluate skills (undocumented; both target apps that call the Claude API). Until confirmed, use `claude plugin eval` (v2.1.269+) for skill evals.

## Claude Desktop instruction fields to verify
- [ ] Verify whether Claude Desktop Code-tab sessions receive the account-level "Instructions for Claude" text in addition to `~/.claude/CLAUDE.md`. If they do, paste artefacts for that field need an explicit line saying that CLAUDE.md is canonical.
- [ ] Confirm whether the old Settings → Cowork field disappears or freezes after an account moves to the new Claude experience, and whether the limit ever differs from 32,768.

## Measurements
- [ ] The routing ladder rests on public benchmarks, mostly single runs at API prices. Measure on real work: Sonnet 5.6 at `low` and `medium`; Opus 5.6 at `low`, `medium`, `high`, and `xhigh`; and an Opus 5.6 lead against a Fable 5.2 lead (Anthropic's advice and its own system card point in different directions).
- [ ] The Haiku effort recommendation (`effort: medium`; `high` for checked knowledge work; no `low` on Claude Code agents without testing) is reasoned from Anthropic's published figures and prompting guide, not measured in Claude Code. Measure a pinned Haiku agent at `low`, `medium`, and `high` on real subagent tasks and revise Part 3 of the Haiku 5.5 file.
- [ ] The agent templates suggest "Use PROACTIVELY" in descriptions. Test whether it causes needless delegation on the 5.6 models.

## Sources to re-read
- [ ] The 5.6 system card was read in part (safeguards, safety, alignment, and agent-team sections). Read the capability sections before citing them.
- [ ] Read the Fable 5.2 system-card sections not yet covered (listed in the 5.2 file's Research Sources) and fold in anything that changes authoring.
- [ ] Haiku 5.5 system-card figures marked "(figure)" were read from bar labels on page images, and the by-effort capability charts (§8) were not read. Re-check them if Anthropic publishes the underlying numbers.
- [ ] Anthropic's Haiku 5.5 sources say nothing on literalness, verbosity, formatting defaults, parallel tool calls, long-context quality, how the 100,000-token price threshold counts cached tokens, or use as an orchestrator. Re-check when the prompting guide or card changes.
- [ ] No figure in `references/harness-structure-costs.md` was measured on a 5.6 model. Re-check if Anthropic repeats the test.
- [ ] Anthropic's "Optimizing for cost and intelligence" page measured Sonnet 5 only when last read (https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence). Refresh the Sonnet cost-per-task figures when newer ones are published.
- [ ] The docs conflict on steering thinking: the Claude Code model-config page says a prompt or CLAUDE.md can make the model think more or less often, while the Sonnet 5.5 prompting guide says a request to think less is unreliable. The Sonnet 5.6 guide publishes a prompt that does reduce it on the API. The effect in Claude Code is untested.
- [ ] Collect field reports for Fable 5.2, Opus 5.6, and Sonnet 5.6, and add them to the matching files.

## Scripts
- [ ] `.claudeai-exclude` (per-skill packaging excludes) is read only by `convert_to_claudeai.py`; `package_skill.py` applies its fixed exclusion lists and ignores the file. Decide whether the verbatim packager should honour it too, then update `references/claude-desktop-packaging-guide.md` § What the packagers leave out.
