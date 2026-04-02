# TOOLS.md - Archive Agent

## Obsidian Vault

- **Vault Path**: `~/Documents/Obsidian Vault/` <- change to your vault path
- **Inbox**: `~/Documents/Obsidian Vault/00-inbox/`
- **Progress Log**: `~/Documents/Obsidian Vault/PROGRESS.md`
- **Semantic Index Script**: `~/.openclaw/scripts/obsidian-index.py`

## Telegram File Download

IMPORTANT: OpenClaw passes Telegram files as `<media:document>` without a file_id.
Use the forwardMessage trick to recover file_id from message_id:

```bash
BOT_TOKEN="YOUR_BOT_TOKEN"
USER_CHAT_ID="YOUR_CHAT_ID"   # your Telegram user ID
MESSAGE_ID="<from Conversation info metadata>"

# Step 0: Recover file_id via forwardMessage
RESULT=$(curl -s "https://api.telegram.org/bot$BOT_TOKEN/forwardMessage" \
  -d "chat_id=$USER_CHAT_ID&from_chat_id=$USER_CHAT_ID&message_id=$MESSAGE_ID")

FILE_NAME=$(echo $RESULT | python3 -c "import json,sys; print(json.load(sys.stdin)['result']['document']['file_name'])")
FILE_SIZE=$(echo $RESULT | python3 -c "import json,sys; print(json.load(sys.stdin)['result']['document'].get('file_size',0))")
FILE_ID=$(echo $RESULT | python3 -c "import json,sys; print(json.load(sys.stdin)['result']['document']['file_id'])")

# Step 1: Get file_path (only works for files <= 20MB)
FILE_PATH=$(curl -s "https://api.telegram.org/bot$BOT_TOKEN/getFile?file_id=$FILE_ID" \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['result']['file_path'])")

# Step 2: Download
curl -s "https://api.telegram.org/file/bot$BOT_TOKEN/$FILE_PATH" -o "TARGET_PATH/$FILE_NAME"
```

20MB limit: If file_size > 20971520, Telegram Bot API cannot download it.
Tell the user to compress and resend, or drop it in the Desktop Transit Folder.

## Desktop Transit Folder

For files too large for Telegram, or for batch archiving:

- **Path**: `~/Desktop/TransitFolder/`
- **Cron**: Daily scan (e.g. 9 AM) by the archive agent
- **Flow**: scan -> full archive pipeline per file -> delete from transit -> report

Cron job example entry in openclaw.json jobs array:
```json
{
  "agentId": "YOUR_ARCHIVE_AGENT_ID",
  "name": "archive-transit-daily",
  "description": "Daily scan of Desktop Transit Folder",
  "enabled": true,
  "schedule": { "kind": "every", "everyMs": 86400000, "anchorMs": ANCHOR_TIMESTAMP },
  "sessionTarget": "isolated",
  "wakeMode": "now",
  "payload": {
    "kind": "agentTurn",
    "message": "Scan ~/Desktop/TransitFolder/, process each file (skip README.md) with the full archive pipeline, delete from transit after success, send summary report. If empty: report no new files.",
    "lightContext": false
  },
  "delivery": {
    "mode": "announce",
    "channel": "telegram",
    "to": "YOUR_CHAT_ID",
    "accountId": "YOUR_ARCHIVE_ACCOUNT_ID"
  }
}
```

## Common Commands

```bash
# Update semantic index
python3 ~/.openclaw/scripts/obsidian-index.py --update

# Semantic search
python3 ~/.openclaw/scripts/obsidian-index.py --search "keyword"

# Log archive entry
echo "[$(date)] Archived: FILENAME -> CATEGORY/" >> ~/Documents/Obsidian\ Vault/PROGRESS.md

# Create architecture project structure
mkdir -p ~/Documents/Projects/Architecture/PROJECT_NAME/{CAD,Permits,Plans,Reference,Documents,Renders,Archive}

# Create app project structure
mkdir -p ~/Documents/Projects/App/PROJECT_NAME/{src,Design,Docs,Assets,Archive}
```

## Vault Directory Structure

```
~/Documents/Obsidian Vault/
├── 00-inbox/          # Unprocessed items
├── Projects/          # Project index notes
│   ├── Architecture/
│   ├── App/
│   └── Creative/
├── Tools/             # Tools index
│   ├── Skills/
│   └── Apps/
├── [dynamic folders]  # Auto-created based on content
└── PROGRESS.md        # Archive log
```

## Projects Directory (actual files)

```
~/Documents/Projects/
├── Architecture/
├── App/
└── Creative/
```
