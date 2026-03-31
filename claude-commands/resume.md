# /resume

恢复项目状态和上下文，用于会话开始时快速加载背景。

## 执行步骤

1. **读取 CLAUDE.md**
   ```
   ~/Documents/Obsidian Vault/CLAUDE.md
   ```

2. **读取今天的 memory 文件**
   ```
   ~/.openclaw/workspace/memory/$(date +%Y-%m-%d).md
   ```
   如果不存在，读取最近一个：
   ```bash
   ls ~/.openclaw/workspace/memory/*.md | sort | tail -1
   ```

3. **读取 OpenClaw MEMORY.md**
   ```
   ~/.openclaw/workspace/MEMORY.md
   ```

4. **检查待处理 inbox**
   ```bash
   find ~/Documents/Obsidian Vault/00-inbox -type f | wc -l
   ```

5. **汇总输出**：
   - 当前项目状态（APS、Vibecoding、其他）
   - inbox 待处理文件数
   - 最近重要决策/灵感
   - 今日 agent cron 任务状态

## 目标
用最少 token 让 Claude 快速了解当前背景，避免重复解释。
