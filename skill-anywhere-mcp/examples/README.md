# MCP 客户端集成示例

本目录包含各种 MCP 客户端的配置示例和使用说明。

## 📁 文件列表

| 文件 | 描述 |
|------|------|
| `claude-desktop-config.json` | Claude Desktop 配置示例 |
| `continue-dev-config.json` | Continue.dev (VS Code) 配置示例 |
| `zed-config.json` | Zed 编辑器配置示例 |
| `mcp_test_client.py` | Python 测试客户端脚本 |

## 🚀 快速开始

### 1. Claude Desktop

**步骤**：
```bash
# 1. 复制配置
cp examples/claude-desktop-config.json ~/Library/Application\ Support/Claude/claude_desktop_config.json

# 2. 编辑配置文件，修改路径为您的实际路径
# 3. 重启 Claude Desktop
# 4. 测试：说"帮我规划一个复杂项目"
```

### 2. Continue.dev (VS Code)

**步骤**：
```bash
# 1. 安装扩展
code --install-extension continue.continue

# 2. 打开设置 (Cmd/Ctrl+,)
# 3. 搜索 "Continue MCP Servers"
# 4. 点击 "Edit in settings.json"
# 5. 添加配置内容
# 6. 重启 VS Code
```

### 3. Zed 编辑器

**步骤**：
```bash
# 1. 打开 Zed
# 2. 打开设置 (Cmd/Ctrl+,)
# 3. 在 settings.json 中添加配置
# 4. 保存并重启
```

### 4. 测试脚本

**步骤**：
```bash
# 运行交互式测试
uv run python examples/mcp_test_client.py

# 或运行自动测试
echo "3" | uv run python examples/mcp_test_client.py
```

## 💡 使用示例

### 场景 1：项目规划

**输入**：
```
"我需要开发一个电商网站，请帮我制定开发计划"
```

**AI 会**：
1. 识别到需要项目规划
2. 自动调用 `task-breakdown` 技能
3. 加载完整的任务拆解方法论
4. 生成详细的开发计划

### 场景 2：代码审查

**输入**：
```
"请帮我审查这段 Python 代码的质量"
```

**AI 会**：
1. 识别到代码审查需求
2. 自动调用 `code-quality-checklist` 技能
3. 加载代码质量审查清单
4. 按照清单逐项检查代码

### 场景 3：系统设计

**输入**：
```
"设计一个高并发的用户认证系统"
```

**AI 会**：
1. 识别到系统设计需求
2. 自动调用 `software-architecture` 技能
3. 加载架构设计方法论
4. 提供专业的架构方案

## 🔧 配置说明

### 路径配置

**绝对路径**（推荐）：
```json
{
  "command": "uv",
  "args": ["run", "python", "/full/path/to/skill-anywhere-mcp/server.py"]
}
```

**用户目录**：
```json
{
  "command": "uv",
  "args": ["run", "python", "~/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"]
}
```

**相对路径**（在配置文件中使用环境变量）：
```json
{
  "command": "uv",
  "args": ["run", "python", "${env:HOME}/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"]
}
```

### 调试模式

添加 `env` 字段启用调试：
```json
{
  "command": "uv",
  "args": ["run", "python", "server.py"],
  "env": {
    "MCP_DEBUG": "1",
    "SKILL_SCHEDULER_DEBUG": "1"
  }
}
```

## ❓ 常见问题

### Q: 为什么我的配置不生效？

**A**: 请检查：
1. 路径是否正确（使用绝对路径）
2. 项目是否已安装依赖 (`uv sync`)
3. 客户端是否已重启
4. uv 命令是否在 PATH 中

### Q: 可以同时连接多个 MCP 服务器吗？

**A**: 是的！您可以在配置中添加多个服务器：
```json
{
  "mcpServers": {
    "skill-scheduler": { /* 配置 */ },
    "filesystem": { /* 其他配置 */ }
  }
}
```

### Q: 如何查看 MCP 服务器日志？

**A**: 不同的客户端有不同的日志位置：
- Claude Desktop: `~/Library/Logs/Claude/`
- VS Code: 在开发者工具的输出面板
- Zed: 在设置中的 "Log" 选项卡

### Q: 技能触发不准确怎么办？

**A**: 这是正常现象。MCP 服务器只提供技能内容，AI 模型会自主决定何时使用。您可以：
1. 明确描述需求（包含关键词）
2. 手动指定要使用的技能
3. 在提示中说明技能用途

## 📚 更多资源

- [MCP 官方文档](https://modelcontextprotocol.io/)
- [Claude Desktop MCP 指南](https://claude.ai/download)
- [Continue.dev 文档](https://docs.continue.dev)
- [Zed 编辑器文档](https://zed.dev/)

---

**🎯 祝您使用愉快！如果有问题，请提交 Issue。**
