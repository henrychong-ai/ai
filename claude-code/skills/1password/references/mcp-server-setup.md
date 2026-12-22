# MCP Server Setup with 1Password

## Why op run for MCP Servers

MCP servers require credentials at startup. Using `op run`:
- Secrets injected only when server starts
- Never written to disk
- Cleared when server process exits
- LLM never sees actual credential values
- No concurrent access issues (unlike Environments)

## Setup Methods

### Method 1: Direct op run (Recommended)

Simplest approach - configure op run directly in MCP config.

**Step 1: Create credentials file**
```bash
mkdir -p ~/.config/mcp-credentials

cat > ~/.config/mcp-credentials/kg.env << 'EOF'
NEO4J_URL=op://Personal/Neo4j/url
NEO4J_USERNAME=op://Personal/Neo4j/username
NEO4J_PASSWORD=op://Personal/Neo4j/password
OPENAI_API_KEY=op://Personal/OpenAI/api-key
EOF
```

**Step 2: Configure MCP server**

For Claude Code (`~/.claude.json`):
```json
{
  "mcpServers": {
    "kg": {
      "command": "op",
      "args": [
        "run",
        "--env-file=/Users/USERNAME/.config/mcp-credentials/kg.env",
        "--",
        "npx",
        "-y",
        "@henrychong-ai/mcp-neo4j-knowledge-graph"
      ]
    }
  }
}
```

### Method 2: Wrapper Script (For Multiple MCPs)

Better when managing many MCP servers with similar patterns.

**Step 1: Create wrapper script**
```bash
mkdir -p ~/.config/1password

cat > ~/.config/1password/op-mcp-wrapper << 'EOF'
#!/bin/bash
# Generic MCP wrapper with 1Password

# Check 1Password status
if ! op account get &>/dev/null; then
    echo "Error: 1Password not authenticated" >&2
    echo "Please unlock 1Password or run: op signin" >&2
    exit 1
fi

# First arg is the credentials file name (without .env)
CREDS_NAME="$1"
shift

ENV_FILE="$HOME/.config/mcp-credentials/${CREDS_NAME}.env"

if [ ! -f "$ENV_FILE" ]; then
    echo "Error: Credentials file not found: $ENV_FILE" >&2
    exit 1
fi

exec op run --env-file="$ENV_FILE" -- "$@"
EOF

chmod +x ~/.config/1password/op-mcp-wrapper
```

**Step 2: Configure MCP server**
```json
{
  "mcpServers": {
    "kg": {
      "command": "/Users/USERNAME/.config/1password/op-mcp-wrapper",
      "args": ["kg", "npx", "-y", "@henrychong-ai/mcp-neo4j-knowledge-graph"]
    },
    "github": {
      "command": "/Users/USERNAME/.config/1password/op-mcp-wrapper",
      "args": ["github", "npx", "@modelcontextprotocol/server-github"]
    }
  }
}
```

## Claude Code vs Claude Desktop

### Claude Code
- Can use relative commands (`op`, `npx`)
- Inherits shell PATH
- More flexible

### Claude Desktop
- Requires **full paths** to executables
- Runs in sandbox without PATH
- Must use: `/opt/homebrew/bin/op`, `/opt/homebrew/bin/npx`

**Find full paths:**
```bash
which op     # /opt/homebrew/bin/op
which npx    # /opt/homebrew/bin/npx
```

**Claude Desktop config:**
```json
{
  "mcpServers": {
    "kg": {
      "command": "/opt/homebrew/bin/op",
      "args": [
        "run",
        "--env-file=/Users/USERNAME/.config/mcp-credentials/kg.env",
        "--",
        "/opt/homebrew/bin/npx",
        "-y",
        "@henrychong-ai/mcp-neo4j-knowledge-graph"
      ]
    }
  }
}
```

## Credential File Organization

### Recommended Structure
```
~/.config/mcp-credentials/
├── kg.env            # Knowledge Graph (Neo4j) MCP
├── github.env        # GitHub MCP
├── linear.env        # Linear MCP
├── database.env      # Database MCP
└── ...
```

### Template for New MCP
```bash
# Create new credentials file
cat > ~/.config/mcp-credentials/NEW_SERVICE.env << 'EOF'
# NEW_SERVICE MCP credentials
# Reference: op://Vault/Item/field
SERVICE_API_KEY=op://Personal/NewService/api-key
SERVICE_SECRET=op://Personal/NewService/secret
EOF
```

## Locked Vault Behavior

### With Biometric Enabled (Recommended)

1. Claude Code starts MCP server
2. `op run` detects 1Password locked
3. **Touch ID prompt appears**
4. User authenticates
5. Secrets fetched, MCP starts

### Without Biometric / Fully Locked

1. Claude Code starts MCP server
2. `op run` fails immediately
3. Error: "unexpected response from 1Password app"
4. MCP server **does not start**
5. Tools unavailable in Claude

### Recovery After Unlock

**Important:** Claude Code does NOT auto-retry failed MCP servers.

**To recover:**
```bash
# Option 1: In Claude Code
/mcp reconnect kg

# Option 2: Restart Claude Code entirely
# Quit and reopen the application
```

## Startup Flow Diagram

```
Claude Code Launch
       │
       ▼
  Start MCP Server
       │
       ▼
  op run executes
       │
       ├── 1Password Unlocked ────────▶ ✅ Secrets fetched
       │                                       │
       │                                       ▼
       │                                 MCP Server Starts
       │
       ├── Biometric Available ───────▶ 🔐 Touch ID Prompt
       │                                       │
       │                               ┌───────┴───────┐
       │                               ▼               ▼
       │                          User Approves   User Cancels
       │                               │               │
       │                               ▼               ▼
       │                          ✅ MCP Starts   ❌ MCP Fails
       │
       └── 1Password Locked ──────────▶ ❌ Error
                                              │
                                              ▼
                                        MCP Unavailable
                                        (manual restart needed)
```

## Multiple Accounts

If you have multiple 1Password accounts:

```bash
# List accounts
op account list

# Specify account in secret reference
op://account.1password.com/Personal/Item/field
op://company.1password.com/Work/Item/field
```

## Troubleshooting MCP + 1Password

### MCP Server Won't Start

1. **Check 1Password unlocked:**
   ```bash
   op vault list  # Should list vaults without error
   ```

2. **Verify credentials file exists:**
   ```bash
   cat ~/.config/mcp-credentials/kg.env
   ```

3. **Test op run manually:**
   ```bash
   op run --env-file=~/.config/mcp-credentials/kg.env -- sh -c \
     'for v in NEO4J_URL NEO4J_USERNAME NEO4J_PASSWORD OPENAI_API_KEY; do [ -n "$(printenv "$v")" ] && echo "$v set" || echo "$v MISSING"; done'
   ```
   This reports whether each variable resolved, never its value. Do not print `env` or `printenv` output instead: that shows the secrets unless 1Password's output masking catches every one.

4. **Check MCP server logs:**
   ```bash
   # In Claude Code, check for errors in output
   ```

### Touch ID Not Prompting

1. Check CLI integration enabled:
   - 1Password → Settings → Developer → "Integrate with 1Password CLI"

2. Check Touch ID enabled:
   - 1Password → Settings → Security → Touch ID

3. Check background permissions:
   - System Settings → Login Items → Allow 1Password in background

### "Item not found" Error

1. Verify item exists:
   ```bash
   op item get "Neo4j" --vault="Personal"
   ```

2. Check field name:
   ```bash
   op item get "Neo4j" --vault="Personal" --format=json | jq '.fields[].label'
   ```

3. Correct the reference in .env file

## Security Best Practices

1. **Credentials file permissions:**
   ```bash
   chmod 600 ~/.config/mcp-credentials/*.env
   ```

2. **Directory permissions:**
   ```bash
   chmod 700 ~/.config/mcp-credentials
   ```

3. **Never commit credentials directory**

4. **Use separate vaults** for different sensitivity levels

5. **Enable activity logging** for audit trail
