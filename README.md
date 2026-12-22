# AI Resources

A collection of Claude Code extensions (agents, skills, commands, plugins) and Gemini Custom Gems.

## Installation

Copy the items you need to your Claude Code configuration. The statusline has its own install script:

```bash
# Copy a skill
cp -r claude-code/skills/typescript ~/.claude/skills/

# Copy an agent
cp claude-code/agents/file-converter.md ~/.claude/agents/

# Copy a command
cp claude-code/commands/push.md ~/.claude/commands/

# Install the statusline (macOS; backs up and merges ~/.claude/settings.json)
claude-code/plugins/statusline/scripts/install.sh
```

Or point Claude Code at this repo and ask it to install what you need.

## Contents

### Agents

Autonomous domain specialists that handle complex, multi-step tasks. Copy to `~/.claude/agents/`.

| Agent | Description |
|-------|-------------|
| [codex-relay](claude-code/agents/codex-relay.md) | Mechanical relay to the OpenAI Codex plugin — one companion-CLI call, response returned verbatim |
| [fable-worker](claude-code/agents/fable-worker.md) | Escalation-only worker pinned to the latest Fable at `high` — a problem Opus has already failed, advice on a consequential design decision, adversarial review of a high-stakes change, or re-framing a stuck loop. One spawn per escalation; read-only unless briefed to fix. Needs Fable access on the account (otherwise re-dispatch with the per-call model `opus`) |
| [file-converter](claude-code/agents/file-converter.md) | Intelligent file format conversion with auto-detection and validation |
| [haiku-worker](claude-code/agents/haiku-worker.md) | Lowest-cost, fastest worker pinned to the latest Haiku at `high`, with a lean context (no CLAUDE.md, skills, or MCP tools) — quick, narrowly scoped, checkable tasks (classification, extraction, summarising a given file, lookups, running one command) kept under 100,000 prompt tokens, because Haiku's price steps up five-fold above that. Haiku 5.5 needs Claude Code v2.1.293 or later on the Anthropic API |
| [media-downloader](claude-code/agents/media-downloader.md) | Download videos/audio from web URLs using yt-dlp |
| [opus-worker](claude-code/agents/opus-worker.md) | General delegated worker pinned to the latest Opus at `medium` — implementation, codebase work, research, and analysis that need judgement; use instead of `general-purpose`, which inherits the session's model and effort |
| [opus-worker-high](claude-code/agents/opus-worker-high.md) | High-effort worker pinned to the latest Opus at `high` — state and concurrency, live-data migrations and backfills, security-sensitive code, and fixes after a failed review round |
| [sonnet-worker](claude-code/agents/sonnet-worker.md) | Lower-cost delegated worker pinned to the latest Sonnet at `medium` — well-specified, checkable volume work (mechanical edits, non-destructive batch operations, conversions, doc updates) |

The five worker agents (`haiku-worker`, `sonnet-worker`, `opus-worker`, `opus-worker-high`, `fable-worker`) are a set of leaf workers for a main session to delegate to: their descriptions route between each other, each pins a model family alias and an effort level so a spawn never inherits the session's, and none can spawn further subagents. None of them pushes, deploys, publishes or sends, even if its brief says to: they prepare the step and report it. `sonnet-worker`, `opus-worker`, `opus-worker-high`, and `fable-worker` belong together; `haiku-worker` is optional and the others do not route down to it. On Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or Claude Platform on AWS the aliases resolve to each provider's own target; see the `instruction-creator` skill's `references/model-compatibility-index.md`.

### Skills

Bundled knowledge packages with reference materials. Copy entire folder to `~/.claude/skills/`.

| Skill | Description |
|-------|-------------|
| [1password](claude-code/skills/1password/) | 1Password CLI, secrets management, op run setup |
| [codex](claude-code/skills/codex/) | Route work to OpenAI Astra 6.2 / Sol 6.2 / Luna through the official Codex plugin — second opinions and code review (requires the Codex plugin and the `codex-relay` agent) |
| [ffmpeg](claude-code/skills/ffmpeg/) | Video/audio processing with ffmpeg |
| [gemini-gem-creator](claude-code/skills/gemini-gem-creator/) | Create and convert Gemini Custom Gems |
| [images](claude-code/skills/images/) | Image processing and manipulation |
| [instruction-creator](claude-code/skills/instruction-creator/) | Create Claude instruction files (agents, skills, commands, MCP servers) and package skills for Claude Desktop upload (skill zips, linked Desktop Projects, sanitization, fork subagents, cross-platform conversion) |
| [kg](claude-code/skills/kg/) | Neo4j knowledge graph via the [@henrychong-ai/mcp-neo4j-knowledge-graph](https://www.npmjs.com/package/@henrychong-ai/mcp-neo4j-knowledge-graph) MCP server — setup, search strategy, deduplicated writes, session capture, and read-only Cypher diagnostics |
| [lint](claude-code/skills/lint/) | Linting and formatting across ecosystems — TypeScript/JavaScript (Oxlint + Biome, residual ESLint), Python (Ruff), Go (golangci-lint v2), .NET (Roslyn), Solidity — with gitleaks pre-commit secret scanning and copy-ready templates |
| [typescript](claude-code/skills/typescript/) | TypeScript development — strict type patterns, Vitest testing, Hono/tRPC/`@hono/zod-openapi` single-source APIs, Cloudflare Workers, NestJS core, Astro content sites, and Node.js/TypeScript/React/Next.js version upgrade protocols |

### Plugins

Reusable configuration packages. See each package's README to install.

| Plugin | Description |
|--------|-------------|
| [statusline](claude-code/plugins/statusline/) | Real-time statusline with cost tracking, context usage, and OAuth utilization metrics |

### Commands

Custom slash commands for common workflows. Copy to `~/.claude/commands/`.

| Command | Description |
|---------|-------------|
| [/push](claude-code/commands/push.md) | Git commit and push with validation, generated commit messages, and an approval step |

### Gemini Custom Gems

Ready-to-use [Gemini Custom Gems](https://gemini.google.com/). Copy the instructions into Gemini's gem builder.

| Gem | Description |
|-----|-------------|
| [Dossier](gemini-gems/dossier/) | OSINT intelligence dossier generator with 7-pass search methodology, confidence ratings, and structured templates for individuals and companies. Best with Deep Research mode. |
| [Gemini Gem Creator](gemini-gems/gemini-gem-creator.md) | Build, optimise, and validate custom Gemini gems using the 4-component framework (Persona/Task/Context/Format) with canvas-based building and the 5-test quality framework. |

## Directory Structure

```
ai/
├── .githooks/            # Checks for secrets and private details (see Contributing)
├── claude-code/
│   ├── agents/           # Autonomous domain specialists
│   ├── commands/         # Custom slash commands
│   ├── plugins/          # Reusable configuration packages
│   │   └── statusline/   # Cost, context, and utilization metrics
│   └── skills/           # Bundled knowledge packages
├── gemini-gems/
│   ├── dossier/          # OSINT intelligence dossier generator
│   │   ├── dossier.md
│   │   └── attachments/  # Knowledge base files (.txt)
│   └── gemini-gem-creator.md   # Gem creation methodology (build / convert / optimise gems)
└── scripts/              # The private-detail check the hooks run
```

## Usage

### Using Skills

Skills are invoked with `/skill-name` or automatically triggered based on context:

```
/typescript   # Invoke TypeScript skill
/lint         # Invoke lint skill
```

### Using Agents

Agents are invoked via the Agent tool or auto-triggered based on their description:

```
Use the file-converter agent to convert document.pdf to markdown
```

### Using Commands

Commands are invoked with `/command-name`:

```
/push
```

### Using Gemini Gems

Each gem is one markdown file with instructions between its first `---BEGIN GEM INSTRUCTIONS---` and last `---END GEM INSTRUCTIONS---` markers. Copy that block into Gemini's gem builder, upload any attachments to the knowledge base, and you're ready to go.

## Requirements

- **Claude Code**: a recent v2.1 release (`haiku-worker` needs v2.1.293 or later; the statusline needs v2.1.80 or later)
- **macOS** recommended (some features use macOS-specific tools)

## Contributing

1. Fork this repository and create a feature branch.
2. Turn on the checks below.
3. Remove anything personal or sensitive, and use invented names in examples.
4. Submit a pull request.

Commits here are checked for secrets and private details before they leave your machine. Turn the checks on once per clone (needs [gitleaks](https://github.com/gitleaks/gitleaks) and Python 3.10 or later):

```bash
git config core.hooksPath .githooks
```

To block your own private words too, keep them in a file outside the repository, one regular expression per line:

```bash
git config --add publiccheck.terms ~/path/to/private-words.txt
```

`scripts/check_public_content.py` describes the file format.

## License

MIT License - see individual files for specific attributions.

**Third-party code:** `claude-code/skills/instruction-creator/scripts/init_skill.py`, `package_skill.py` and `quick_validate.py` contain portions derived from Anthropic's [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator), licensed under the Apache License 2.0 (copy in `claude-code/skills/instruction-creator/scripts/LICENSE-APACHE-2.0.txt`).

`claude-code/skills/typescript/references/coding-standards/style-guide.md` and `type-patterns.md` draw on [mkosir/typescript-style-guide](https://github.com/mkosir/typescript-style-guide), MIT License, Copyright (c) 2022 mkosir.

## Related

- [Claude Code Documentation](https://code.claude.com/docs)
- [MCP (Model Context Protocol)](https://modelcontextprotocol.io/)
- [@henrychong-ai/mcp-neo4j-knowledge-graph](https://www.npmjs.com/package/@henrychong-ai/mcp-neo4j-knowledge-graph)
