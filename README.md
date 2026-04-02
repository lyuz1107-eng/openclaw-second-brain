# OpenClaw Second Brain Template

A template for building an AI-powered personal knowledge base using **OpenClaw** + **Obsidian** + **Claude Code**.

## What This Does

- **Archive Agent**: An OpenClaw agent (Discord or Telegram) that automatically classifies and archives anything you drop in
- **Dynamic Classification**: No fixed taxonomy — the agent reads content and creates folder categories on the fly
- **Document Pipeline**: PDF/EPUB processing with text extraction, content summary, and original file linking in Obsidian
- **Project Scaffolding**: Say "new project: X" and the agent builds the full folder structure + Obsidian index page
- **Telegram Support**: Full Telegram bot support including file download (with `forwardMessage` workaround for file_id)
- **Desktop Transit Folder**: Drop large files (>20MB) or batches on your Desktop; the agent processes them on a daily cron schedule
- **Semantic Search**: Local embeddings via Ollama (`nomic-embed-text`) for searching your vault
- **Claude Code Integration**: Slash commands for inbox processing, session resume, and memory preservation

## Prerequisites

- [OpenClaw](https://openclaw.ai) installed and configured
- [Obsidian](https://obsidian.md) with a vault set up
- [Ollama](https://ollama.ai) with `nomic-embed-text` model (for semantic search)
- A Discord server or Telegram bot for the archive agent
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

### Drop anything into your Discord or Telegram channel:

| What you drop | What happens |
|--------------|--------------|
| PDF / EPUB (≤20MB via Telegram) | Text extracted, classified, archived with content summary + original file link in Obsidian |
| PDF / EPUB (>20MB) | Copy to `~/Desktop/TransitFolder/` → auto-processed by daily cron |
| Text / article / link | Classified, note created in auto-detected category |
| "New project: Tour La Villette" | Builds full folder structure + Obsidian project page |
| `.dwg` / `.stl` file | Saved to project's CAD/ or 3D/ folder + Obsidian index card |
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
- **Original file always linked**: Every archived document note includes a `[[filename.pdf]]` wiki-link so you can open the original from Obsidian in one click.
- **Local-first**: Semantic search runs fully locally via Ollama — no cloud API calls for indexing.
- **Files stay on disk**: The agent archives files to their proper location on your computer, with Obsidian notes as index cards pointing to them.
- **Project scaffolding**: Mentioning a project name triggers automatic folder structure creation for architecture, app, or creative projects.
- **Telegram-native**: Works via Telegram bots with the `forwardMessage` trick to recover file_id (OpenClaw doesn't pass it directly).
- **Large file fallback**: Desktop Transit Folder + daily cron handles anything that can't go through Telegram's 20MB API limit.

## Changelog

### v2.0 — 2026-04-02

**Telegram file handling**
- Added `forwardMessage` workaround: OpenClaw passes `<media:document>` without file_id; the agent now recovers it via the Telegram API using `message_id`
- Added 20MB file size check with user-friendly error message
- Added Desktop Transit Folder as fallback for large files

**Document archive pipeline (PDF / EPUB)**
- Full text extraction from first 5 pages (pdfplumber / PyPDF2 / zipfile)
- Content-based classification (not just filename)
- Original file copied to Obsidian vault directory (accessible from Obsidian)
- Note always includes `[[filename.pdf]]` wiki-link for one-click original access
- Reply includes content summary + extracted keywords

**Non-readable file support (DWG / STL / SKP)**
- Classification by file extension
- Routing to project-specific subdirectories
- Obsidian index card with file link

**Daily Transit Folder cron**
- `~/Desktop/TransitFolder/` scanned daily at configurable time
- Full pipeline per file, deleted from transit after success
- Summary report delivered via Telegram

**Note format**
- All archived notes now include "Original File" section at the top with wiki-link

### v1.0 — 2026-03-31

- Initial release
- Archive agent for Discord with dynamic classification
- Project scaffolding (Architecture / App / Creative)
- Obsidian semantic search via Ollama
- Claude Code slash commands

## License

MIT
