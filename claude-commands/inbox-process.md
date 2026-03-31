# /inbox-process

扫描 `~/Documents/Obsidian Vault/00-inbox/` 文件夹，自动处理所有待整理内容。

## 执行步骤

1. **列出 inbox 所有文件**
   ```bash
   find ~/Documents/Obsidian Vault/00-inbox -type f | sort
   ```

2. **按类型处理**：
   - **PDF** → 用 Read 工具读取，提取摘要，生成含 YAML frontmatter 的 .md 笔记
   - **链接文件（.url / .webloc / 含 URL 的 .md）** → 抓取页面标题和摘要，整理为 resource 笔记
   - **Gemini 对话（.md 含对话格式）** → 提取关键知识点，整理为 conversation 笔记
   - **图片** → 记录文件名和来源，生成占位笔记等待手动补充

3. **写入 YAML frontmatter**，按 CLAUDE.md 中的元数据规范

4. **移动到对应目标文件夹**（按 CLAUDE.md 第三节规则）

5. **更新语义索引**
   ```bash
   python3 ~/.openclaw/scripts/obsidian-index.py --update
   ```

6. **记录到 PROGRESS.md**
   ```bash
   echo "$(date): inbox-process 完成，处理了 N 个文件" >> ~/Documents/Obsidian Vault/PROGRESS.md
   ```

7. **发送完成通知**（如在 OpenClaw 环境中）

## 注意
- 大规模操作前先列出计划，等待确认
- 不删除原始文件，只移动
- 如内容类型不确定，标记为 `status: inbox` 并询问用户
