# TOOLS.md - Archive Agent

## Obsidian Vault

- **Vault Path**: `~/Documents/Obsidian Vault/` ← change to your vault path
- **Inbox**: `~/Documents/Obsidian Vault/00-inbox/`
- **Progress Log**: `~/Documents/Obsidian Vault/PROGRESS.md`
- **Semantic Index Script**: `~/.openclaw/scripts/obsidian-index.py`
- **Discord Notify Script**: `~/.openclaw/scripts/notify-discord.py`

## Common Commands

```bash
# Update semantic index
python3 ~/.openclaw/scripts/obsidian-index.py --update

# Semantic search
python3 ~/.openclaw/scripts/obsidian-index.py --search "keyword"

# Log archive entry
echo "[$(date)] Archived: filename → target/path" >> ~/Documents/Obsidian\ Vault/PROGRESS.md

# Download Discord attachment
curl -L "ATTACHMENT_URL" -o "TARGET_PATH/FILENAME"

# Create project structure
mkdir -p ~/Documents/Projects/Architecture/PROJECT_NAME/{CAD,Permits,Plans,Reference,Documents,Renders,Archive}
```

## Vault Directory Structure

```
~/Documents/Obsidian Vault/
├── 00-inbox/          # Unprocessed items
├── 项目/              # Projects index
│   ├── 建筑/
│   ├── App/
│   └── 创意/
├── 工具/              # Tools index
│   ├── Skills/
│   └── 应用/
├── [dynamic folders]  # Auto-created based on content
└── CLAUDE.md          # Vault operation guide
```

## Projects Directory

```
~/Documents/Projects/
├── 建筑/    # Architecture projects
├── App/     # App development projects
└── 创意/    # Creative projects
```
