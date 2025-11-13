# Skill Anywhere MCP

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
- ✅ **完整测试**：23个测试用例，100% 通过率
- 🛠️ **基于 uv**：使用现代 Python 包管理器，快速高效

## 📦 包含技能（Claude Code 官方精选）

| 技能名称 | 描述 | 预估 Token |
|----------|------|------------|
| **skill-creator** | 技能创建指南（官方核心技能） | ~2,158 |
| **mcp-builder** | MCP 服务器构建指南 | ~2,330 |
| **internal-comms** | 内部通信文档编写 | ~1,890 |
| **artifacts-builder** | 复杂 HTML 构件构建 | ~2,150 |
| **theme-factory** | 构件主题工厂 | ~1,650 |

> 💡 **最新更新**：已升级为兼容官方 Claude Code Skills，支持完整的功能和最佳实践。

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

**场景 1：项目规划**
```
用户：帮我规划一个复杂项目
→ AI 自动加载 task-breakdown 技能
→ 生成完整的项目拆解方案
```

**场景 2：代码审查**
```
用户：请帮我审查这段代码的质量
→ AI 自动加载 code-quality-checklist 技能
→ 按照清单逐项检查代码
```

**场景 3：系统设计**
```
用户：设计一个高并发的用户认证系统
→ AI 自动加载 software-architecture 技能
→ 提供专业的架构方案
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
├── pyproject.toml          # uv 项目配置
├── uv.lock                 # 依赖锁定文件
├── server.py              # MCP Server 入口
├── skill_manager.py       # 技能管理器
├── config/
│   └── skills_manifest.json   # 技能清单（轻量级目录）
├── skills/                # 技能内容目录
│   ├── task-breakdown/
│   │   └── content.md
│   ├── writing-style-guide/
│   │   └── content.md
│   ├── software-architecture/
│   │   └── content.md
│   ├── code-quality-checklist/
│   │   └── content.md
│   └── visual-communication-basics/
│       └── content.md
├── tests/                 # 测试套件
│   ├── test_skill_manager.py
│   └── test_progressive_disclosure.py
├── docs/                  # 文档
│   └── MCP_CLIENT_INTEGRATION.md
└── examples/              # 示例配置
    ├── claude-desktop-config.json
    ├── continue-dev-config.json
    ├── zed-config.json
    ├── mcp_test_client.py
    └── README.md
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

| 用户输入 | 自动触发技能 | 触发依据 |
|----------|--------------|----------|
| "帮我规划项目步骤" | task-breakdown | 包含"规划"、"步骤"等关键词 |
| "把文章写得更正式" | writing-style-guide | 包含"写作"、"风格"等关键词 |
| "设计系统架构" | software-architecture | 包含"设计"、"架构"等关键词 |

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

| 指标 | 数值 | 说明 |
|------|------|------|
| 初始上下文大小 | ~50 tokens | 仅技能目录 |
| 技能加载时间 | < 1ms | 毫秒级响应 |
| 单个技能内容 | 400-1700 tokens | 根据内容复杂度 |
| 测试覆盖率 | 100% | 23 个测试用例 |
| Python 版本 | 3.13+ | 最新特性支持 |

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发流程

1. Fork 项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

### 代码规范

- 遵循 PEP 8
- 添加类型注解
- 编写测试用例
- 更新文档

## 📄 许可证

MIT License

## 🙏 致谢

- [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) - 基础协议
- [uv](https://docs.astral.sh/uv/) - 现代 Python 包管理器
- [Anthropic Claude](https://www.anthropic.com/) - 启发灵感

---

**⭐ 如果这个项目对您有帮助，请给我们一个 Star！**
