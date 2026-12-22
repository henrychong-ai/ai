# Removal Protocols

Systematic protocols for removing Claude Code-specific elements when converting to Gemini gems.

## CC Syntax Removal

### YAML Frontmatter
**Remove completely:**
```yaml
---
name: skill-name
description: ...
model: opus
allowed-tools: Read, Grep, Glob
user-invocable: true
---
```

**No equivalent in Gemini.** The gem description field handles basic identification.

---

### Tool References

**Remove all tool references:**

| CC Tool | Action |
|---------|--------|
| `Read` | Remove - describe information gathering instead |
| `Write` | Remove - describe content creation instead |
| `Edit` | Remove - describe modification instead |
| `Grep` | Remove - describe search intent |
| `Glob` | Remove - describe file discovery intent |
| `Bash` | Remove - describe actions conceptually |
| `WebSearch` | Remove - describe research needs |
| `WebFetch` | Remove - describe URL analysis needs |
| `Task` | Remove - describe delegation approach |
| `TodoWrite` | Remove - describe task tracking approach |

**Example transformation:**
```
# Before (CC)
Use Read tool to examine configuration files, then Grep for error patterns.

# After (Gem)
Examine configuration files to identify error patterns and system settings.
```

---

### MCP References

**Remove all MCP tool patterns:**

| MCP Pattern | Action |
|-------------|--------|
| `mcp__<memory-server>__*` | Remove knowledge graph / memory operations |
| `mcp__<reasoning-server>__*` | Remove structured-reasoning references |
| `mcp__<search-server>__*` | Remove web-research integrations |
| `mcp__<internal-service>__*` | Remove internal service integrations (routers, databases, ticketing) |
| Any other `mcp__<server>__<tool>` | Remove; describe the intent instead |

**Example:**
```
# Before (CC)
Use mcp__memory__search_nodes to find related entities, then mcp__reasoning__think for analysis.

# After (Gem)
Search for related information and apply systematic analysis to understand connections.
```

---

### File Path References

**Remove all path patterns:**

| Path Pattern | Action |
|--------------|--------|
| `/home/<user>/...`, other absolute paths | Remove absolute paths |
| `~/.claude/...` | Remove Claude Code paths |
| `~/[vault]/...` | Remove knowledge vault references |
| `~/[app]/...` | Remove app-specific paths |
| `./relative/path` | Remove relative paths |

**Transform to conceptual descriptions:**
```
# Before (CC)
Reference ~/[vault]/_reference/regulations/data-protection-guidelines.md for regulatory context.

# After (Gem)
Reference the applicable data protection guidelines for compliance context.
```

---

### Agent/Skill Cross-References

**Remove all cross-references:**

| Pattern | Action |
|---------|--------|
| `use skill [name]` | Remove or inline functionality |
| `/command-name` | Remove slash command references |
| `{agent-name} agent` | Remove agent delegation |
| `subagent_type=X` | Remove subagent patterns |

**Transform to self-contained instructions:**
```
# Before (CC)
For compliance analysis, use the compliance-review skill with /compliance-review command.

# After (Gem)
For compliance analysis, apply a regulatory assessment framework covering the licensing, AML/KYC, and data protection requirements that apply to the organisation.
```

---

## Individual Content Sanitization

### Personal Information

**Remove all personal identifiers:**

| Element | Action |
|---------|--------|
| `[personal-name]`, `[username]` | Remove or replace with role-based reference |
| Personal email addresses | Remove completely |
| Personal phone numbers | Remove completely |
| Home addresses | Remove completely |
| Personal account IDs | Remove completely |

**Example:**
```
# Before
Contact [personal-name] at [user@company.com] for approval.

# After
Escalate to appropriate approver for sign-off.
```

---

### Custom Productivity Frameworks

**Remove all personal framework references:**

| Element | Action |
|---------|--------|
| Custom system names | Remove system references |
| Personal methodology terms | Remove or generalize |
| Framework-specific jargon | Convert to plain language |
| Personal workflow triggers | Remove completely |
| Life area categorizations | Remove personal framework |

**Retain universal concepts, remove personal framework:**
```
# Before (CC)
Apply [custom-framework] for productivity optimization.

# After (Gem)
Focus on raising quality standards while eliminating inefficiencies.
```

---

### Knowledge Graph Entities

**Remove all knowledge-graph or memory entity references:**

| Pattern | Action |
|---------|--------|
| Entity names in backticks | Remove or convert to descriptions |
| Knowledge-graph domain prefixes | Remove |
| Entity type references | Convert to plain descriptions |

**Example:**
```
# Before
Reference `Acme-Payments-Platform` entity for company context and `Payments-Regulations` for compliance.

# After
Reference the organisation's payments platform operations and applicable payments regulatory requirements.
```

---

### Session-Specific Context

**Remove all session artifacts:**

| Element | Action |
|---------|--------|
| Conversation references | Remove |
| "Earlier we discussed..." | Remove |
| Session IDs | Remove |
| Temporary states | Remove |
| User-specific preferences | Generalize |

---

## Business Context Preservation

### What to Keep

**Preserve company-relevant content** (context the whole team shares, not one person's setup):

| Element | Preserve |
|---------|----------|
| Organisation operations and positioning | ✅ Keep |
| Service lines, products, and audiences | ✅ Keep |
| Regulatory frameworks named in the source | ✅ Keep |
| Industry terminology | ✅ Keep |
| Domain expertise | ✅ Keep |
| Business processes | ✅ Keep (generalized) |

---

### Transformation Examples

**Company Context:**
```
# Before (CC with personal refs)
[Personal-name]'s [Company] operates under [Regulator] license. Check ~/[vault]/_reference/[company]/ for details.

# After (Gem)
[Company] operates under [Regulator] license, providing [services description].
```

**Team Member Context:**
```
# Before (CC)
Use the [company] skill for [service]. Reference [team-member]'s expertise.

# After (Gem)
Apply [service] expertise for [domain] across [jurisdictions].
```

**Regulatory Context:**
```
# Before (CC)
Use compliance-review skill with mcp__memory__search_nodes("regulator") for regulatory lookup.

# After (Gem)
Reference the regulatory requirements for each market the organisation operates in, including licensing, AML/KYC, and reporting obligations.
```

---

## Removal Checklist

Before finalizing any converted gem:

### CC Syntax
- [ ] YAML frontmatter removed
- [ ] All tool references removed (Read, Write, Edit, Grep, Glob, Bash, etc.)
- [ ] All MCP references removed (any `mcp__<server>__<tool>` pattern)
- [ ] All file paths removed (absolute user-home paths, ~/.claude/, ~/[vault]/, etc.)
- [ ] All agent/skill cross-references removed
- [ ] All TodoWrite patterns removed

### Personal Content
- [ ] Personal names removed (e.g., [personal-name], [username])
- [ ] Custom framework references removed (personal productivity systems)
- [ ] Personal knowledge-graph or memory entity references removed
- [ ] Session-specific context removed
- [ ] Personal email/phone/addresses removed

### Business Context
- [ ] Organisation context preserved (if relevant)
- [ ] Service-line and audience context preserved (if relevant)
- [ ] Regulatory frameworks from the source preserved
- [ ] Industry terminology intact
- [ ] Domain expertise maintained

### Quality Check
- [ ] Instructions make sense without CC tools
- [ ] No orphaned references to removed elements
- [ ] Self-contained and standalone
- [ ] Ready for team distribution
