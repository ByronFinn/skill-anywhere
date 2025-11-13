#!/usr/bin/env python3
"""
MCP Skill Scheduler Server
实现渐进式技能加载机制（Progressive Disclosure Mechanism）

该服务器提供单一工具 `load_skill`，允许AI模型根据任务需求
动态加载专业技能内容，实现上下文的高效管理。
"""

import asyncio
from typing import List

import mcp.server.stdio
import mcp.types as types
from mcp.server.lowlevel import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server

from skill_manager import SkillManager

# 初始化MCP Server
app = Server("skill-scheduler")

# 初始化技能管理器
skill_manager = SkillManager()


@app.list_tools()
async def handle_list_tools() -> List[types.Tool]:
    """
    返回工具列表（仅技能调度器）
    提供轻量级技能目录供模型参考
    """
    skills = skill_manager.get_skills_list()

    # 构建技能描述文本
    skills_description = (
        "根据需求动态加载专业技能内容。当前可用技能：\n\n"
        + "\n".join([f"• {s['name']}: {s['description']}" for s in skills])
        + "\n\n"
        + "💡 使用方法：在需要时调用 load_skill 并指定 skill_name 参数"
    )

    return [
        types.Tool(
            name="load_skill",
            description=skills_description,
            inputSchema={
                "type": "object",
                "properties": {
                    "skill_name": {
                        "type": "string",
                        "description": "要加载的技能名称",
                        "enum": [s["name"] for s in skills],
                    }
                },
                "required": ["skill_name"],
            },
        )
    ]


@app.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> List[types.TextContent]:
    """
    处理技能加载请求
    """
    if name != "load_skill":
        return [types.TextContent(type="text", text=f"❌ 未知工具: {name}")]

    skill_name = arguments.get("skill_name")
    if not skill_name:
        return [types.TextContent(type="text", text="❌ 缺少必需参数: skill_name")]

    try:
        # 加载技能内容
        content = skill_manager.load_skill_content(skill_name)
        metadata = skill_manager.get_skill_metadata(skill_name)

        # 获取技能统计信息
        stats = skill_manager.get_skill_stats(skill_name)

        # 构建响应
        response_text = f"""## 📚 技能已加载：{metadata.get("title", skill_name) if metadata else skill_name}

{content}

---

**技能信息**：
- 名称：{skill_name}
- 预估 Token 数：{stats.get("estimated_tokens", 0):.0f}
- 内容长度：{stats.get("content_length", 0)} 字符

💡 此技能内容已注入上下文，您可以将其作为专业知识库使用。"""

        return [types.TextContent(type="text", text=response_text)]

    except ValueError as e:
        return [types.TextContent(type="text", text=f"❌ 技能验证失败: {str(e)}")]
    except FileNotFoundError as e:
        return [types.TextContent(type="text", text=f"❌ 技能文件不存在: {str(e)}")]
    except Exception as e:
        return [types.TextContent(type="text", text=f"❌ 加载技能失败: {str(e)}")]


async def main():
    """
    主函数 - 启动MCP服务器
    """
    # 创建通知选项
    from mcp.server.lowlevel.server import NotificationOptions

    # 使用stdio传输
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="skill-scheduler",
                server_version="1.0.0",
                capabilities=app.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    print("🚀 启动 Skill Scheduler MCP Server...")
    asyncio.run(main())
