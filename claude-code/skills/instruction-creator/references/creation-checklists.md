# Instruction Creation Checklists & Frameworks

Comprehensive checklists for file type selection, integration requirements, model selection, skill directory behaviour mapping, and sanitisation.

**Updated:** 2026-12-22 (Model × Effort section: Opus 5.6, Sonnet 5.6, five-rung ladder). 2026-11-10 (Model × Effort section: Fable 5.2 prices and rung 4, sessions start on Opus 5.5, Opus `xhigh` no longer the oversight rung). 2026-10-08 (Model × Effort section: Haiku 5.5 as the low-cost tier below the ladder). 2026-09-29 (Model × Effort section: Sonnet 5.5, routing ladder, `sonnet` + `effort: medium` recommended default). 2026-09-24b (agent MUST list: contract + leaf-worker spawn bar replace TodoWrite). 2026-09-24 (Model × Effort section: Opus 5.5, harness vs recommended default, built-in agent models)

---

## File Type Selection Matrix

Detailed guidance for choosing where content belongs. Each entry shows what SHOULD and SHOULD NOT go in that file type.

### Global CLAUDE.md (`~/.claude/CLAUDE.md`)
- **DO**: Cross-session technical preferences, universal tool policies, MCP token limit strategies, agent creation standards, directory structures
- **DON'T**: Business-specific context, domain expertise, identity/philosophy (belongs in master instruction file)

### Directory Instructions (`./AGENTS.md` + `./CLAUDE.md` shim)
- **DO**: Put project architecture, conventions, workflows, and commands in `AGENTS.md`, harness-neutral; make `CLAUDE.md` a first-line `@AGENTS.md` import with only Claude-only addenda below; align any existing `CLAUDE.md` you touch (`agents-md-and-claude-md-guide.md`)
- **DON'T**: Prose pointers or symlinks between the two files, substantive content in both, reliance on Claude Code's native `AGENTS.md` fallback alone

### Rules (`~/.claude/rules/**/*.md`)
- **DO**: Small cross-cutting config, environment credentials, language conventions, tool-specific patterns
- **DON'T**: Large documentation (use skill references), core identity (use CLAUDE.md)

### Project Instructions (`project-instructions.md`)
- **DO**: Business-specific context, strategic priorities, company goals, revenue optimisation, platform adaptation, escalation criteria
- **DON'T**: Technical tool usage (reference global CLAUDE.md), universal identity principles

### Project Index (`project-index.md`)
- **DO**: Business intelligence routing, quick decision matrices, token-efficient access patterns, smart document routing
- **DON'T**: Comprehensive business context (belongs in project instructions), detailed technical procedures

### Agent (`~/.claude/agents/*.md`)
- **DO**: Autonomous domain specialists, specialised expertise with tool access, complex multi-step operations, proactive operation with escalation criteria
- **DON'T**: Simple command workflows (use commands), universal technical capabilities (reference CLAUDE.md)

### Skill (`~/.claude/skills/*/SKILL.md`)
- **DO**: Bundled knowledge packages with reusable resources, progressive disclosure, explicit invocation, bundled scripts/references/assets, token-efficient resource loading
- **DON'T**: Content that should auto-load every session (use rules/CLAUDE.md)

### Command (`~/.claude/commands/*.md`)
- **DO**: Clear natural language instructions, specific tool usage guidance, workflow descriptions, user experience specifications, error handling descriptions
- **DON'T**: Complex autonomous decision-making (use agents), executable code (commands are instruction prompts)

---

## Integration Requirements

### All Agents MUST:
- [ ] Reference appropriate project-instructions.md for business context
- [ ] State the operating contract: inputs, approval boundary (including what the brief cannot authorise), and the report returned to the caller
- [ ] Leaf workers: bar `Agent`/`Task` via `disallowedTools`, or list an explicit `tools:` allowlist
- [ ] Specify MCP token limit strategies
- [ ] Define escalation criteria for human review

### All Skills MUST:
- [ ] Include YAML frontmatter with `name` and `description` (required fields)
- [ ] Use third-person voice in description ("This skill should be used when...")
- [ ] Use imperative/infinitive writing style in instructions
- [ ] Keep SKILL.md body under 5k tokens for efficiency
- [ ] Organise bundled resources properly (references/, scripts/, templates/, assets/)
- [ ] Create references/ by default; other subdirs only when needed (YAGNI)
- [ ] Include specific trigger terms in description for activation
- [ ] If using `agent` field, ensure `context: fork` is also set
- [ ] No skill version numbers in SKILL.md (body or frontmatter `metadata.version`) — skills are versioned via git, not embedded strings. Tool/library versions referenced in content are fine.
- [ ] **Have a non-empty body** (the instructions/router loaded on invocation). **NEVER regenerate a SKILL.md from frontmatter alone** — editing a frontmatter field (e.g. token-optimising `description`) must preserve the body. Verify the body-line-count survives any edit; `scripts/quick_validate.py` FAILS on an empty body. Full rule + safe bulk-edit protocol: `references/skill-edit-safety.md`.

### All Skills SHOULD:
- [ ] Test with 3 scenarios: normal, edge cases, out-of-scope
- [ ] Use progressive disclosure (load resources only when needed)
- [ ] Avoid duplicating info between SKILL.md and references/
- [ ] Include concrete examples and usage patterns
- [ ] Use `context: fork` for verbose/complex operations
- [ ] Consider `user-invocable: false` for utility skills that should auto-trigger only

### All Skills MAY:
- [ ] Include `allowed-tools` to specify tools that don't require permission
- [ ] Include `model` to override the model when skill is active
- [ ] Include `context: fork` with `agent` for isolated execution
- [ ] Include `hooks` for lifecycle validation
- [ ] Include `disable-model-invocation: true` to prevent programmatic calls

### All Commands MUST:
- [ ] Provide clear, unambiguous natural language instructions
- [ ] Specify exact tool usage patterns and documentation loading requirements
- [ ] Define user experience expectations and behavioural specifications
- [ ] Include error handling descriptions and fallback strategies
- [ ] Define success criteria and output format requirements

### All Commands MAY:
- [ ] Include YAML frontmatter for organisational metadata
- [ ] Specify tool restrictions via `allowed-tools` field
- [ ] Include argument hints and enhanced UX specifications
- [ ] Include `context: fork` with `agent` for isolated execution
- [ ] Include `hooks` for lifecycle validation
- [ ] Include `model` to override the model for command execution

---

## Model × Effort Selection Analysis Framework

Model and effort are **one joint decision**, not two — effort labels are model-relative and do not map from 5.5 to 5.6, so retest pins on every upgrade. **Recommended default:** `model: sonnet` + `effort: medium` on agents and `context: fork` skills (rung 1 of the routing ladder in `model-compatibility-index.md`); step up to `model: opus` at `low` or `medium` rather than raising Sonnet to `high`; no `model` or `effort` on main-thread skills and commands. The **harness default** when `model` is omitted is the main conversation's model (subagents) or the session model (skills), not a fixed tier.

### 5-Point Analysis
For each new agent/skill, evaluate:
1. **Complexity Level**: Simple patterns vs multi-step reasoning
2. **Decision-Making Needs**: Rule-based vs judgment-based
3. **Context Requirements**: Small focused tasks vs large context analysis
4. **Performance Needs**: Speed-critical vs quality-critical (Fable's first token can take ~a minute (measured on 5.1; 5.2 output is up to 30% faster) — capability and latency trade off explicitly)
5. **Cost Considerations**: Usage frequency and budget (input/output per MTok, then cache reads: Sonnet 5.6 $2/$10, $0.10; Opus 5.6 $4/$20, $0.20; Fable 5.2 $8/$40, $0.20; Haiku 5.5 $0.10/$0.50, $0.01 for prompts up to 100,000 tokens and five times that above. Measure cost per task on your own work, not per token)

### Model Capabilities
| Model | Strengths | Use When |
|-------|-----------|----------|
| `fable` | Frontier reasoning, leading large agent teams, days of unattended work | Fable 5.2 (CC 2.1.321+) at `high`: rung 5, only after `opus` at `xhigh` falls short, or as the lead of a large agent team with pinned Opus workers. 2× Opus per token; slow first token. Set the level: Claude Code starts it at `medium` |
| `opus` | Opus 5.6 (CC 2.1.354+): complex reasoning, nuanced judgement, code that ships, review, visual and drawing work, long-context codebase work | The session default at `medium`. `low` for quickly checked work; `high` for in-depth work, shipping code, and review; `xhigh` for a problem `high` did not solve and long autonomous runs. Go straight to Opus for destructive batch steps, agents that read untrusted content and can act, and unattended broad-permission workers |
| `sonnet` | Sonnet 5.6 (CC 2.1.354+): well-scoped everyday coding, terminal work, bug fixes, documents, agentic tool use | **The recommended default at `medium` for authored agents, forked skills, and well-scoped work** (`low` when cost leads); when quality falls short, step the model up rather than the effort. No destructive batch operations |
| `haiku` | Haiku 5.5 (Anthropic API, CC 2.1.293+; Haiku 4.5 on other providers): the lowest latency and price, five effort levels, 1M context; narrowly scoped, checkable, high-volume work | **Below the routing ladder at `medium`**: classification, routing, extraction, summarisation, compaction, lookups, bounded read sweeps, and subagent work of that shape; `high` for checked knowledge work. Keep coding, open-ended judgement, uncheckable factual answers, and unattended broad-permission work on `sonnet` or `opus`; bound each request under 100,000 prompt tokens |

### Joint Model × Effort Routing
| Dominant constraint | Pick |
|---|---|
| Capability ceiling, latency-tolerant | Opus 5.6 at `xhigh`, then Fable 5.2 at `high`; `max` only on an explicit request |
| Latency-sensitive / interactive | `sonnet` or `opus` at `low` where a person reads every response; `haiku` (rated "Fastest") for narrowly scoped, checkable tasks; Fable is slow to first token at any effort |
| Routine high-volume | The routing ladder in `model-compatibility-index.md`: `sonnet` at `medium` by default, `haiku` at `medium` below it for narrowly scoped, checkable work (`high` for checked knowledge work); step up to `opus` at `medium`, `high`, then `xhigh` when quality falls short; leading a large agent team → Fable 5.2 at `high` |
| **Cache safety (mid-session)** | Pins are cache-safe only in subagent contexts — the CC cache is keyed by model and, on most models, effort, so a main-thread skill/command pin double cache-busts the session (an effort-only change keeps the cache on Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5, and Fable 5.1 and later, with route exceptions; a model change never does). Agents: safe by construction. Pinned skills/commands: MUST set `context: fork`. Detail: `cache-and-token-efficiency.md` |

### Model Priority Order (highest to lowest)
1. **Per-invocation `model` parameter** (Agent tool) - explicit override at invocation
2. **Agent YAML `model` field** - default in file (`inherit` selects the main conversation's model)
3. **`CLAUDE_CODE_SUBAGENT_MODEL`** - operator-set default, when present
4. **Main conversation's model** - harness default when nothing else applies

### Built-in Agent Models (verified 2026-09-24 against code.claude.com/docs/en/sub-agents)
| Agent | Model | Note |
|-------|-------|------|
| Explore | Inherits main model, capped at Opus on the Claude API | Haiku before v2.1.198; define a user/project `Explore` with `model: haiku` to keep it cheap |
| Plan | Inherits main model | Read-only research in plan mode |
| general-purpose | `CLAUDE_CODE_SUBAGENT_MODEL` if set, else main model | Full tool set |
| claude | No model of its own; follows the subagent model order | Catch-all |
| statusline-setup | Sonnet | `/statusline` |
| claude-code-guide | Haiku | Claude Code feature questions |

Explore, Plan, and general-purpose inherit the main model (general-purpose only when `CLAUDE_CODE_SUBAGENT_MODEL` is unset), so under a Sonnet session they run on Sonnet.

Built-in definitions are not editable. To pin a built-in's model or effort, define a user or project agent of the same name, which overrides it (documented for Explore).

### Best Practices
- Use aliases (`opus`, `fable`, `sonnet`, `haiku`) not version numbers; `sonnet` + `effort: medium` is the recommended default for authored agents; `opus` is the step-up; `haiku` + `effort: medium` is the low-cost tier below the ladder
- Aliases track each provider's target for the family, not always the latest model: `haiku` is Haiku 5.5 only on the Anthropic API, and `sonnet`/`opus` are 5.6 only from Claude Code 2.1.354 (provider caveats in `model-compatibility-index.md`)
- Document model selection rationale in design notes
- Record the effort decision with every model pin (joint decision — see routing table above)
- Note: If agent specifies `model: opus`/`model: fable` but the user lacks access to that tier, behaviour may be inconsistent

---

## Skill Directory Behavioural Mapping

Each bundled resource directory maps to a distinct Claude behaviour:

| Directory | Behaviour | Claude Action |
|-----------|----------|---------------|
| `references/` | READ | Load into context for knowledge |
| `scripts/` | EXECUTE | Run code directly |
| `templates/` | TRANSFORM | Substitute variables, then output |
| `assets/` | USE AS-IS | Copy/reference without modification |

**Default subdirectory policy:**
- `references/` - Always created by default (most skills need documentation)
- `scripts/`, `templates/`, `assets/` - Created incrementally only when needed (YAGNI)

---

## Sanitisation System

For transforming personal/proprietary instruction files into team-ready versions.

### Sanitisation Taxonomy

**Personal Identity Elements (Remove/Transform):**
- Personal names and pronouns
- Amplified personal messaging
- Identity-specific success metrics
- Personal communication styles

**Proprietary Methodology (Strip):**
- Named personal productivity frameworks
- Personal philosophical frameworks
- Personal optimisation protocols
- Proprietary decision-making frameworks

(For concrete before/after string-substitution examples, see the Pattern Library below — those illustrate the conversion mechanics with sample phrasings.)

**Path and System (Generalise/Remove):**
- Personal directory paths → Generic examples or removal
- Local system configurations
- Cloud drive paths and proprietary storage
- Identity-specific trigger words

**Communication Style (Normalise):**
- Remove amplified enthusiasm
- Replace inspirational messaging with professional standards
- Convert personal metrics to generic business criteria
- Standardise to universal team applicability

### Sanitisation Process (4 Phases)

**Phase 1: Pre-Sanitisation Analysis**
1. Extract core technical functionality and business value
2. Catalogue all personal references, paths, and methodologies
3. Document technical capabilities that must be preserved
4. Note architectural references that need updating

**Phase 2: Content Transformation**
1. Remove personal references and amplified messaging
2. Replace proprietary frameworks with standard business practices
3. Convert personal paths to generic examples
4. Standardise tone for team use

**Phase 3: Technical Preservation**
1. Validate all technical capabilities remain intact
2. Confirm architectural compliance and reference integrity
3. Test operational protocols and tool usage patterns
4. Preserve token efficiency and execution standards

**Phase 4: Team Distribution Preparation**
1. Apply consistent business-focused messaging
2. Ensure universal applicability across team members
3. Verify all necessary operational guidance included
4. Final review for team-ready presentation

### Pattern Library

```
# Identity
"[personal] ecosystem" → "Claude instruction ecosystem"
"You are an expert [role]" → "You are an expert instruction architect"

# Paths
"/Users/username/..." → [Remove or convert to generic example]
"docs: {my notes directory}" → "docs: {project documentation directory}"

# Methodology
"Custom auto-activation sequence" → "Professional auto-activation sequence"
"Personal goal alignment" → "Project goal alignment"
"Strategic objective alignment" → "Business objective alignment"

# Communication
"Let's crush this!" → "Proceed as follows"
"world-class results" → "results that meet the acceptance criteria"
```

### Sanitisation QA Checklist
- [ ] All personal references removed or generalised
- [ ] Proprietary methodologies stripped or replaced
- [ ] Professional communication tone throughout
- [ ] Core technical functionality preserved
- [ ] Business applicability confirmed
- [ ] Team distribution readiness verified
