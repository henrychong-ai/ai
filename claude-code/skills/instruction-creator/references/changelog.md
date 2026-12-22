# Instruction Creator: Changelog

Newest first. History only: nothing here is an instruction, and older entries describe the models and rules of their day.

## 2026-12-22

Opus 5.6 and Sonnet 5.6 (rel. 2026-12-21, the `opus` and `sonnet` aliases from Claude Code 2.1.354) delta pass: `references/claude-opus-5-6-compatibility.md` and `references/claude-sonnet-5-6-compatibility.md` added over the 5.5 files. The routing ladder now has five rungs: Sonnet 5.6 `medium`; Opus 5.6 `medium` (sessions), `high`, `xhigh`; Fable 5.2 `high`. New `references/harness-structure-costs.md`. The agent contract gains a stated working boundary, an asked-against-done return, "an objection is information, not a veto", "propose rules, do not write them", neutral reviewer briefs, and no destructive batch work on Sonnet. Effort-change cache wording updated from the docs. The Command Template no longer contains the live arguments placeholder. The writing-style rule for CLAUDE.md now asks for complete sentences and cuts filler, not grammar. This history moved out of SKILL.md. Official prompting snippets are now described and linked in every compatibility file instead of quoted, so copy the exact text from Anthropic's prompting guides.

## 2026-11-10

Fable 5.2 (rel. 2026-11-09, the `fable` alias from CC 2.1.321) delta pass: `references/claude-fable-5-2-compatibility.md` added. Routing: sessions start on Opus 5.5 at `medium` (Sonnet 5.5 at `medium` stays the agent and forked-skill default), and rung 4 becomes Fable 5.2 at `medium`, then `high`, as the main thread leading large runs with pinned Opus workers; Opus 5.5 at `xhigh` only where Fable is unavailable or zero data retention is required. New prompt-debt grep checks for anything Fable 5.2 may run (exceptions outside the rule, broad approval classes, delegation lines, stale cautions, token budgets, hard style caps, "treat that answer as done"); the agent contract adds the blocked-action and peer-agreement lines, a fuller return, and orchestrator handling of subagent returns as data.

## 2026-11-04

Subagent default effort (verified on Claude Code 2.1.317): an agent with no `effort` pin inherits session effort only when it runs on the session's model; since 2.1.317 an agent on a different model uses that model's saved effort or its default, and `CLAUDE_CODE_SUBAGENT_EFFORT` (2.1.316) overrides both for non-fork agents with no frontmatter or per-call `effort`; forks, pins, and per-call values are unaffected.

## 2026-10-16

The Agent tool takes a per-call `effort` (Claude Code 2.1.292+) that, like per-call `model`, overrides an agent's frontmatter pin (verified on 2.1.300); forks still ignore both, and the effort resolution order and fork rules are updated to match.

## 2026-10-08

Haiku 5.5 (rel. 2026-10-07, the `haiku` alias on the Anthropic API from CC 2.1.293) delta pass: `references/claude-haiku-5-5-compatibility.md` added (standalone Haiku chain against Haiku 4.5: five API breaks and where it differs from Opus 5.5 and Sonnet 5.5, a guide to six official snippets with their conditions, system-card findings for agent contracts, classifier refusals with no fallback model); Haiku 5.5 sits **below the routing ladder** as the low-cost tier for narrowly scoped, checkable, high-volume work (`model: haiku` + `effort: medium`; rung 1 stays Sonnet 5.5 at `medium`); first Haiku with effort levels; prices step up 5x above 100K-token prompts; effort-change cache exception now covers Haiku 5.5.

## 2026-10-05

Account-level instruction field: in the new Claude experience (Claude Desktop 2.x) Cowork global instructions are part of **Instructions for Claude** (Settings → General) and apply to every conversation, so the 32,768-code-point cap covers ONE combined text; new warning wording and counting rule; paste artefacts must scope tool-dependent rules by session kind (limits table in SKILL.md; conversion guide § "Instruction Size Limits by Surface").

## 2026-09-29

Sonnet 5.5 (rel. 2026-09-28, the `sonnet` alias on the Anthropic API from CC 2.1.284) delta pass: `references/claude-sonnet-5-5-compatibility.md` added (standalone Sonnet chain: `between_tools` and account-bound thinking, a guide to seven official snippets scoped by effort, model-conditional add-backs that run against removal-first, system-card authoring findings, fallback to Sonnet 5); **recommended routing ladder** — Sonnet 5.5 at `medium` by default (agents and forked skills pin `model: sonnet` + `effort: medium`, replacing the 2026-09-24/24b `model: opus`, effort-omitted default), step up to Opus 5.5 at `medium` or `high`, Opus 5.5 at `xhigh` normally only for a main thread overseeing large runs with pinned Opus workers; Opus 5.5 file amended from its system card (safeguards and fallback, authorisation carve-out for keep-going rules, pasted-text hardening, reporting discipline); agent contract names what a brief cannot authorise; effort-change cache exception now covers Sonnet 5.5; `claude plugin eval` and `/claude-api prompt-audit` added to the prompt-debt audit; CLAUDE.md size guidance aligned with the official under-200-lines recommendation.

## 2026-09-25

Agent Template Structure: subagents already load the user's CLAUDE.md, rules files, and auto-memory MEMORY.md (verified on Claude Code 2.1.282), so agent bodies should not restate those conventions.

## 2026-09-24d

Opus 5.5 harness injection firmed up: the silence nudge is confirmed on 2.1.280–2.1.281; the Fable 5.1 finish-the-task blocks were absent in an Opus 5.5 session, so a CLAUDE.md continuation rule naming the specific stops adds behaviour there (Opus 5.5 file Part 3).

## 2026-09-24b

Agent template now matches Model Configuration (`model: opus`, `effort` omitted, leaf-worker `disallowedTools`) with a lean role + contract body; TodoWrite references corrected to the Task* tools (off by default on current models) and dropped as an agent-vs-skill differentiator; Codex example model names updated.

## 2026-09-24

Opus 5.5 (rel. 2026-09-22, now the `opus` alias) delta pass: `references/claude-opus-5-5-compatibility.md` added (API breaks, effort recalibration to a `medium` default, thinking-line removal, unattended early stops, Claude Code harness split); new `references/model-compatibility-index.md` takes the model catalogue, delta chain, per-model headline deltas, and routing out of SKILL.md; effort-change cache exception on Opus 5.5 / Fable 5.1; recommended `model: opus` default for agents and forked skills, stated separately from the harness default; built-in agent model tables corrected.

## 2026-09-21

Skill-zip archive layout: Claude rejects any skill zip with a member outside the single top-level folder ("All files must be inside the top-level folder"; a bare root-level `manifest.json` is enough to trigger it). `packaging_checks.check_archive_layout()` gates both packagers; rule + one-line diagnostic in the packaging guide § Single Top-Level Folder.

## 2026-09-14

Instruction size limits by surface: the account-level Claude Desktop / claude.ai "Instructions for Claude" field is capped at 32,768 Unicode code points and *blocks* the whole instruction set when exceeded (server-side, undocumented; observed on Desktop 1.52386.6). New limits table + paste-field derivation rule (SKILL.md § Platform Considerations; conversion guide § "Instruction Size Limits by Surface").

## 2026-09-10

Skill-zip frontmatter literalness: `convert_to_claudeai.py` no longer re-serialises frontmatter (textual field removal; a YAML dump had emitted `\u2014` escapes and `\` line folds that Claude Desktop rejects); `packaging_checks.py` gains an always-on frontmatter-literal gate (packaging guide § Built-In Packaging Enforcement; YAML guide `description` note).

## 2026-09-01

Fable 5.1 (rel. 2026-09-01) delta pass: `references/claude-fable-5-1-compatibility.md` added (9 behavioural deltas, harness-injected vs author-owned rule, effort/cost calculus, safeguards/fallback, system-card authoring findings); models table, effort ladder (`max` added), cache math, and checklists refreshed.

## 2026-08-14

Fork subagents: "Forking — Two Distinct Mechanisms" disambiguation (conversation forks `subagent_type: "fork"`/`/subtask` vs `context: fork` frontmatter), fork delegation calculus (forks cannot be model/effort-pinned), `background:` frontmatter field, cache-reference correction (`context: fork` skills receive NO conversation history), Fable 5 fork-economics delta, CC→Codex fork mapping.

## 2026-08-03

Opus 5 compatibility reference added (`references/claude-opus-5-compatibility.md`): removal-first reaches the Opus tier (verification scaffolds, self-correction nudges, review severity pre-filters now hurt), effort↮length decoupling, thinking-on-by-default mechanics, behavioural A/B prompt-debt audit.

## 2026-06-16

CC→Codex conversion guide added (`references/cc-to-codex-conversion-guide.md` + `templates/cc-to-codex-assessment-template.md`): mechanic map, T1/T2/T3 tiers, Tier-A/B distribution decision, data + harness-tool gates.

## 2026-06-10

Fable 5 (released 2026-06-09; **new tier above Opus**, not an Opus replacement) multi-model restructure; per-model deltas now live in `references/claude-<model>-compatibility.md` (supersedes the single-model 4.8 pass, 2026-05-30). Same day: cache-safety & token-efficiency rules — the CC prompt cache is keyed by (model, effort), so model/effort pins belong in subagent contexts only (`references/cache-and-token-efficiency.md`).
