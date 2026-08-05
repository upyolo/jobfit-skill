#!/usr/bin/env python3
"""Validate hard constraints for a JobFit recruiter greeting."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


FIXED_ENDING = "期待与您进一步沟通。"
FORBIDDEN_OPENINGS = (
    "你好",
    "HR好",
    "招聘官好",
    "招聘老师好",
    "看到您",
    "我对贵司",
    "我对这个岗位",
    "我对该岗位",
    "看到贵司",
    "看到这个岗位",
    "应聘贵司",
)
UNSUPPORTED_SENIORITY = (
    re.compile(r"多年.{0,8}经验"),
    re.compile(r"丰富.{0,8}经验"),
    re.compile(r"资深"),
    re.compile(r"深耕"),
    re.compile(r"\d+(?:\.\d+)?\s*年以上(?:工作|从业|产品|运营|咨询)?经验"),
)


def visible_char_count(text: str) -> int:
    """Count non-whitespace characters, matching the skill's visible-length rule."""
    return len(re.sub(r"\s+", "", text))


def validate_greeting(
    text: str,
    *,
    selected_experiences: int | None = None,
    max_chars: int = 200,
) -> dict[str, object]:
    errors: list[str] = []
    stripped = text.strip()
    char_count = visible_char_count(stripped)

    if not stripped:
        errors.append("打招呼语不能为空。")
    if char_count > max_chars:
        errors.append(f"打招呼语超过{max_chars}个可见字符（当前{char_count}个）。")
    if stripped and not stripped.endswith(FIXED_ENDING):
        errors.append(f"必须以“{FIXED_ENDING}”结尾。")
    content_start = re.sub(r"^您好[，,、：:\s]*", "", stripped)
    if any(content_start.startswith(opening) for opening in FORBIDDEN_OPENINGS):
        errors.append("称呼后包含岗位复述或泛化求职表达，应直接进入相关经历或证据。")

    seniority_hits = [
        pattern.pattern for pattern in UNSUPPORTED_SENIORITY if pattern.search(stripped)
    ]
    if seniority_hits:
        errors.append("存在未经简历事实支持的资历或年限表达。")

    if selected_experiences is not None and selected_experiences not in (1, 2):
        errors.append("打招呼语只能选择1至2段最相关经历。")

    return {
        "valid": not errors,
        "errors": errors,
        "char_count": char_count,
        "max_chars": max_chars,
        "fixed_ending": FIXED_ENDING,
        "semantic_checks_required": [
            "是否仅使用最新版简历中的事实",
            "您好之后是否立即进入最有证明力的事实证据",
            "是否建立经历—能力—JD要求的联系",
            "是否根据当前JD重新选择能力、经历和证据重点",
            "删除JD后是否仍能适用于多数岗位",
        ],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--text", help="直接提供打招呼语")
    source.add_argument("--file", type=Path, help="从UTF-8文本文件读取")
    parser.add_argument("--selected-experiences", type=int)
    parser.add_argument("--max-chars", type=int, default=200)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.text is not None:
        text = args.text
    elif args.file is not None:
        text = args.file.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    result = validate_greeting(
        text,
        selected_experiences=args.selected_experiences,
        max_chars=args.max_chars,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
