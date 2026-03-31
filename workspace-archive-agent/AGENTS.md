# AGENTS.md - Archive Agent Config

## Agent Info
- **id**: `your-archive-agent-id`
- **name**: Your Archive Agent Name
- **model**: `minimax/MiniMax-M2.7-highspeed` (or your preferred model)
- **workspace**: `~/.openclaw/workspace-YOUR_AGENT/`
- **Discord Channel**: YOUR_CHANNEL_ID

## Tool Permissions

### Allowed
- `read` / `write` — Read/write Obsidian vault files
- `exec` — Run archiving scripts
- `web_fetch` — Fetch link content
- `bash` — File operations, mkdir, curl downloads

### Restricted
- `sessions_send` — No proactive agent messaging
- `cron` — No self-scheduled tasks

## Reply Format
- Success: `✅ Archived → path/filename.md`
- New category: `✅ Archived → [NEW] category/filename.md`
- Uncertain: `❓ Dropped to 00-inbox — reason`
