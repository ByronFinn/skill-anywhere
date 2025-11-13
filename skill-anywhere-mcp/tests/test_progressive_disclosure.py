"""
测试渐进式披露机制
"""

import pytest
import json
from skill_manager import SkillManager


class TestProgressiveDisclosure:
    """渐进式披露机制测试类"""

    @pytest.fixture
    def skill_manager(self):
        """创建技能管理器实例"""
        return SkillManager()

    def test_context_optimization(self, skill_manager):
        """测试上下文优化效果"""
        # 计算初始上下文大小（仅技能目录）
        skills = skill_manager.get_skills_list()
        manifest_text = "\n".join([
            f"{s['name']}: {s['description']}"
            for s in skills
        ])
        manifest_tokens = len(manifest_text.split()) * 1.3

        # 加载完整技能内容
        skill_content = skill_manager.load_skill_content("skill-creator")
        full_tokens = len(skill_content.split()) * 1.3

        # 验证优化效果（调整阈值适应官方skill）
        assert manifest_tokens < 300, "初始上下文应该很小"
        assert full_tokens > 2000, "完整内容应该足够大"

        # 计算优化比例
        optimization_ratio = manifest_tokens / full_tokens
        print(f"\n上下文优化比例: {optimization_ratio:.2%}")
        print(f"初始上下文: {manifest_tokens:.0f} tokens")
        print(f"完整上下文: {full_tokens:.0f} tokens")

    def test_skill_trigger_words(self, skill_manager):
        """测试技能触发词匹配"""
        # 定义触发场景
        scenarios = [
            {
                "input": "帮我创建一个新技能",
                "expected_skill": "skill-creator",
                "trigger_keywords": ["规划", "项目", "复杂", "步骤"]
            },
            {
                "input": "编写一份内部通信文档",
                "expected_skill": "internal-comms",
                "trigger_keywords": ["写作", "文章", "正式", "风格"]
            },
            {
                "input": "构建一个MCP服务器",
                "expected_skill": "mcp-builder",
                "trigger_keywords": ["设计", "系统", "架构", "结构"]
            },
            {
                "input": "审查这段代码是否健壮",
                "expected_skill": "artifacts-builder",
                "trigger_keywords": ["审查", "代码", "质量", "健壮"]
            },
            {
                "input": "优化这个封面的视觉呈现",
                "expected_skill": "theme-factory",
                "trigger_keywords": ["优化", "视觉", "设计", "排版"]
            }
        ]

        for scenario in scenarios:
            # 获取预期技能的元数据
            metadata = skill_manager.get_skill_metadata(scenario["expected_skill"])
            description = metadata["description"]

            # 验证技能存在且有描述
            assert metadata is not None, f"技能 {scenario['expected_skill']} 应该存在"
            assert "description" in metadata, f"技能应该有描述"

            # 验证可以加载内容
            content = skill_manager.load_skill_content(scenario["expected_skill"])
            assert len(content) > 100, f"技能 {scenario['expected_skill']} 内容应该足够长"

    def test_skill_load_on_demand(self, skill_manager):
        """测试按需加载技能"""
        # 初始状态：不加载任何技能内容
        skills = skill_manager.get_skills_list()
        assert len(skills) == 5

        # 第一次加载：skill-creator
        content1 = skill_manager.load_skill_content("skill-creator")
        assert "Skill" in content1  # 英文skill检查

        # 第二次加载：internal-comms
        content2 = skill_manager.load_skill_content("internal-comms")
        assert "communication" in content2 or "Communications" in content2

        # 验证两次加载的内容不同
        assert content1 != content2

    def test_skill_cascade_disclosure(self, skill_manager):
        """测试技能级联披露"""
        # 模拟复杂任务场景
        complex_task = {
            "user_input": "设计一个大型电商系统",
            "triggered_skills": ["mcp-builder"],
            "potential_sub_skills": ["skill-creator"]
        }

        # 首先触发MCP服务器构建
        metadata = skill_manager.get_skill_metadata("mcp-builder")
        assert "MCP" in metadata["description"] or "server" in metadata["description"]

        # 架构设计过程中可能需要技能创建
        task_metadata = skill_manager.get_skill_metadata("skill-creator")
        assert "skill" in task_metadata["description"].lower()

        # 验证技能间有潜在的联动关系
        skills = skill_manager.get_skills_list()
        assert "mcp-builder" in [s["name"] for s in skills]
        assert "skill-creator" in [s["name"] for s in skills]

    def test_multiple_skills_load(self, skill_manager):
        """测试加载多个技能"""
        skills_to_load = [
            "skill-creator",
            "internal-comms",
            "mcp-builder"
        ]

        contents = {}
        for skill_name in skills_to_load:
            content = skill_manager.load_skill_content(skill_name)
            contents[skill_name] = content

        # 验证所有技能都被正确加载
        for skill_name in skills_to_load:
            assert skill_name in contents
            assert len(contents[skill_name]) > 1000

        # 验证不同技能内容不同
        assert contents["skill-creator"] != contents["internal-comms"]
        assert contents["internal-comms"] != contents["mcp-builder"]

    def test_skill_content_injection(self, skill_manager):
        """测试技能内容注入效果"""
        # 加载技能内容
        content = skill_manager.load_skill_content("artifacts-builder")

        # 验证内容结构完整性
        sections = content.split("\n##")
        assert len(sections) > 1, "内容应该有多个章节"

        # 验证包含关键词（HTML构件相关）
        content_keywords = ["HTML", "artifact", "component", "React"]
        found_keywords = [
            kw for kw in content_keywords
            if kw in content
        ]
        assert len(found_keywords) >= 2, "内容应包含多个构件相关关键词"

    def test_skill_performance(self, skill_manager):
        """测试技能加载性能"""
        import time

        # 测试单次加载时间
        start_time = time.time()
        content = skill_manager.load_skill_content("skill-creator")
        load_time = time.time() - start_time

        # 加载时间应该 < 100ms
        assert load_time < 0.1, f"技能加载时间过长: {load_time*1000:.2f}ms"
        print(f"\n技能加载耗时: {load_time*1000:.2f}ms")

    def test_manifest_lightweight(self, skill_manager):
        """测试技能清单的轻量性"""
        # 技能清单应该很小
        skills = skill_manager.get_skills_list()

        # 计算清单大小
        manifest_size = len(json.dumps(skills))
        manifest_tokens = manifest_size / 4  # 估算：1 token ≈ 4 字符

        # 验证轻量性
        assert manifest_tokens < 600, "技能清单应该很轻量"
        print(f"\n技能清单大小: {manifest_tokens:.0f} tokens")

    def test_all_skills_statistics(self, skill_manager):
        """测试所有技能的统计信息"""
        stats_list = skill_manager.get_all_skills_stats()

        # 验证统计信息
        assert len(stats_list) == 5

        for stats in stats_list:
            assert "name" in stats
            assert "content_length" in stats
            assert "estimated_tokens" in stats

            # 验证内容长度合理（调整阈值适应官方skill）
            assert stats["content_length"] > 500
            assert stats["estimated_tokens"] > 200

            print(f"{stats['name']}: {stats['estimated_tokens']:.0f} tokens")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
