# /preserve

将当前对话中的重要灵感、决策或知识点同步到长期记忆。

## 执行步骤

1. **识别当前对话中值得保存的内容**：
   - 重要决策（技术选型、架构决定、商业判断）
   - 灵感/洞察（Vibecoding 机会、产品想法）
   - 解决了的问题（配置方法、bug 修复思路）
   - Simon 表达的偏好或要求

2. **追加到 CLAUDE.md 长期记忆区块**
   ```
   ~/Documents/Obsidian Vault/CLAUDE.md → 五、长期记忆区块
   ```

3. **同时写入今日 memory 文件**
   ```
   ~/.openclaw/workspace/memory/$(date +%Y-%m-%d).md
   ```

4. **如果是技术配置类**，也写入：
   ```
   ~/Documents/Obsidian Vault/系统/
   ```

## 格式
```markdown
### [日期] 决策/灵感标题
- 内容摘要
- **为什么重要**: 原因
```

## 注意
只保存真正有长期价值的内容，避免保存临时状态或琐碎细节。
