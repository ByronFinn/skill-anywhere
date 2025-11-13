"""
测试技能管理器功能
"""

import pytest
import json
from pathlib import Path
from skill_manager import SkillManager


class TestSkillManager:
    """技能管理器测试类"""

    @pytest.fixture
    def skill_manager(self):
        """创建技能管理器实例"""
        return SkillManager()

    def test_skill_manager_initialization(self, skill_manager):
        """测试技能管理器初始化"""
        assert skill_manager is not None
        assert skill_manager.manifest_path.exists()
        assert skill_manager.skills_dir.exists()

    def test_load_manifest(self, skill_manager):
        """测试加载技能清单"""
        manifest = skill_manager.manifest
        assert "skills" in manifest
        assert len(manifest["skills"]) == 5

    def test_get_skills_list(self, skill_manager):
        """测试获取技能列表"""
        skills = skill_manager.get_skills_list()
        assert isinstance(skills, list)
        assert len(skills) == 5

        # 验证技能名称
        skill_names = [s["name"] for s in skills]
        expected_names = [
            "skill-creator",
            "mcp-builder",
            "internal-comms",
            "artifacts-builder",
            "theme-factory"
        ]
        assert skill_names == expected_names

    def test_get_skill_metadata(self, skill_manager):
        """测试获取技能元数据"""
        metadata = skill_manager.get_skill_metadata("skill-creator")
        assert metadata is not None
        assert metadata["name"] == "skill-creator"
        assert "title" in metadata
        assert "description" in metadata

    def test_validate_skill_name_valid(self, skill_manager):
        """测试验证有效技能名称"""
        assert skill_manager.validate_skill_name("skill-creator") is True
        assert skill_manager.validate_skill_name("internal-comms") is True

    def test_validate_skill_name_invalid(self, skill_manager):
        """测试验证无效技能名称"""
        assert skill_manager.validate_skill_name("invalid-skill") is False
        assert skill_manager.validate_skill_name("") is False
        assert skill_manager.validate_skill_name(None) is False

    def test_load_skill_content_success(self, skill_manager):
        """测试成功加载技能内容"""
        content = skill_manager.load_skill_content("skill-creator")
        assert isinstance(content, str)
        assert len(content) > 1000  # 内容应足够长
        assert "Skill Creator" in content  # 包含关键词

    def test_load_skill_content_invalid_name(self, skill_manager):
        """测试加载无效技能名称的内容"""
        with pytest.raises(ValueError, match="无效的技能名称"):
            skill_manager.load_skill_content("non-existent-skill")

    def test_load_skill_content_file_not_found(self, skill_manager):
        """测试加载不存在的技能文件"""
        # 临时修改skills_dir指向不存在的目录
        original_skills_dir = skill_manager.skills_dir
        skill_manager.skills_dir = Path("/non/existent/path")

        with pytest.raises(FileNotFoundError):
            skill_manager.load_skill_content("skill-creator")

        # 恢复
        skill_manager.skills_dir = original_skills_dir

    def test_get_skill_stats_success(self, skill_manager):
        """测试获取技能统计信息（成功案例）"""
        stats = skill_manager.get_skill_stats("skill-creator")
        assert "name" in stats
        assert "content_length" in stats
        assert "estimated_tokens" in stats
        assert "line_count" in stats
        assert stats["name"] == "skill-creator"
        assert stats["content_length"] > 0
        assert stats["estimated_tokens"] > 0
        assert stats["line_count"] > 0

    def test_get_all_skills_stats(self, skill_manager):
        """测试获取所有技能统计信息"""
        all_stats = skill_manager.get_all_skills_stats()
        assert isinstance(all_stats, list)
        assert len(all_stats) == 5

        # 验证每个技能都有统计信息
        for stats in all_stats:
            assert "name" in stats
            assert "content_length" in stats

    def test_manifest_content_structure(self, skill_manager):
        """测试技能清单内容结构"""
        manifest = skill_manager.manifest
        skills = manifest["skills"]

        for skill in skills:
            # 检查必需字段
            assert "name" in skill
            assert "title" in skill
            assert "description" in skill
            assert "tags" in skill
            assert "version" in skill

            # 验证字段类型
            assert isinstance(skill["name"], str)
            assert isinstance(skill["title"], str)
            assert isinstance(skill["description"], str)
            assert isinstance(skill["tags"], list)
            assert isinstance(skill["version"], str)

    def test_skill_content_quality(self, skill_manager):
        """测试技能内容质量"""
        skills = skill_manager.get_skills_list()

        for skill in skills:
            skill_name = skill["name"]
            content = skill_manager.load_skill_content(skill_name)

            # 内容质量检查
            assert len(content) > 1000, f"{skill_name} 内容过短"
            assert "\n" in content, f"{skill_name} 缺少换行"
            assert "#" in content or "##" in content, f"{skill_name} 缺少标题"

    def test_skill_token_estimation(self, skill_manager):
        """测试Token估算"""
        stats = skill_manager.get_skill_stats("skill-creator")

        # 验证估算Token数在合理范围内（词数 × 1.3）
        estimated = stats["estimated_tokens"]
        content = skill_manager.load_skill_content("skill-creator")

        # 实际词数 × 1.3
        actual_word_count = len(content.split())
        expected_tokens = actual_word_count * 1.3

        # 验证估算准确（允许微小差异）
        assert abs(estimated - expected_tokens) < 1, \
            f"Token估算错误: 期望 {expected_tokens}, 实际 {estimated}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
