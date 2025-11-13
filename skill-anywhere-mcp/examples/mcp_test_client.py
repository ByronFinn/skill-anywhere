#!/usr/bin/env python3
"""
MCP 客户端测试脚本
演示如何与 MCP Server 通信
"""

import asyncio
import json
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_mcp_connection():
    """测试 MCP 连接和基本功能"""

    print("🔌 正在连接到 MCP 服务器...")
    print("=" * 50)

    # MCP 服务器配置
    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"]
    )

    try:
        # 建立连接
        async with stdio_client(server_params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                print("✅ 连接成功！\n")

                # 1. 初始化连接
                print("1️⃣ 初始化连接...")
                result = await session.initialize()
                print(f"   服务器名称: {result.name}")
                print(f"   服务器版本: {result.version}\n")

                # 2. 列出可用工具
                print("2️⃣ 获取工具列表...")
                tools = await session.list_tools()
                print(f"   找到 {len(tools.tools)} 个工具：")
                for tool in tools.tools:
                    print(f"   - {tool.name}: {tool.description[:60]}...")
                print()

                # 3. 测试调用 load_skill 工具
                print("3️⃣ 测试工具调用...")
                print("   调用 load_skill('task-breakdown')...")

                call_result = await session.call_tool(
                    "load_skill",
                    {"skill_name": "task-breakdown"}
                )

                if call_result.content:
                    content = call_result.content[0]
                    if hasattr(content, 'text'):
                        text = content.text
                        # 显示部分内容（前300字符）
                        print(f"\n   📖 技能内容（前300字符）：")
                        print("   " + "─" * 46)
                        print(f"   {text[:300]}...")
                        print("   " + "─" * 46)
                        print(f"\n   ✅ 成功加载技能，内容长度: {len(text)} 字符\n")

                # 4. 测试调用其他技能
                print("4️⃣ 测试其他技能...")
                skills_to_test = [
                    ("writing-style-guide", "写作风格指南"),
                    ("software-architecture", "软件架构设计"),
                ]

                for skill_name, skill_title in skills_to_test:
                    try:
                        result = await session.call_tool(
                            "load_skill",
                            {"skill_name": skill_name}
                        )
                        if result.content:
                            content = result.content[0]
                            if hasattr(content, 'text'):
                                print(f"   ✅ {skill_title}: {len(content.text)} 字符")
                    except Exception as e:
                        print(f"   ❌ {skill_title}: {e}")

                print("\n" + "=" * 50)
                print("🎉 测试完成！MCP 服务器工作正常。")

    except Exception as e:
        print(f"\n❌ 连接失败：{e}")
        print("\n请确保：")
        print("1. 项目路径正确")
        print("2. uv 已安装")
        print("3. 依赖已同步：uv sync")


async def demo_conversation_flow():
    """演示完整的对话流程"""

    print("\n\n💬 模拟对话流程演示")
    print("=" * 50)
    print("场景：用户说'帮我规划一个复杂项目'\n")

    # 用户输入
    user_input = "帮我规划一个复杂项目"

    print(f"👤 用户：{user_input}")
    print("\n🤖 AI 模型思考过程：")
    print("   1. 识别到用户需要规划项目")
    print("   2. 查看可用技能...")
    print("   3. 匹配到 'task-breakdown' 技能")
    print("   4. 调用 load_skill 工具")
    print("   5. 加载技能内容到上下文")
    print("   6. 使用技能知识生成回答")

    print("\n📋 技能清单：")
    print("   - task-breakdown: 将复杂任务拆解为可执行步骤的结构化方法")
    print("   - writing-style-guide: 写作风格规范...")
    print("   - software-architecture: 常见架构模式...")
    print("   - code-quality-checklist: 代码质量审查流程...")
    print("   - visual-communication-basics: 视觉传达原则...")

    print("\n✅ AI 模型选择：task-breakdown（因为描述匹配）")

    print("\n📝 使用技能内容生成回答：")
    print("   '我将帮您规划这个复杂项目。首先，我们需要将项目'\n")


async def main():
    """主函数"""

    # 检查项目路径
    if not Path("server.py").exists():
        print("❌ 错误：未找到 server.py")
        print("请在 skill-anywhere-mcp 目录下运行此脚本")
        return

    # 询问用户要运行的测试
    print("🚀 Skill Anywhere MCP - 连接测试")
    print("=" * 50)
    print("\n选择要运行的测试：")
    print("1. 连接测试（测试 MCP 服务器基本功能）")
    print("2. 对话流程演示（展示 AI 如何使用技能）")
    print("3. 全部运行")

    choice = input("\n请选择 (1-3): ").strip()

    if choice in ["1", "3"]:
        await test_mcp_connection()

    if choice in ["2", "3"]:
        await demo_conversation_flow()

    print("\n感谢使用！")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 退出测试")
    except Exception as e:
        print(f"\n❌ 发生错误：{e}")
        import traceback
        traceback.print_exc()
