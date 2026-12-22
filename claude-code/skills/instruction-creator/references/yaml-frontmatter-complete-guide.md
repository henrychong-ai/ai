# YAML Frontmatter Complete Guide

**Comprehensive reference for all instruction file YAML frontmatter fields**
**Updated: 2026-12-22 (v2.1.354+; Opus 5.6 and Sonnet 5.6 behind `opus` and `sonnet`, five-rung ladder, cache exception re-read). 2026-11-10 (v2.1.321+; Fable 5.2 behind `fable`, `medium` default effort in Claude Code, cache exception covers "Fable 5.1 and later" per the docs). 2026-10-08 (v2.1.293+; Haiku 5.5: `haiku` + `effort: medium` for the low-cost tier, effort levels and cache exception). 2026-09-29 (Claude Code v2.1.284+; Sonnet 5.5, `sonnet` + `effort: medium` recommended agent default). 2026-09-24 (v2.1.280+; `model`/`effort` defaults, Opus 5.5)**

---

## Skills & Slash Commands Merge (v2.1.3)

As of Claude Code v2.1.3, **skills and slash commands have been merged** under a unified `Skill` tool. This simplifies the mental model with no change in actual behavior:

- Both are now handled by the same underlying mechanism
- Skills are visible in the `/` menu by default (opt-out with `user-invocable: false`)
- Both can use `context: fork` and `agent` fields for isolated execution
- The distinction is now purely organizational:
  - **Skills**: Directory structure with SKILL.md + bundled resources
  - **Slash Commands**: Single .md files for quick prompts

---

## Agent Front Matter

**Location:** `~/.claude/agents/*.md`

### Complete Field Reference

```yaml
---
name: agent-name                    # Required: kebab-case identifier
description: Brief description...   # Required: specialization + when to use
model: sonnet                       # Optional; recommended default sonnet + effort: medium, step up to opus (aliases: opus/fable/sonnet/haiku/inherit)
effort: medium                      # Optional; pin it with every model pin
tools: Read, Grep, Glob, Bash       # Optional: tools agent can use (inherits all if omitted)
disallowedTools: Write, Edit        # Optional: tools to explicitly deny
permissionMode: default             # Optional: default|acceptEdits|dontAsk|bypassPermissions|plan
skills: pr-review, security-check   # Optional: skills to auto-load into agent context
hooks:                              # Optional: lifecycle hooks scoped to agent
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./validate.sh"
  PostToolUse:
    - matcher: "Edit|Write"
      hooks:
        - type: command
          command: "./lint.sh"
  Stop:
    - hooks:
        - type: command
          command: "./cleanup.sh"
---
```

### Field Specifications

#### `name` (Required)
- **Format:** kebab-case (lowercase with hyphens)
- **Purpose:** Agent identifier, must match filename
- **Examples:** `compliance-officer`, `typescript`, `code-reviewer`
- **Rules:** No spaces, no underscores, max 64 characters

#### `description` (Required)
- **Format:** Single paragraph, 1-3 sentences
- **Purpose:** Agent capabilities and when to use
- **Pattern:** "[Specialization]. [Capabilities]. Use PROACTIVELY for [triggers]."
- **Examples:**
  - `"TypeScript specialist with advanced type system mastery. Use PROACTIVELY for TypeScript type-safety reviews."`
  - `"Code review expert. Reviews for quality, security, maintainability. Use PROACTIVELY for PR reviews."`

#### `model` (Optional)
- **Format:** Model alias or full ID
- **Purpose:** Specifies Claude model for agent execution
- **Values:** `opus`, `fable`, `sonnet`, `haiku`, a full model ID such as `claude-opus-5-5`, or `inherit` (the main conversation's model)
- **Harness default (when omitted):** the subagent model order below ends at the **main conversation's model**; there is no fixed `sonnet` default
- **Recommended default for authored agents:** `model: sonnet` with `effort: medium` pinned (rung 1 of the routing ladder in `model-compatibility-index.md`; `sonnet` is Sonnet 5.6 from CC 2.1.354). Step up to `model: opus` with `effort: medium` for quality, `high` for in-depth work, shipping code, and review, or `xhigh` for what `high` did not solve; `haiku` with `effort: medium` (Haiku 5.5 on the Anthropic API from CC 2.1.293; Haiku 4.5, which has no effort levels, on other providers) for narrowly scoped, checkable, high-volume work below rung 1; `fable` with `effort: high` only after Opus at `xhigh` falls short, or to lead large agent teams. Some Bedrock regions and gateways resolve `sonnet` and `opus` to older versions (provider caveat in the index)
- **Alias inheritance:** when the main conversation is already in the alias's family, `sonnet` or `opus` resolves to the main model's exact ID, including any `[1m]` suffix
- **Best Practice:** Use aliases, not version IDs. Aliases track each provider's target for the family, not always the latest model: `haiku` is Haiku 5.5 only on the Anthropic API (provider caveat in `model-compatibility-index.md`)

**Priority Order (code.claude.com/docs/en/sub-agents, verified 2026-09-24):**
1. Per-invocation `model` parameter (explicit override)
2. Agent YAML `model` field (`inherit` = main conversation's model)
3. `CLAUDE_CODE_SUBAGENT_MODEL` env var, when set
4. Main conversation's model

**Cache note:** agents execute as subagents with their own conversation and own cache (5m TTL) — a `model`/`effort` pin here never disturbs the main conversation's prompt cache. This makes agents the natural home for pinned model/effort work, unlike skill/command pins (see those sections). Detail: `cache-and-token-efficiency.md`.

#### `effort` (Optional)
- **Format:** String enum
- **Purpose:** Override model effort level during agent execution
- **Values:** `low` (○), `medium` (◐), `high` (●), `xhigh` (◉ — Fable 5.x / Opus 4.7 and later / Sonnet 5 and later / Haiku 5.5), `max` (◎ — the same models plus Opus 4.6 and Sonnet 4.6; effort values are model-relative, see `model-compatibility-index.md`)
- **Default:** Inherits session effort level when the agent runs on the session's model (Opus 5.6, Sonnet 5.6, Haiku 5.5, and Fable 5.2 sessions default to `medium` in Claude Code). Since Claude Code 2.1.317 an agent on a different model from the session uses that model's saved effort level (`/effort` saves per model under `modelSettings`) or its default instead; `CLAUDE_CODE_SUBAGENT_EFFORT` (2.1.316) overrides both for any non-fork agent with no frontmatter or per-call `effort` (verified 2026-11-04 on 2.1.317).
- **When to pin (agents):** with every model pin — any agent that pins `model` pins `effort` with it (routing ladder in `model-compatibility-index.md`). An unpinned agent on the session's model under a Fable 5.2 `high` session runs at `high`; a `model: opus` agent there gets Opus's saved or default effort, not one you chose. Agent pins are cache-safe (own context)
- **Behaviour:** Overrides session effort while agent is active; reverts when complete
- **Note:** Cannot override `CLAUDE_CODE_EFFORT_LEVEL` env var
- **Per-call override:** a per-call `effort` on the Agent tool (Claude Code 2.1.292+) replaces this pin for that spawn (verified on 2.1.300; the pinned `model` is unchanged unless `model` is also passed); conversation forks ignore both `model` and `effort`. Pass it to a pinned agent only for a deliberate one-off change you state to the user.
- **Priority:** env var > per-call Agent `effort` > frontmatter > session `/effort` > settings (`modelSettings`; a top-level user `effortLevel` is ignored for Opus 5.5 and later models) > model default

#### `tools` (Optional)
- **Format:** Comma-separated string or YAML list
- **Purpose:** Specify which tools the agent can use
- **Default:** Inherits all tools if omitted
- **Examples:**
  ```yaml
  tools: Read, Grep, Glob, Bash
  # or YAML list:
  tools:
    - Read
    - Grep
    - Glob
    - Bash
  ```

#### `disallowedTools` (Optional)
- **Format:** Comma-separated string or YAML list
- **Purpose:** Explicitly deny specific tools (removed from inherited or specified list)
- **Examples:**
  ```yaml
  disallowedTools: Write, Edit
  # or:
  disallowedTools:
    - Write
    - Edit
  ```

#### `permissionMode` (Optional)
- **Format:** String enum
- **Purpose:** Set permission mode for agent execution
- **Values:**
  - `default` - Standard permission prompts
  - `acceptEdits` - Auto-accept file edits
  - `dontAsk` - Skip most permission prompts
  - `bypassPermissions` - Skip all permission checks
  - `plan` - Plan mode (read-only research)
- **Default:** `default`

#### `skills` (Optional)
- **Format:** Comma-separated string or YAML list
- **Purpose:** Skills to load into agent context at startup (full content injected)
- **Note:** Different from tools - these are skills whose instructions become part of agent context
- **Examples:**
  ```yaml
  skills: pr-review, security-check
  # or:
  skills:
    - pr-review
    - security-check
  ```

#### `hooks` (Optional)
- **Format:** YAML object with hook events
- **Purpose:** Define lifecycle hooks scoped to agent
- **Supported Events:** `PreToolUse`, `PostToolUse`, `Stop`
- **Note:** `Stop` hooks are automatically converted to `SubagentStop` events for agents
- **See:** Hooks Reference section below

---

## Skill Front Matter

**Location:** `~/.claude/skills/*/SKILL.md`

### Complete Field Reference

```yaml
---
name: skill-name                    # Required: kebab-case identifier
description: This skill should...   # Required: third-person usage description
allowed-tools: Read, Grep, Glob     # Optional: tools Claude can use without permission
model: sonnet                       # Optional: model override; pair with context: fork (cache rule); recommended sonnet + effort: medium
effort: medium                      # Optional: pinned with the model (forked skills only)
context: fork                       # Optional: run in isolated sub-agent context
agent: Explore                      # Optional: agent type when context: fork (requires context: fork)
user-invocable: true                # Optional: show in /menu (default: true)
disable-model-invocation: false     # Optional: prevent Skill tool from calling (default: false)
hooks:                              # Optional: lifecycle hooks scoped to skill
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./validate.sh"
          once: true
---
```

### Field Specifications

#### `name` (Required)
- **Format:** kebab-case (lowercase with hyphens)
- **Purpose:** Skill identifier, matches parent directory name
- **Examples:** `pdf`, `xlsx`, `release-notes`, `instruction-creator`
- **Rules:** No spaces, no underscores, max 64 characters

#### `description` (Required)
- **Format:** Third-person voice, 1-3 sentences, max 1024 chars
- **Purpose:** What skill does and when to use it (Claude uses this for auto-discovery)
- **Pattern:** "This skill should be used when [use cases]. [Capabilities]. [Special triggers]."
- **Voice:** Always third-person ("This skill should be used when...")
- **⚠️ Write it literally (Claude Desktop zips):** keep the value on one line and type non-ASCII characters (em-dashes, curly quotes) as themselves. Claude Desktop's skill validator rejects a frontmatter containing `\u`/`\x` escapes or a `\` line continuation — the output of any YAML dumper round-trip. Never regenerate SKILL.md frontmatter through a YAML library; `packaging_checks.py` enforces this at build time.

#### `allowed-tools` (Optional)
- **Format:** Comma-separated string or YAML list
- **Purpose:** Tools Claude can use without asking permission when skill is active
- **Examples:**
  ```yaml
  allowed-tools: Read, Grep, Glob
  # or with patterns:
  allowed-tools: Bash(python:*), Bash(git:*)
  # or YAML list:
  allowed-tools:
    - Read
    - Grep
    - Glob
    - Bash(python:*)
  ```

#### `model` (Optional)
- **Format:** Model alias or full ID
- **Purpose:** Override model when skill is active
- **Values:** same as `/model` (`opus`, `fable`, `sonnet`, `haiku`, a full model ID), or `inherit` to keep the active model
- **Default when omitted:** the session model (main thread) or, with `context: fork`, the subagent model order
- **Scope:** applies to the MAIN conversation for the rest of the current turn; the session model resumes on the next user prompt
- **⚠️ Cache:** the CC prompt cache is keyed by (model, effort) — a main-thread pin forces a full uncached re-read of the conversation at activation plus a partial re-read at revert (double cache-bust). **Always pair a skill model pin with `context: fork` (+ `agent:`) so it runs as a subagent.** Detail: `cache-and-token-efficiency.md`

#### `effort` (Optional)
- **Format:** String enum
- **Purpose:** Override model effort level when skill is invoked
- **Values:** `low` (○), `medium` (◐), `high` (●), `xhigh` (◉ — Fable 5.x / Opus 4.7 and later / Sonnet 5 and later / Haiku 5.5), `max` (◎ — the same models plus Opus 4.6 and Sonnet 4.6; effort values are model-relative, see `model-compatibility-index.md`)
- **Default:** Inherits session effort level (Opus 5.6, Sonnet 5.6, Haiku 5.5, and Fable 5.2 sessions default to `medium`). Main-thread skills carry no pin; a forked skill that pins `model` pins `effort` with it (routing ladder in `model-compatibility-index.md`)
- **Behaviour:** Overrides session effort while skill is active; reverts when complete
- **Note:** Cannot override `CLAUDE_CODE_EFFORT_LEVEL` env var
- **⚠️ Cache:** on most models the same (model, effort) cache-key rule as `model` — a main-thread effort pin double cache-busts the session, with the entry re-read billed at the active model's rate. On Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, and Fable 5.1 and later, an effort change keeps the cache with an API key or a Claude subscription, and from Claude Code 2.1.347 also on Amazon Bedrock, Google Cloud's Agent Platform, and a Claude apps gateway (not with `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or under HIPAA; docs read 2026-12-22). Pin only with `context: fork` so the skill stays safe on every model and route; a pin equal to the already-active level keeps the cache. Detail: `cache-and-token-efficiency.md`

#### `context` (Optional)
- **Format:** String
- **Purpose:** Set to `fork` to run skill in isolated sub-agent context
- **Value:** `fork` (only valid value)
- **⚠️ Naming trap:** despite the word "fork", this is NOT a conversation fork. The skill body seeds a **fresh** subagent — official docs: "It won't have access to your conversation history." The Agent tool's `subagent_type: "fork"` (a runtime-only conversation fork inheriting full history, session model forced) is a different mechanism with no frontmatter representation. See SKILL.md § "Forking — Two Distinct Mechanisms".
- **⚠️ Model-invocation caveat:** skills invoked programmatically via the Skill tool may not honour `context: fork` (github.com/anthropics/claude-code issue #17283) — when isolation is load-bearing, pair with `disable-model-invocation: true`.
- **Benefits:**
  - Keeps verbose output in separate context
  - Enables complex workflows without cluttering main conversation
  - Only summary/result returned to main conversation

#### `agent` (Optional)
- **Format:** Agent type identifier
- **Purpose:** Specify which agent type to use when `context: fork` is set
- **Requirement:** Only works when `context: fork` is also set
- **Values:**
  - `Explore` - Fast read-only analysis (inherits the main model, capped at Opus on the Claude API; Haiku before v2.1.198)
  - `Plan` - Research and planning (inherits the main model)
  - `general-purpose` - Full capability (`CLAUDE_CODE_SUBAGENT_MODEL` if set, else the main model)
  - Custom agent name from `~/.claude/agents/`
- **Default:** `general-purpose` if not specified

#### `background` (Optional)
- **Format:** Boolean
- **Purpose:** Whether a `context: fork` skill runs in the background (non-blocking) or blocks the invoking turn
- **Values:** `true` (default) or `false`
- **Requirement:** Only meaningful with `context: fork`; requires CC v2.1.218+ (earlier versions always block)
- **⚠️ Gotchas (official docs):**
  - Backgrounded forked skills run with the **narrower background-subagent tool set** (the conversation-fork exemption does not apply) — set `background: false` if a step needs a tool outside it
  - A backgrounded forked skill's edits land outside session checkpoints: `/rewind` cannot undo them; revert via git

#### `user-invocable` (Optional)
- **Format:** Boolean
- **Purpose:** Controls whether skill appears in `/` slash command menu
- **Values:** `true` (default) or `false`
- **Note:** Setting to `false` hides from menu but still allows:
  - Automatic discovery based on description
  - Programmatic invocation via `Skill` tool

#### `disable-model-invocation` (Optional)
- **Format:** Boolean
- **Purpose:** Prevents the `Skill` tool from calling this skill programmatically
- **Values:** `true` or `false` (default)
- **Use Case:** Skills that should only be manually invoked

#### `hooks` (Optional)
- **Format:** YAML object with hook events
- **Purpose:** Define lifecycle hooks scoped to skill
- **Supported Events:** `PreToolUse`, `PostToolUse`, `Stop`
- **Special:** Supports `once: true` option (runs hook once per session, then removed)
- **See:** Hooks Reference section below

---

## Slash Command Front Matter

**Location:** `~/.claude/commands/*.md`

### Complete Field Reference

```yaml
---
description: Brief command purpose      # Optional: command description
allowed-tools: Bash(git:*), Read        # Optional: restrict tool access
argument-hint: [pr-number] [priority]   # Optional: guide expected parameters
model: sonnet                           # Optional: model override; pair with context: fork; recommended sonnet + effort: medium
effort: medium                          # Optional: pinned with the model (forked commands only)
context: fork                           # Optional: run in forked sub-agent context
agent: Explore                          # Optional: agent type when context: fork
disable-model-invocation: false         # Optional: prevent Skill tool from calling
hooks:                                  # Optional: lifecycle hooks
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./validate.sh"
          once: true
---
```

### Field Specifications

#### `description` (Optional)
- **Format:** Brief sentence
- **Purpose:** Organizational metadata shown in command help
- **Examples:** `"Create a git commit"`, `"Search knowledge graph"`

#### `allowed-tools` (Optional)
- **Format:** Tool name pattern string or YAML list
- **Purpose:** Restricts which tools command can use
- **Examples:**
  ```yaml
  allowed-tools: Bash(git:*), Read
  # or YAML list:
  allowed-tools:
    - Bash(git:*)
    - Read
    - Write
  ```

#### `argument-hint` (Optional)
- **Format:** Free-text hint string
- **Purpose:** Guide users on expected argument format (shown in autocomplete)
- **Examples:** `"[city]"`, `"[pr-number] [priority] [assignee]"`

#### `model` (Optional)
- **Format:** Model alias or full ID
- **Purpose:** Override default model for command
- **Values:** same as the skill `model` field (`opus`, `fable`, `sonnet`, `haiku`, a full ID, or `inherit`)
- **⚠️ Cache:** commands share the skill rule — a main-thread pin double cache-busts the session ((model, effort) cache key). Always pair a pin with `context: fork`. Detail: `cache-and-token-efficiency.md`

#### `effort` (Optional)
- **Format:** String enum
- **Purpose:** Override model effort level when command is invoked
- **Values:** `low` (○), `medium` (◐), `high` (●), `xhigh` (◉ — Fable 5.x / Opus 4.7 and later / Sonnet 5 and later / Haiku 5.5), `max` (◎ — the same models plus Opus 4.6 and Sonnet 4.6; effort values are model-relative, see `model-compatibility-index.md`)
- **Default:** Inherits session effort level (Opus 5.6, Sonnet 5.6, Haiku 5.5, and Fable 5.2 sessions default to `medium`). Main-thread commands carry no pin; a forked command that pins `model` pins `effort` with it (routing ladder in `model-compatibility-index.md`)
- **Behaviour:** Overrides session effort while command is active; reverts when complete
- **⚠️ Cache:** same rule as the skill `effort` field — main-thread pins double cache-bust on most models (the effort exception on Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, and Fable 5.1 and later aside); pin only with `context: fork`. Detail: `cache-and-token-efficiency.md`

#### `context` (Optional)
- **Format:** String
- **Purpose:** Set to `fork` to run command in isolated sub-agent context
- **Value:** `fork`
- **⚠️ Naming trap + model-invocation caveat:** same as the skill `context` field above — a fresh subagent with no conversation history, not a conversation fork

#### `agent` (Optional)
- **Format:** Agent type identifier
- **Purpose:** Specify which agent type to use when `context: fork` is set
- **Requirement:** Only works when `context: fork` is also set
- **Values:** `Explore`, `Plan`, `general-purpose`, or custom agent name
- **Default:** `general-purpose`

#### `background` (Optional)
- **Format:** Boolean — same mechanism and gotchas as the skill `background` field above; only meaningful with `context: fork` (v2.1.218+, default `true`)

#### `disable-model-invocation` (Optional)
- **Format:** Boolean
- **Purpose:** Prevents the `Skill` tool from calling this command programmatically
- **Values:** `true` or `false` (default)

#### `hooks` (Optional)
- **Format:** YAML object with hook events
- **Purpose:** Define lifecycle hooks scoped to command
- **Supported Events:** `PreToolUse`, `PostToolUse`, `Stop`
- **Special:** Supports `once: true` option
- **See:** Hooks Reference section below

---

## Hooks Frontmatter Reference

Skills, Agents, and Slash Commands all support hooks in frontmatter. Hooks are scoped to the component's lifecycle and auto-cleanup when the component finishes.

### Supported Events

| Event | Component Support | Purpose |
|-------|-------------------|---------|
| `PreToolUse` | Skills, Agents, Commands | Before tool execution, can block or modify |
| `PostToolUse` | Skills, Agents, Commands | After tool completes successfully |
| `Stop` | Skills, Agents, Commands | When component finishes |

**Note:** For agents, `Stop` hooks are automatically converted to `SubagentStop` events.

### Hook Syntax

```yaml
hooks:
  PreToolUse:
    - matcher: "Bash"           # Tool name pattern to match
      hooks:
        - type: command         # Hook type
          command: "./script.sh" # Command to run
          once: true            # Optional: run only once per session (Skills/Commands only)
  PostToolUse:
    - matcher: "Edit|Write"     # Regex pattern matching
      hooks:
        - type: command
          command: "./lint.sh"
  Stop:
    - hooks:
        - type: command
          command: "./cleanup.sh"
```

### Hook Options

| Option | Type | Description |
|--------|------|-------------|
| `matcher` | string | Tool name pattern (regex supported) |
| `type` | string | Hook type: `command` |
| `command` | string | Shell command to execute |
| `once` | boolean | Run hook only once per session (Skills/Commands only, not Agents) |

### Examples

**Validation before Bash commands:**
```yaml
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate-command.sh"
          once: true
```

**Linting after file edits:**
```yaml
hooks:
  PostToolUse:
    - matcher: "Edit|Write"
      hooks:
        - type: command
          command: "npm run lint"
```

---

## Project Instructions Front Matter

**Location:** Project root or docs directory

```yaml
---
file_type: project_instructions     # Type identifier
version: 1.0                         # Semantic version
last_updated: YYYY-MM-DD            # Last modification date
platform_compatibility: both        # desktop | code | both
business_domain: domain_name        # Business area
token_estimate: ~4000               # Approximate token count
---
```

---

## Context Fork + Agent Decision Tree

```
Is your skill/command doing complex work?
├─ YES: Use context: fork
│   ├─ Read-only analysis? → agent: Explore (read-only; inherits the main model, capped at Opus)
│   ├─ Complex with edits? → agent: general-purpose (full capability)
│   └─ Specialized domain? → agent: your-custom-agent
│
└─ NO: Skip context: fork (run in main conversation)
```

**When to use `context: fork`:**
- Verbose output (test runs, large file analysis)
- Multi-step operations that would clutter context
- Operations that benefit from isolated context window
- Complex workflows where only the summary matters

**`context: fork` vs a conversation fork:** `context: fork` starts a FRESH subagent seeded with the skill body — no conversation history. The Agent tool's `subagent_type: "fork"` / user-typed `/subtask` is the opposite: full history, session model forced (pins ignored), shared prompt cache — and it cannot be authored in frontmatter at all. Choose `context: fork` for self-contained pinned/isolated work; a conversation fork for context-entangled delegation. Full comparison: SKILL.md § "Forking — Two Distinct Mechanisms".

---

## Quick Reference Tables

### Agent Fields Summary

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `name` | Yes | - | kebab-case identifier |
| `description` | Yes | - | Specialization + "Use PROACTIVELY" |
| `model` | No | Main conversation's model (recommended: `sonnet` + `effort: medium`; `opus` to step up) | opus/fable/sonnet/haiku/full ID/inherit |
| `effort` | No | Inherit (pin it with every `model` pin; `medium` with `sonnet`) | low/medium/high/xhigh/max effort override; a per-call Agent `effort` (2.1.292+) overrides it, forks ignore it |
| `tools` | No | All | Tools agent can use |
| `disallowedTools` | No | None | Tools to deny |
| `permissionMode` | No | `default` | Permission behavior |
| `skills` | No | None | Skills to auto-load |
| `hooks` | No | None | Lifecycle hooks |

### Skill Fields Summary

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `name` | Yes | - | kebab-case identifier |
| `description` | Yes | - | Third-person usage description |
| `allowed-tools` | No | None | Tools without permission |
| `model` | No | Session model | Model override (pin only with `context: fork`) |
| `effort` | No | Inherit | low/medium/high/xhigh/max effort override |
| `context` | No | None | `fork` for isolation (fresh subagent — NOT a conversation fork) |
| `agent` | No | `general-purpose` | Agent type (requires context: fork) |
| `background` | No | `true` | `false` blocks the invoking turn (requires context: fork, v2.1.218+) |
| `user-invocable` | No | `true` | Show in /menu |
| `disable-model-invocation` | No | `false` | Block programmatic invocation |
| `hooks` | No | None | Lifecycle hooks |

### Command Fields Summary

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `description` | No | - | Command description |
| `allowed-tools` | No | All | Tool restrictions |
| `argument-hint` | No | - | Expected parameters |
| `model` | No | Session model | Model override (pin only with `context: fork`) |
| `effort` | No | Inherit | low/medium/high/xhigh/max effort override |
| `context` | No | None | `fork` for isolation (fresh subagent — NOT a conversation fork) |
| `agent` | No | `general-purpose` | Agent type (requires context: fork) |
| `background` | No | `true` | `false` blocks the invoking turn (requires context: fork, v2.1.218+) |
| `disable-model-invocation` | No | `false` | Block programmatic invocation |
| `hooks` | No | None | Lifecycle hooks |

---

## Validation Checklist

**For Agents:**
- [ ] `name`: kebab-case, matches filename
- [ ] `description`: includes specialization + "Use PROACTIVELY" + triggers
- [ ] `model`: `sonnet` with `effort: medium` by default; `opus` + `medium`/`high` to step up; aliases (opus/fable/sonnet/haiku) not version numbers

**For Skills:**
- [ ] `name`: kebab-case, matches directory name
- [ ] `description`: third-person voice, explains when to use
- [ ] If using `agent` field, ensure `context: fork` is also set

**For Commands:**
- [ ] All fields optional (YAML frontmatter is metadata only)
- [ ] If using `agent` field, ensure `context: fork` is also set

**For All:**
- [ ] Valid YAML syntax (proper indentation, quoting)
- [ ] No duplicate fields
- [ ] Proper date formats (YYYY-MM-DD)

---

**Last Updated:** 2026-09-29
**Claude Code Version:** 2.1.284+
