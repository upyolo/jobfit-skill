import unittest

from scripts.validate_greeting import validate_greeting


class ValidateGreetingTests(unittest.TestCase):
    def test_accepts_targeted_greeting(self):
        text = (
            "您好，我独立完成库存管理小程序，从需求拆解、流程与原型设计到PRD、测试和上线，"
            "这套实践能支持岗位所需的需求分析与产品交付。期待与您进一步沟通。"
        )
        result = validate_greeting(text, selected_experiences=1)
        self.assertTrue(result["valid"], result["errors"])

    def test_rejects_over_limit(self):
        text = "需求分析" * 50 + "期待与您进一步沟通。"
        result = validate_greeting(text)
        self.assertFalse(result["valid"])
        self.assertTrue(any("200" in item for item in result["errors"]))

    def test_rejects_wrong_ending(self):
        result = validate_greeting("我做过需求分析和产品测试，希望有机会交流。")
        self.assertFalse(result["valid"])
        self.assertTrue(any("结尾" in item for item in result["errors"]))

    def test_rejects_generic_opening_even_after_polite_greeting(self):
        for text in (
            "您好，看到您在招聘产品助理，我做过产品项目。期待与您进一步沟通。",
            "您好，我对贵司的岗位非常感兴趣。期待与您进一步沟通。",
        ):
            with self.subTest(text=text):
                result = validate_greeting(text)
                self.assertFalse(result["valid"])

    def test_rejects_unsupported_seniority_language(self):
        result = validate_greeting("我拥有多年产品经验，能够胜任岗位。期待与您进一步沟通。")
        self.assertFalse(result["valid"])
        self.assertTrue(any("资历" in item for item in result["errors"]))

    def test_rejects_experience_count_outside_one_or_two(self):
        for count in (0, 3):
            with self.subTest(count=count):
                result = validate_greeting(
                    "我完成过需求分析、原型与功能测试。期待与您进一步沟通。",
                    selected_experiences=count,
                )
                self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
