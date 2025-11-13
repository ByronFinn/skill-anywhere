"""
Skill Manager - 技能管理器
负责管理技能清单和技能内容的加载
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional


class SkillManager:
    """技能管理器 - 负责管理技能清单和内容加载"""

    def __init__(self, config_dir: str = "config", skills_dir: str = "skills"):
        """
        初始化技能管理器

        Args:
            config_dir: 配置文件目录
            skills_dir: 技能内容目录
        """
        self.config_dir = Path(config_dir)
        self.skills_dir = Path(skills_dir)
        self.manifest_path = self.config_dir / "skills_manifest.json"
        self.manifest = self._load_manifest()

    def _load_manifest(self) -> Dict:
        """加载技能清单"""
        if not self.manifest_path.exists():
            raise FileNotFoundError(f"技能清单文件不存在: {self.manifest_path}")

        with open(self.manifest_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def get_skills_list(self) -> List[Dict]:
        """获取技能列表（轻量级）"""
        return self.manifest.get("skills", [])

    def get_skill_metadata(self, skill_name: str) -> Optional[Dict]:
        """获取技能元数据"""
        for skill in self.manifest.get("skills", []):
            if skill["name"] == skill_name:
                return skill
        return None

    def validate_skill_name(self, skill_name: str) -> bool:
        """验证技能名称是否有效"""
        skills = [s["name"] for s in self.manifest.get("skills", [])]
        return skill_name in skills

    def load_skill_content(self, skill_name: str) -> str:
        """加载技能完整内容"""
        # 验证技能名称
        if not self.validate_skill_name(skill_name):
            raise ValueError(f"无效的技能名称: {skill_name}")

        # 尝试加载官方skill格式 (SKILL.md)
        skill_path = self.skills_dir / skill_name / "SKILL.md"

        # 如果不存在，尝试旧格式 (content.md)
        if not skill_path.exists():
            skill_path = self.skills_dir / skill_name / "content.md"

        if not skill_path.exists():
            raise FileNotFoundError(f"技能内容文件不存在: {skill_path}")

        with open(skill_path, 'r', encoding='utf-8') as f:
            return f.read()

    def get_skill_stats(self, skill_name: str) -> Dict:
        """获取技能统计信息（token数等）"""
        try:
            content = self.load_skill_content(skill_name)
            metadata = self.get_skill_metadata(skill_name)

            return {
                "name": skill_name,
                "title": metadata.get("title", skill_name) if metadata else skill_name,
                "content_length": len(content),
                "estimated_tokens": len(content.split()) * 1.3,  # 粗略估算
                "line_count": len(content.splitlines())
            }
        except Exception as e:
            return {
                "name": skill_name,
                "error": str(e)
            }

    def get_all_skills_stats(self) -> List[Dict]:
        """获取所有技能的统计信息"""
        return [self.get_skill_stats(s["name"]) for s in self.get_skills_list()]
