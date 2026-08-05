import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PublicPrivacyContractTests(unittest.TestCase):
    def test_resume_starts_uninitialized_and_is_the_only_resume_store(self):
        resume = (ROOT / "references" / "resume.md").read_text(encoding="utf-8")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        expected_resume = """# 最新版简历事实库

> 状态：未初始化

当前尚未保存简历。

首次使用 JobFit 时，请用户上传一份完整简历。成功提取后，用结构化的最新版简历整体覆盖本文件；以后只有用户上传新简历时才替换，并且始终只保留这一份，不保存历史版本。
"""

        self.assertEqual(expected_resume, resume)
        self.assertIn("目录内始终只保留这一份简历事实库", skill)

    def test_jd_is_used_only_for_the_current_request_and_never_persisted(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("JD 只在当前请求中使用", skill)
        self.assertIn("不写入文件", skill)
        self.assertIn("不保存历史", skill)

if __name__ == "__main__":
    unittest.main()
