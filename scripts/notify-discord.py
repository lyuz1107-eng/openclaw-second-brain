#!/usr/bin/env python3
"""
OpenClaw Discord 通知脚本
在 Claude Code 完成大规模整理任务后，通过 OpenClaw gateway 发送通知到 Simon 的 Discord 频道
用法：python3 notify-discord.py "消息内容"
"""

import sys
import json
import requests
import os

GATEWAY_URL = "http://127.0.0.1:18789"
GATEWAY_TOKEN = "YOUR_OPENCLAW_GATEWAY_TOKEN"
# 发给肖凉频道（默认主频道）
TARGET_CHANNEL = "channel:YOUR_CHANNEL_ID"
AGENT_ID = "xiaoliang"


def send_notification(message: str):
    if not message or not message.strip():
        return
    # 截断过长消息
    if len(message) > 500:
        message = message[:497] + "..."
    payload = {
        "agentId": AGENT_ID,
        "channel": "discord",
        "to": TARGET_CHANNEL,
        "text": f"📚 **Claude Code 整理完成**\n{message}"
    }
    try:
        resp = requests.post(
            f"{GATEWAY_URL}/api/deliver",
            json=payload,
            headers={"Authorization": f"Bearer {GATEWAY_TOKEN}"},
            timeout=10
        )
        if resp.status_code == 200:
            print("✓ Discord 通知已发送")
        else:
            print(f"通知发送失败: {resp.status_code} {resp.text[:100]}", file=sys.stderr)
    except Exception as e:
        print(f"通知发送异常: {e}", file=sys.stderr)


if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    # 也支持从 stdin 读取
    if not msg and not sys.stdin.isatty():
        msg = sys.stdin.read().strip()
    send_notification(msg)
