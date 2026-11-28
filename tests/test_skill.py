from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "task-breakdown" / "SKILL.md"
OPENAI_YAML = ROOT / "skills" / "task-breakdown" / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


class TaskBreakdownSkillTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.openai_yaml = OPENAI_YAML.read_text(encoding="utf-8")

    def test_frontmatter_is_discoverable(self):
        self.assertRegex(self.skill, r"(?m)^name: task-breakdown$")
        self.assertRegex(self.skill, r"(?m)^description: Use when .+")
        self.assertNotIn("TODO", self.skill)

    def test_output_contract_prevents_overwhelming_lists(self):
        for phrase in (
            "Start now",
            "3-7 top-level steps",
            "12 visible leaf actions",
            "count every `- [ ]` line",
            "observable completion signal",
            "progressive disclosure",
        ):
            self.assertIn(phrase, self.skill)

    def test_breakdown_level_contract_is_complete(self):
        levels = re.findall(r"(?m)^\| [1-5] \|", self.skill)
        self.assertEqual(5, len(levels))
        self.assertIn("Higher levels increase depth, not visible list length", self.skill)

    def test_uncertainty_and_safety_are_explicit(self):
        for phrase in (
            "Label assumptions",
            "estimates as ranges",
            "plan-only",
            "explicit authorization",
            "Do not save, send, deploy, purchase, delete, or change external state",
        ):
            self.assertIn(phrase, self.skill)

    def test_ui_metadata_invokes_the_skill(self):
        self.assertIn('display_name: "Task Breakdown"', self.openai_yaml)
        self.assertIn("$task-breakdown", self.openai_yaml)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", self.skill)
        self.assertLessEqual(len(words), 650)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_readmes_and_license_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_inspiration_is_attributed_without_claiming_affiliation(self):
        for path in (README, README_KO):
            text = path.read_text(encoding="utf-8")
            self.assertIn("https://goblin.tools/ToDo", text)
            self.assertIn("not affiliated", text.lower())

    def test_installation_uses_the_robfold_repository(self):
        for path in (README, README_KO):
            text = path.read_text(encoding="utf-8")
            self.assertIn("https://github.com/robfold/task-breakdown.git", text)

    def test_public_files_do_not_leak_private_lanes(self):
        forbidden = re.compile(
            "/" + r"Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)

    def test_license_is_mit_and_rob_owned(self):
        text = LICENSE.read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Rob", text)


if __name__ == "__main__":
    unittest.main()
