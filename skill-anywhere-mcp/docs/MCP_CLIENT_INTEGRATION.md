# MCP 客户端集成指南

## 目录

- [MCP 是什么？](#mcp-是什么)
- [工作流程详解](#工作流程详解)
- [客户端集成](#客户端集成)
- [示例配置](#示例配置)

---

## MCP 是什么？

**MCP（Model Context Protocol）** 是一个通信协议，用于在 AI 模型和外部工具/资源之间建立标准化通信。

### 核心概念

```
┌─────────────────┐          MCP 协议           ┌─────────────────┐
│   AI 客户端     │ ←─────────────────────→    │   MCP Server    │
│ (Claude Desktop)│    JSON-RPC 消息格式      │  (我们的项目)   │
│                 │                             │                 │
│ - 理解自然语言  │                             │ - 提供工具      │
│ - 生成工具调用  │                             │ - 加载资源      │
│ - 处理响应      │                             │ - 返回数据      │
└─────────────────┘                             └─────────────────┘
```

### 与传统 Web 服务的区别

| 特性         | 传统 Web 服务 | MCP Server                      |
| ------------ | ------------- | ------------------------------- |
| **协议**     | HTTP/HTTPS    | MCP（JSON-RPC over stdio/HTTP） |
| **通信方式** | 请求-响应     | 双向消息传递                    |
| **传输层**   | TCP 端口      | stdio 或 HTTP                   |
| **客户端**   | 浏览器        | AI 助手/IDE                     |
| **数据格式** | JSON/XML      | JSON-RPC 2.0                    |
| **生命周期** | 持续运行      | 按需启动/连接                   |

---

## 工作流程详解

### 1. 连接建立

```
[AI 客户端]                  [MCP Server]
     │                          │
     │─── 初始化连接 ───────────→
     │    JSON-RPC Request      │
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 1,              │
     │      method: "initialize"│
     │    }                     │
     │                          │
     │←─── 响应 ────────────────│
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 1,              │
     │      result: {           │
     │        capabilities: {...}
     │      }                   │
     │    }                     │
     │                          │
```

### 2. 工具发现

```
[AI 客户端]                  [MCP Server]
     │                          │
     │─── 请求工具列表 ─────────→
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 2,              │
     │      method: "tools/list"│
     │    }                     │
     │                          │
     │←─── 返回工具列表 ────────┤
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 2,              │
     │      result: {           │
     │        tools: [          │
     │          {               │
     │            name: "load_skill",
     │            description: "...",
     │            inputSchema: {...}
     │          }               │
     │        ]                 │
     │      }                   │
     │    }                     │
     │                          │
```

### 3. 工具调用流程

```
[AI 模型/客户端]             [MCP Server]
     │                          │
     │  理解用户需求            │
     │  "帮我规划一个项目"      │
     │                          │
     │─── 调用工具 ─────────────→
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 3,              │
     │      method: "tools/call"│
     │      params: {           │
     │        name: "load_skill",
     │        arguments: {      │
     │          skill_name: "task-breakdown"
     │        }                 │
     │      }                   │
     │    }                     │
     │                          │
     │  加载技能内容            │
     │  读取 markdown 文件      │
     │                          │
     │←─── 返回技能内容 ────────┤
     │    {                     │
     │      jsonrpc: "2.0",     │
     │      id: 3,              │
     │      result: {           │
     │        content: [        │
     │          {               │
     │            type: "text", │
     │            text: "..."   │
     │          }               │
     │        ]                 │
     │      }                   │
     │    }                     │
     │                          │
     │  模型使用技能知识        │
     │  生成项目规划方案        │
     │                          │
```

### 4. 消息格式示例

**请求消息**：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "load_skill",
    "arguments": {
      "skill_name": "task-breakdown"
    }
  }
}
```

**响应消息**：

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "## 📚 技能已加载：结构化任务拆解方法\n\n# 任务拆解方法论\n\n[完整的技能内容...]\n\n---\n\n💡 此技能内容已注入上下文，您可以将其作为专业知识库使用。"
      }
    ]
  }
}
```

---

## 客户端集成

### 1. Claude Desktop

**配置位置**：

- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%/Claude/claude_desktop_config.json`
- **Linux**: `~/.config/claude/claude_desktop_config.json`

**配置示例**：

```json
{
  "mcpServers": {
    "skill-scheduler": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "/Users/baifan/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"
      ],
      "env": {}
    }
  }
}
```

**重启 Claude Desktop 后即可使用！**

### 2. Continue.dev（VS Code 扩展）

**安装**：

```bash
code --install-extension continue.continue
```

**配置**（在 VS Code 中按 `Cmd/Ctrl+,` 打开设置）：

```json
{
  "continue.mcpServers": [
    {
      "name": "skill-scheduler",
      "command": "uv",
      "args": [
        "run",
        "python",
        "/Users/baifan/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"
      ]
    }
  ]
}
```

### 3. Zed 编辑器

**配置位置**：`.zed/settings.json`

**配置示例**：

```json
{
  "assistant": {
    "mcp": {
      "servers": {
        "skill-scheduler": {
          "command": "uv",
          "args": [
            "run",
            "python",
            "/Users/baifan/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"
          ]
        }
      }
    }
  }
}
```

### 4. 自定义 MCP 客户端（Python）

```python
import json
import subprocess
import asyncio

class MCPClient:
    def __init__(self, command, args):
        self.process = subprocess.Popen(
            command,
            args=args,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

    async def send_request(self, method, params=None):
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params or {}
        }

        self.process.stdin.write(json.dumps(request) + "\n")
        self.process.stdin.flush()

        response = self.process.stdout.readline()
        return json.loads(response)

    async def list_tools(self):
        return await self.send_request("tools/list")

    async def call_tool(self, name, arguments):
        return await self.send_request("tools/call", {
            "name": name,
            "arguments": arguments
        })

# 使用示例
async def main():
    client = MCPClient(
        "uv",
        ["run", "python", "/path/to/server.py"]
    )

    # 列出可用工具
    tools = await client.list_tools()
    print("可用工具:", tools)

    # 调用工具
    result = await client.call_tool("load_skill", {
        "skill_name": "task-breakdown"
    })
    print("技能内容:", result)

main()
```

---

## 示例配置

### 完整 Claude Desktop 配置

```json
{
  "mcpServers": {
    "skill-scheduler": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "/Users/baifan/PycharmProjects/skill-anywhere/skill-anywhere-mcp/server.py"
      ],
      "env": {}
    },
    "filesystem": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "-m",
        "mcp.server.filesystem",
        "/path/to/workspace"
      ]
    }
  }
}
```

### 多环境配置

**开发环境**：

```bash
export SKILL_SCHEDULER_PATH="/Users/baifan/PycharmProjects/skill-anywhere/skill-anywhere-mcp"
```

```json
{
  "mcpServers": {
    "skill-scheduler": {
      "command": "uv",
      "args": ["run", "python", "$SKILL_SCHEDULER_PATH/server.py"],
      "env": {
        "SKILL_PATH": "$SKILL_SCHEDULER_PATH/skills"
      }
    }
  }
}
```

---

## 调试技巧

### 1. 查看 MCP 日志

**Claude Desktop**：

```
macOS: ~/Library/Logs/Claude/
Windows: %APPDATA%/../Roaming/Claude/logs/
```

### 2. 测试 MCP 连接

使用我们的测试脚本：

```bash
uv run python -c "
import json
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test():
    async with stdio_client(StdioServerParameters(
        command='uv',
        args=['run', 'python', 'server.py']
    )) as (read, write):
        async with ClientSession(read, write) as session:
            # 初始化连接
            await session.initialize()

            # 列出工具
            tools = await session.list_tools()
            print('可用工具:', tools)

            # 调用工具
            result = await session.call_tool(
                'load_skill',
                {'skill_name': 'task-breakdown'}
            )
            print('结果:', result)

asyncio.run(test())
"
```

---
