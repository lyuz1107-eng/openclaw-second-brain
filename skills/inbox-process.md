# inbox-process 技能

## 用途
扫描 Obsidian `00-inbox` 文件夹，自动识别内容类型、提取摘要、分类归档，并更新语义索引。
适合 OpenClaw Agent（MiniMax）调用，节省 Claude Token。

## 触发方式
用户说"处理 inbox"、"整理知识库"或 cron 定时触发。

## 执行流程

### 第一步：扫描
```bash
find ~/Documents/Obsidian Vault/00-inbox -type f | sort
```
列出所有待处理文件，统计数量后告知用户，等待确认再执行。

### 第二步：按类型处理

**PDF 文件 (.pdf)**
- 用 Read 工具读取
- 提取：标题、核心摘要（3-5 条要点）、关键词
- 生成 .md 笔记，frontmatter 包含 `type: resource, source: pdf`
- 目标路径：`~/Documents/Obsidian Vault/学习/` 或 `Second-Brain/项目/`

**链接文件（.url / .webloc / 含 http 的 .md）**
- 用浏览器抓取页面内容
- 提取：标题、摘要、3 条关键洞察
- 生成 .md 笔记，frontmatter 包含 `type: resource, source: web`
- 目标路径：`~/Documents/Obsidian Vault/学习/`

**Gemini/AI 对话记录**
- 识别对话格式，提取知识点而非对话原文
- 生成结构化笔记，frontmatter 包含 `type: conversation`
- 目标路径：`~/Documents/Obsidian Vault/系统/`

**Vibecoding/X 情报**
- 识别关键词：vibecoding、变现、X.com、特朗普、马斯克
- 提取核心信号和洞察
- 目标路径：`~/Documents/Obsidian Vault/Second-Brain/项目/vibecoding/`

### 第三步：写入 YAML frontmatter
```yaml
---
title: 自动识别的标题
date: YYYY-MM-DD
type: resource | insight | conversation | note
project: 项目名（如有）
tags: [自动提取的关键词]
source: discord | gemini | web | pdf | manual
status: done
---
```

### 第四步：移动文件
记录到 PROGRESS.md 后执行移动：
```bash
echo "[$(date)] 移动: 文件名 → 目标路径" >> ~/Documents/Obsidian Vault/PROGRESS.md
mv 原路径 目标路径
```

### 第五步：更新语义索引
```bash
python3 ~/.openclaw/scripts/obsidian-index.py --update
```

### 第六步：发送完成报告
处理完成后，向 Simon 的 Discord 频道发送简报：
```
📚 inbox 整理完成
处理文件：N 个
├── N 个 resource
├── N 个 insight
└── N 个 conversation
索引已更新，共 N 条记录可检索
```

## 注意事项
- 不自动删除任何文件，只移动
- 文件类型不确定时标记 `status: inbox` 并询问
- 单次处理超过 10 个文件，先汇报计划等确认
