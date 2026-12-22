# Structure That Now Costs More Than It Helps

*When to take scaffolding out of a skill, agent, command, or harness. From Anthropic's "Unhobbling agent harnesses" (8 December 2026).*

**What the figures are.** Anthropic added one pattern at a time to a small support-desk test (44 tickets) and measured cost per ticket. None of the patterns improved accuracy. Anthropic planted them itself and calls the audit result "illustrative". The verification test names Opus 5.5; none was run on the 5.6 models. Use the figures to decide what to test, not as a forecast.

| Pattern | Measured effect | Write instead |
|---|---|---|
| **Verification ritual** ("look it up again", "double-check your work") | about +23% cost | One check of finished work against clear completion criteria; send back specific failures; limit retries |
| **A reviewer on every step** | about +89% cost | One review of the finished work |
| **Compulsory delegation** ("always send X to the specialist") | about +55% cost; the main agent often repeated the lookup | Say when a subagent is worth its cost, and leave the choice open |
| **Emphasis boosters** (IMPORTANT, MUST, CRITICAL, "be extra careful") | about +11% cost | The rule as a plain sentence, with when it applies and why. For more depth, raise effort |
| **Undersized budget** (a token countdown too small for the job) | 41% of the last five tickets in each shift resolved, against 100% with a larger budget | Show the real limits, sized to the work; keep a hard limit as a backstop |

Also in the article, without figures: reasoning scaffolds and "think" tools (built-in thinking replaces them, and asking for written-out reasoning can be declined); fixed step lists where the order does not matter; narrow single-purpose tools where a general one would do; fixed subagent roles; and no view of elapsed time.

## Keep

**Real safety limits stay**, with their emphasis if they have it: approval gates, destructive-action and secret-handling rules, tenant and access boundaries, clinical, legal, and compliance rules, and test-integrity rules. The article keeps required approvals, narrow tools that enforce a boundary, and hard limits as backstops. Where a rule must never break, enforce it with a permission rule, a hook, or a CI check.

Also keep:
- steps whose order or completeness matters, such as a release or a migration;
- a review that is the product, such as a pre-merge review of shipping code. The cost finding is about reviewing every step, not the finished change;
- a return format that asks a worker what it did not check. That is reporting, not re-checking.

## Method

1. Run `/doctor prompt-audit` on Claude Code instruction files (2.1.283+), `/claude-api prompt-audit` on API prompts, and `/claude-api harness-audit` on harness code. They propose changes; read each one against the Keep list.
2. Take out one pattern at a time and compare cost and result on real tasks (SKILL.md, Prompt-Debt A/B Audit).
3. Put a line back only when its removal shows a failure.

Source: https://claude.dev/blog/unhobbling-agent-harnesses/ (read 2026-12-22). Command versions: https://code.claude.com/docs/en/commands.
