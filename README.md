# OpenClaw Second Brain Template

A template for building an AI-powered personal knowledge base using **OpenClaw** + **Obsidian** + **Claude Code**.

## What This Does

- **Archive Agent**: A Discord-connected OpenClaw agent that automatically classifies and archives anything you drop into a channel
- **Dynamic Classification**: No fixed taxonomy — the agent reads content and creates folder categories on the fly
- **Project Scaffolding**: Say "new project: X" and the agent builds the full folder structure + Obsidian index page
- **Semantic Search**: Local embeddings via Ollama (`nomic-embed-text`) for searching your vault
- **Claude Code Integration**: Slash commands for inbox processing, session resume, and memory preservation

## Prerequisites

- [OpenClaw](https://openclaw.ai) installed and configured
- [Obsidian](https://obsidian.md) with a vault set up
- [Ollama](https://ollama.ai) with `nomic-embed-text` model (for semantic search)
- A Discord server with a dedicated channel for the archive agent
- Claude Code CLI

## Setup

### 1. Archive Agent

Copy `workspace-archive-agent/` to `~/.openclaw/workspace-YOUR_AGENT/`

Edit the files:
- `IDENTITY.md` — set your agent name
- `SOUL.md` — update vault path
- `TOOLS.md` — update vault path and script paths

Add the agent to your `~/.openclaw/openclaw.json`:
```json
// agents.list
{ "id": "your-agent-id", "name": "Your Agent Name", "workspace": "~/.openclaw/workspace-YOUR_AGENT" }

// bindings
{ "agentId": "your-agent-id", "match": { "channel": "discord", "accountId": "default", "peer": { "kind": "channel", "id": "YOUR_CHANNEL_ID" } } }
```

Also add the channel ID to both allowlists in `channels.discord`.

See `config-examples/` for the exact JSON snippets.

### 2. Scripts

Copy `scripts/` to `~/.openclaw/scripts/`

Edit `notify-discord.py`:
- Set `GATEWAY_TOKEN` to your OpenClaw gateway token
- Set `CHANNEL_ID` to your default notification channel

Edit `obsidian-index.py`:
- Set `VAULT_PATH` to your Obsidian vault path

Install Ollama and pull the embedding model:
```bash
ollama pull nomic-embed-text
```

Build the initial index:
```bash
python3 ~/.openclaw/scripts/obsidian-index.py --rebuild
```

### 3. Claude Code Commands

Copy `claude-commands/` contents to `~/.claude/commands/`

Update vault paths in each file to match your setup.

Add to `~/.claude/settings.json` (see `config-examples/claude-settings-additions.json`):
- `Bash(*)` permission
- `additionalDirectories` with your vault path
- Obsidian MCP server

### 4. Skills

Copy `skills/` contents to `~/.openclaw/skills/`

### 5. Obsidian Vault Structure

Create these directories in your vault:
```
your-vault/
├── 00-inbox/
├── 项目/
│   ├── 建筑/
│   ├── App/
│   └── 创意/
└── 工具/
    ├── Skills/
    └── 应用/
```

Use `obsidian-template/Home.md` as your vault home page.

Create a `PROGRESS.md` in your vault root to track archive activity.

### 6. Projects Directory

```bash
mkdir -p ~/Documents/Projects/{Architecture,App,Creative}
mkdir -p ~/Documents/Tools/{Python,Shell,Apps}
```

### 7. Restart OpenClaw

```bash
# Via launchctl (if using launchd)
launchctl stop ai.openclaw.gateway
launchctl start ai.openclaw.gateway
```

## Usage

### Drop anything into your Discord channel:

| What you drop | What happens |
|--------------|--------------|
| Article / PDF | Agent reads it, classifies, creates note in auto-detected category |
| "New project: Tour La Villette" | Builds full folder structure + Obsidian project page |
| `.dwg` file + project name | Downloaded and saved to project's CAD/ folder |
| Skill `.md` file | Saved to `~/.openclaw/skills/` + Obsidian index |
| Script / app | Saved to `~/Documents/Tools/` + Obsidian index |

### Claude Code slash commands:

- `/inbox-process` — Process everything in `00-inbox/`
- `/resume` — Get a status summary of your current projects
- `/preserve` — Save key insights from current conversation to long-term memory

### Semantic search:

```bash
python3 ~/.openclaw/scripts/obsidian-index.py --search "your query"
```

## Project Structure

```
.
├── README.md
├── .gitignore
├── scripts/
│   ├── obsidian-index.py      # Local semantic search via Ollama
│   └── notify-discord.py      # Send notifications via OpenClaw gateway
├── workspace-archive-agent/
│   ├── IDENTITY.md            # Agent persona
│   ├── SOUL.md                # Core behavior and classification logic
│   ├── AGENTS.md              # Config reference
│   └── TOOLS.md               # Paths and commands reference
├── skills/
│   └── inbox-process.md       # OpenClaw skill for inbox processing
├── claude-commands/
│   ├── inbox-process.md       # /inbox-process slash command
│   ├── resume.md              # /resume slash command
│   └── preserve.md            # /preserve slash command
├── obsidian-template/
│   └── Home.md                # Vault home page template
└── config-examples/
    ├── openclaw-agent-entry.json    # JSON snippet for openclaw.json
    ├── openclaw-binding.json        # Binding config snippet
    └── claude-settings-additions.json  # Claude Code settings snippet
```

## Key Design Decisions

- **Dynamic classification**: No predefined taxonomy. The agent reads content and decides the best category, creating folders as needed.
- **Local-first**: Semantic search runs fully locally via Ollama — no cloud API calls for indexing.
- **Files stay on disk**: The agent archives files to their proper location on your computer, with Obsidian notes as index cards pointing to them.
- **Project scaffolding**: Mentioning a project name triggers automatic folder structure creation for architecture, app, or creative projects.

## License

MIT
