# Skill Anywhere MCP

![Python](https://img.shields.io/badge/python-3.13%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**MCP Skill Scheduler - 渐进式技能加载机制（Progressive Disclosure Mechanism）**

## 📖 项目简介

本项目实现了一个基于 MCP（Model Context Protocol）的技能调度器，通过"渐进式披露机制"解决 MCP 工具描述过多导致的上下文爆炸问题。

### 核心思想

> **利用 MCP 的静态工具机制，构建一个"技能调度器工具"，用于按需加载对应 Skill 的完整内容。**

传统 MCP 的问题：

- 工具列表在会话建立时静态返回
- 工具描述直接进入模型上下文
- 导入过多工具 → 上下文爆炸
- 工具描述复杂 → 模型推理负担加重

我们的解决方案：

- 初始上下文中只注入技能目录（非常轻量）
- 模型自主判断何时需要某技能
- 工具按需加载技能全文（Skill Body）
- Skill 成为任务执行的二阶段上下文

## ✨ 特性

- 🎯 **动态技能加载**：根据任务需求按需加载专业技能
- 📉 **上下文优化**：初始上下文仅需 ~50 tokens，加载后 ~500-1500 tokens
- 🚀 **高性能**：技能加载时间 < 1ms
- 🔧 **易于扩展**：添加新技能只需创建 skill.json + content.md
- ✅ **完整测试**：23 个测试用例，100% 通过率
- 🛠️ **基于 uv**：使用现代 Python 包管理器，快速高效

## 📦 包含技能（与清单一致）

| 技能名称              | 描述                                          |
| --------------------- | --------------------------------------------- |
| **skill-creator**     | 创建/扩展技能的最佳实践与流程指南             |
| **mcp-builder**       | 构建高质量 MCP 服务器的设计与实践             |
| **internal-comms**    | 撰写各类内部沟通文档的模板与规范              |
| **artifacts-builder** | 使用 React/Tailwind/shadcn 构建复杂 HTML 构件 |
| **theme-factory**     | 为构件/文档应用统一主题（配色/字体）          |

> 💡 技能目录见 `config/skills_manifest.json`，内容在 `skills/*/SKILL.md`。

## 🚀 快速开始

### 环境要求

- Python 3.13+
- uv（Python 包管理器）

### 安装 uv

**macOS/Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 运行步骤

1. **进入项目目录**

```bash
cd skill-anywhere-mcp
```

2. **同步依赖**

```bash
uv sync
```

3. **运行服务器**

```bash
uv run python server.py
```

或使用启动脚本：

```bash
./start.sh
```

### 验证安装

```bash
# 运行测试
uv run pytest tests/ -v

# 检查技能加载
uv run python -c "from skill_manager import SkillManager; sm=SkillManager(); print(f'✅ 加载了 {len(sm.get_skills_list())} 个技能')"
```

## 💡 使用示例

### MCP 客户端集成

我们支持多种 MCP 客户端：

**1. Claude Desktop**

```json
{
  "mcpServers": {
    "skill-scheduler": {
      "command": "uv",
      "args": ["run", "python", "/path/to/server.py"],
      "env": {}
    }
  }
}
```

详细配置请参考：[Claude Desktop 配置示例](examples/claude-desktop-config.json)

**2. Continue.dev (VS Code)**
在 VS Code 设置中添加：

```json
{
  "continue.mcpServers": [
    {
      "name": "skill-scheduler",
      "command": "uv",
      "args": ["run", "python", "/path/to/server.py"]
    }
  ]
}
```

**3. Zed 编辑器**
在 Zed 设置中添加：

```json
{
  "assistant": {
    "mcp": {
      "servers": {
        "skill-scheduler": {
          "command": "uv",
          "args": ["run", "python", "/path/to/server.py"]
        }
      }
    }
  }
}
```

详细配置指南：[完整集成文档](docs/MCP_CLIENT_INTEGRATION.md)

### 使用示例

**场景 1：内部沟通**

```
用户：请帮我写一份本周项目状态更新
→ AI 自动加载 internal-comms 技能
→ 生成符合公司格式的状态报告
```

**场景 2：MCP 集成**

```
用户：我要为我们的服务做一个 MCP Server
→ AI 自动加载 mcp-builder 技能
→ 输出工具设计、连接方式与最佳实践
```

**场景 3：构件 + 主题**

```
用户：创建一个带路由的页面并应用统一主题
→ AI 自动加载 artifacts-builder（构建页面）
→ 随后加载 theme-factory（应用主题配色/字体）
```

### 测试 MCP 连接

使用我们提供的测试脚本：

```bash
uv run python examples/mcp_test_client.py
```

这将测试 MCP 服务器的基本功能和工具调用。

## 🔧 项目结构

```
skill-anywhere-mcp/
├── .python-version
├── main.py
├── pyproject.toml               # 项目配置（uv/pip 皆可）
├── README.md
├── server.py                    # MCP Server 入口
├── skill_manager.py             # 技能管理器
├── start.sh                     # 启动脚本
├── config/
│   └── skills_manifest.json     # 技能清单（轻量级目录）
├── docs/
│   └── MCP_CLIENT_INTEGRATION.md
├── examples/
│   ├── claude-desktop-config.json
│   ├── continue-dev-config.json
│   ├── zed-config.json
│   ├── mcp_test_client.py
│   └── README.md
├── skills/                      # 技能内容目录
│   ├── artifacts-builder/
│   │   ├── LICENSE.txt
│   │   ├── SKILL.md
│   │   └── scripts/
│   ├── internal-comms/
│   │   ├── LICENSE.txt
│   │   ├── SKILL.md
│   │   └── examples/
│   ├── mcp-builder/
│   │   ├── LICENSE.txt
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── skill-creator/
│   │   ├── LICENSE.txt
│   │   ├── SKILL.md
│   │   └── scripts/
│   └── theme-factory/
│       ├── LICENSE.txt
│       ├── SKILL.md
│       └── themes/
└── tests/
  ├── test_progressive_disclosure.py
  └── test_skill_manager.py
```

## 📊 测试结果

```bash
$ uv run pytest tests/ -v

======================== test session starts ========================
platform darwin -- Python 3.13.9, pytest-9.0.1
collected 23 items

test_progressive_disclosure.py::TestProgressiveDisclosure::test_context_optimization PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_skill_trigger_words PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_skill_load_on_demand PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_skill_cascade_disclosure PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_multiple_skills_load PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_skill_content_injection PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_skill_performance PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_manifest_lightweight PASSED
test_progressive_disclosure.py::TestProgressiveDisclosure::test_all_skills_statistics PASSED
test_skill_manager.py::TestSkillManager::test_skill_manager_initialization PASSED
test_skill_manager.py::TestSkillManager::test_load_manifest PASSED
test_skill_manager.py::TestSkillManager::test_get_skills_list PASSED
test_skill_manager.py::TestSkillManager::test_get_skill_metadata PASSED
test_skill_manager.py::TestSkillManager::test_validate_skill_name_valid PASSED
test_skill_manager.py::TestSkillManager::test_validate_skill_name_invalid PASSED
test_skill_manager.py::TestSkillManager::test_load_skill_content_success PASSED
test_skill_manager.py::TestSkillManager::test_load_skill_content_invalid_name PASSED
test_skill_manager.py::TestSkillManager::test_load_skill_content_file_not_found PASSED
test_skill_manager.py::TestSkillManager::test_get_skill_stats_success PASSED
test_skill_manager.py::TestSkillManager::test_get_all_skills_stats PASSED
test_skill_manager.py::TestSkillManager::test_manifest_content_structure PASSED
test_skill_manager.py::TestSkillManager::test_skill_content_quality PASSED
test_skill_manager.py::TestSkillManager::test_skill_token_estimation PASSED

======================== 23 passed in 0.02s ========================
```

## 🎯 核心优势

### 1. 上下文优化效果显著

- **初始上下文**：仅 ~50 tokens（技能目录）
- **完整上下文**：~500-1500 tokens（实际技能内容）
- **优化比例**：约 2-10% 的原始大小

### 2. 模型自主决策

模型可以根据技能目录的描述，自主判断何时需要加载特定技能：

| 用户输入              | 自动触发技能      | 触发依据                                       |
| --------------------- | ----------------- | ---------------------------------------------- |
| "创建/扩展一个技能"   | skill-creator     | 包含"skill/创建/扩展/集成" 等关键词            |
| "搭建一个 MCP 服务器" | mcp-builder       | 包含"MCP/server/协议/工具" 等关键词            |
| "写一份内部公告/周报" | internal-comms    | 包含"communication/report/update" 等关键词     |
| "构建一个多组件页面"  | artifacts-builder | 包含"HTML/React/Tailwind/shadcn/路由" 等关键词 |
| "应用统一主题样式"    | theme-factory     | 包含"主题/配色/字体/样式" 等关键词             |

### 3. 技能级联披露

技能支持嵌套和级联触发，例如：

```
用户：设计一个大型电商系统
→ 触发：software-architecture（架构设计）
→ 需要：task-breakdown（拆解为具体步骤）
→ 需要：writing-style-guide（编写设计文档）
```

## 🛠️ 开发指南

### 添加新技能

1. **创建技能目录**

```bash
mkdir skills/my-new-skill
```

2. **创建内容文件**

```bash
cat > skills/my-new-skill/content.md << 'EOF'
# 新技能标题

## 技能内容
[在这里添加技能内容...]
EOF
```

3. **更新技能清单**
   编辑 `config/skills_manifest.json`：

```json
{
  "skills": [
    // ... 现有技能
    {
      "name": "my-new-skill",
      "title": "新技能标题",
      "description": "技能描述（用于模型判断）",
      "tags": ["tag1", "tag2"],
      "version": "1.0.0"
    }
  ]
}
```

4. **运行测试**

```bash
uv run pytest tests/ -v
```

### 技能内容规范

- **长度**：建议 1000+ tokens（~3000+ 字符）
- **结构**：使用 Markdown 格式，包含标题、列表、代码块
- **语言**：简洁专业，避免冗余
- **内容**：提供具体方法、模板、最佳实践

## 📈 性能指标

| 指标           | 数值            | 说明           |
| -------------- | --------------- | -------------- |
| 初始上下文大小 | ~50 tokens      | 仅技能目录     |
| 技能加载时间   | < 1ms           | 毫秒级响应     |
| 单个技能内容   | 400-1700 tokens | 根据内容复杂度 |
| 测试覆盖率     | 100%            | 23 个测试用例  |
| Python 版本    | 3.13+           | 最新特性支持   |

## 🤝 贡献指南

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 获取开发、测试与提交 PR 的详细流程；遵循 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。安全问题请参考 [SECURITY.md](SECURITY.md)。

## 📄 许可证

本项目使用 MIT 许可证，详见 [LICENSE](LICENSE)。目录下各技能包的 `LICENSE.txt` 可能包含不同的条款，请分别遵循。

## 🙏 致谢

- [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) - 基础协议
- [uv](https://docs.astral.sh/uv/) - 现代 Python 包管理器
- [Anthropic Claude](https://www.anthropic.com/) - 启发灵感

---

**⭐ 如果这个项目对您有帮助，请给我们一个 Star！**
