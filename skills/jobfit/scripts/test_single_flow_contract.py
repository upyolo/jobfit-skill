import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SingleFlowContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.runtime_docs = "\n".join(
            path.read_text(encoding="utf-8")
            for path in [ROOT / "SKILL.md", *(ROOT / "references").glob("*.md")]
        )

    def test_any_jd_invocation_outputs_all_five_sections(self):
        self.assertIn("只要调用 JobFit 并提供有效 JD", self.skill)
        self.assertIn("始终输出完整五部分", self.skill)

    def test_greeting_only_wording_does_not_narrow_output(self):
        self.assertIn("生成打招呼语", self.skill)
        self.assertIn("不能缩减为只输出打招呼语", self.skill)

    def test_skill_has_no_alternate_output_mode(self):
        self.assertNotIn("## 深度模式", self.skill)
        self.assertNotIn("用户要求详细分析时", self.runtime_docs)

    def test_missing_input_responses_are_explicit(self):
        self.assertIn("请先提供简历", self.skill)
        self.assertIn("请先提供需要分析的岗位 JD", self.skill)


if __name__ == "__main__":
    unittest.main()
