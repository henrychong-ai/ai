# Agent vs Skill Decision Guide

**Complete decision matrix for choosing between agents and skills**

---

## Quick Decision Framework

**Use Agent** when you need:
- Autonomous delegation with "Use PROACTIVELY" pattern
- Complex autonomous decision-making
- Its own context window for long multi-step work
- Business context integration
- Continuous domain specialist operation

**Use Skill** when you need:
- Knowledge augmentation via semantic auto-triggering
- Bundled reusable resources (scripts, references, assets)
- Progressive disclosure (load as needed)
- Token-efficient resource loading
- Specialized knowledge packages

**Use Both** when you need:
- Autonomous operation + knowledge resources
- Complex domain requiring flexibility
- Both delegation capability and bundled assets

**Note:** Both agents and skills auto-trigger via semantic description matching. The key difference is agents add autonomous delegation capabilities.

---

## Detailed Comparison

### Agents

**Characteristics:**
- Location: `~/.claude/agents/*.md`
- Invocation: Automatic via triggers in description, or explicit via the Agent tool
- Format: YAML frontmatter (name, description, model) + markdown content
- Complexity: Complex autonomous workflows
- Integration: References project-instructions.md for business context
- Tools: inherits all unless `tools:` / `disallowedTools:` restrict them; leaf workers bar `Agent`/`Task` (no nested fan-out)

**Best For:**
- Domain specialists (for example a compliance, task-management, or TypeScript agent)
- Business-critical operations requiring context
- Multi-step workflows with progress tracking
- Operations requiring escalation criteria
- Proactive system monitoring and optimization

**Examples (illustrative names, not included in this repo as agents):**
- **compliance-officer**: Autonomous compliance review with business context
- **task-manager**: Proactive task management and optimization
- **typescript**: Automatic code review and TypeScript best practices
- **dependency-checker**: Continuous dependency scanning and vulnerability detection

### Skills

**Characteristics:**
- Location: `~/.claude/skills/*/SKILL.md`
- Invocation: Explicit via "use skill [name]" or auto-triggers
- Format: YAML frontmatter (name, description) + markdown + bundled resources
- Resources: scripts/, references/, assets/ subdirectories
- Loading: Progressive disclosure (metadata → SKILL.md → resources)
- Efficiency: Only load resources when Claude determines needed

**Best For:**
- Specialized knowledge with reusable components
- Operations requiring bundled scripts/templates
- Reference documentation loaded as needed
- Token-efficient progressive disclosure
- Explicit user control over invocation

**Examples (illustrative names; only instruction-creator is included in this repo):**
- **pdf**: PDF manipulation with scripts for rotation, merging
- **xlsx**: Spreadsheet operations with formula handling
- **travel**: Travel planning with traveller-preference references
- **instruction-creator**: Comprehensive instruction file creation with templates and tooling

### Hybrid Approach (Agent + Skill)

**Use Both When:**
- Complex domain benefits from both proactive and explicit invocation
- Want automatic monitoring + manual deep-dive capability
- Need business integration (agent) + reusable resources (skill)
- Desire flexibility in how capability is accessed

**Example: instruction-creator**
A single skill (`~/.claude/skills/instruction-creator/SKILL.md`) handles both:
  - Quick reference for YAML frontmatter and templates
  - Proactive architectural review and creation
  - System-wide instruction optimisation
  - Complex multi-file creation (can spin up subagents with the Agent tool for parallelised work)
  - Progressive disclosure to bundled reference materials

**Note:** A separate agent is unnecessary when the skill runs in main thread context with full tool access. The skill can delegate to subagents via the Agent tool for heavy parallel work.

**Key Principle:** Skills answer "what/how" questions; Agents execute "do this" requests.

---

## Decision Tree

```
Need instruction capability?
│
├─ Need autonomous delegation ("Use PROACTIVELY")?
│  ├─ YES → Agent (or Agent + Skill for bundled resources)
│  └─ NO → Continue
│
├─ Need bundled resources (scripts/references/assets)?
│  ├─ YES → Skill (or Agent + Skill if also need delegation)
│  └─ NO → Continue
│
├─ Need complex autonomous work in its own context window?
│  ├─ YES → Agent
│  └─ NO → Continue
│
├─ Need business context integration?
│  ├─ YES → Agent
│  └─ NO → Continue
│
├─ Need progressive disclosure for token efficiency?
│  ├─ YES → Skill
│  └─ NO → Continue
│
└─ Default: Start with Skill, upgrade to Agent if autonomous delegation needed
```

**Remember:** Both auto-trigger via semantic matching. Choose based on delegation needs, not triggering.

---

## Conversation Forks — a Third Delegation Shape

Beyond named agents and `context: fork` skills, the Agent tool can spawn a **conversation fork** (`subagent_type: "fork"`; user-typed `/subtask`): a background subagent inheriting the entire conversation, always on the session model (pins ignored), sharing the parent's prompt cache. Official heuristic: fork when a named subagent would need too much background to be useful, or to try several approaches in parallel from one starting point.

Forks are runtime-only — there is nothing to author on disk — so their place in this guide is as a decision alternative: before creating a new agent for context-heavy one-off delegation, consider whether a fork already covers it. Create a named agent when the work recurs, needs a cheaper/pinned model, or needs tool restriction as a safety property. Full mechanics: SKILL.md § "Forking — Two Distinct Mechanisms" + `cache-and-token-efficiency.md`.

---

## Common Scenarios

### Scenario 1: File Format Operations (PDF, XLSX, DOCX)
**Decision: Skill**
- Bundled scripts for deterministic operations
- Reference documentation for complex formats
- Explicit invocation when user needs specific format
- No need for proactive operation

### Scenario 2: Domain Compliance Review
**Decision: Agent**
- Proactive review when compliance-related code detected
- Business context integration critical
- Complex decision-making with escalation
- Own context window for long multi-step reviews

### Scenario 3: Travel Planning
**Decision: Skill**
- Bundled references for traveller preferences and constraints
- Explicit invocation when planning travel
- Progressive disclosure (only load preference references when needed)
- No need for continuous monitoring

### Scenario 4: Code Review System
**Decision: Agent + Skill**
- **Agent**: Proactive code review on commits, PRs
- **Skill**: Explicit invocation for deep-dive analysis
- Agent provides continuous monitoring
- Skill provides on-demand detailed review with patterns

### Scenario 5: Quick Commands (Search, Format, Transform)
**Decision: Neither - use Slash Command**
- Simple, targeted operations
- No complex decision-making
- No bundled resources needed
- Natural language instructions sufficient

---

## Migration Paths

**Skill → Agent:**
When skill usage shows need for proactive operation:
1. Create agent referencing skill for resources
2. Add YAML frontmatter with proactive triggers
3. Add the operating contract: inputs, approval boundary, report returned to the caller
4. Add business context integration
5. Keep skill for explicit invocation option

**Agent → Skill:**
When agent shows bundled resources would help:
1. Extract reusable resources to skill structure
2. Create scripts/, references/, assets/ as needed
3. Agent references skill for resources
4. Maintain agent for proactive operation

**Single → Hybrid (Agent + Skill):**
When both patterns provide value:
1. Keep agent for proactive operation
2. Create skill with complementary resources
3. Agent references skill in its implementation
4. Users get both automatic and explicit access

---

## Summary Table

| Feature | Agent | Skill | Both |
|---------|-------|-------|------|
| **Auto-Trigger (Semantic)** | ✅ | ✅ | ✅ |
| **Autonomous Delegation** | ✅ | ❌ | ✅ |
| **Explicit Invocation** | ✅ | ✅ | ✅ |
| **Bundled Resources** | ❌ | ✅ | ✅ |
| **Progressive Disclosure** | ❌ | ✅ | ✅ |
| **Business Context** | ✅ | ❌ | ✅ |
| **Token Efficiency** | ⚠️ | ✅ | ✅ |
| **Complexity** | High | Medium | Highest |
| **Maintenance** | Medium | Low | High |

**Key Distinction:**
- Both skills and agents auto-trigger via semantic description matching
- Agents add autonomous delegation via "Use PROACTIVELY" in description
- Commands require manual invocation (/command-name)
- Task tracking is not a differentiator: main-thread skills and commands can use the session's task tools (`TaskCreate`/`TaskGet`/`TaskList`/`TaskUpdate`; `TodoWrite` is disabled by default), and on current models those tools are off unless the user opts in (code.claude.com/docs/en/tools-reference, checked 2026-09-24)

---

## Cross-Platform Skill Compatibility

Skills can be shared and used across multiple Claude platforms:

| Platform | Format | Sharing Method | Supported |
|----------|--------|----------------|-----------|
| **Claude Code** | Directory with `SKILL.md` | Git-based, local directory | ✅ |
| **Claude Desktop** | ZIP file | Manual upload via Projects | ✅ |
| **claude.ai (Web)** | ZIP file | Manual upload via interface | ✅ |
| **Claude Mobile** | N/A | N/A | ❌ |
| **Claude API** | ZIP/String/ID | Programmatic via `custom_instructions` | ✅ |

### Platform-Specific Notes

**Claude Code:**
- Native skill support via `~/.claude/skills/*/SKILL.md` structure
- Full access to bundled resources (scripts/, references/, assets/)
- Auto-triggers via semantic description matching

**Claude Desktop:**
- Upload skills as ZIP files through Projects → Custom Instructions
- Skill content becomes part of project context
- Bundled resources included in ZIP

**claude.ai (Web):**
- Same ZIP upload mechanism as Desktop
- Available in conversation Custom Instructions
- Progressive disclosure works same as Claude Code

**Claude Mobile App:**
- Skills are NOT supported on mobile
- No documentation for skill upload or usage
- Use other platforms for skill-based workflows

**Claude API:**
- Skills can be provided via `custom_instructions` parameter
- Supports ZIP file (base64), string content, or skill ID
- Enables programmatic skill integration in applications

### Skill Packaging for Cross-Platform Use

When creating skills for cross-platform sharing:

1. **Structure**: Maintain standard directory structure
   ```
   skill-name/
   ├── SKILL.md (required)
   ├── scripts/
   ├── references/
   └── assets/
   ```

2. **Package**: Create ZIP file preserving directory structure
   ```bash
   cd ~/.claude/skills
   zip -r skill-name.zip skill-name/
   ```

3. **Share**: Upload ZIP to Desktop/Web, or use programmatically via API

**Note:** Agents are Claude Code-specific and cannot be uploaded to other platforms. For cross-platform portable instructions, skills are the recommended format.

---

**Last Updated:** 2026-09-24 (TodoWrite references replaced; task tracking dropped as a differentiator)
**Use Case:** Decision guidance for instruction file type selection
