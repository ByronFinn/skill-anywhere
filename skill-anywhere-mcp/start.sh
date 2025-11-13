#!/bin/bash

# Skill Anywhere MCP 快速启动脚本

echo "🚀 Skill Anywhere MCP - 渐进式技能加载机制"
echo "=============================================="
echo ""

# 检查 uv 是否安装
if ! command -v uv &> /dev/null; then
    echo "❌ uv 未安装"
    echo "请先安装 uv: https://docs.astral.sh/uv/"
    exit 1
fi

echo "✅ uv 已安装"
echo ""

# 检查依赖
echo "📦 同步依赖..."
uv sync

# 运行测试
echo ""
echo "🧪 运行测试..."
uv run pytest tests/ -v

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 所有测试通过！"
    echo ""
    echo "🚀 启动服务器..."
    echo ""
    echo "按 Ctrl+C 停止服务器"
    echo ""
    uv run python server.py
else
    echo ""
    echo "❌ 测试失败，请检查错误信息"
    exit 1
fi
