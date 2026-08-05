# JobFit

JobFit 是一个面向求职场景的 Agent Skill。它根据招聘 JD 与用户保存的唯一最新版简历，评估岗位能力匹配度，并生成基于真实经历的招聘平台打招呼语。

## 功能

- 按岗位实际工作评估能力匹配度，而不是只做关键词重合。
- 将学历、专业、年限、地点、语言和证书等招聘条件单独提醒。
- 根据匹配分决定是否生成打招呼语。
- 对打招呼语执行长度、结尾、经历数量和夸大表达检查。
- 只给会实质影响当前岗位判断的简历或项目建议。

每次收到有效 JD 后固定输出五部分：匹配结论、评分依据、招聘条件提醒、打招呼语、简历或项目建议。

## 仓库结构

可安装的 Skill 位于 [`skills/jobfit`](skills/jobfit)。`README.md` 与许可证位于仓库根目录，不属于 Skill 运行时文件。

## 安装

将 `skills/jobfit` 目录复制到你的 Agent Skills 目录，并确保安装后的目录名为 `jobfit`。不同客户端的 Skills 目录可能不同，请以相应客户端文档为准。

安装完成后，通过 `$jobfit` 调用。

## 使用

首次使用时先提供一份完整简历。成功读取后，JobFit 会将其保存为唯一最新版简历。之后提供招聘 JD 文本或截图即可开始分析。

示例：

```text
使用 $jobfit 分析这份 JD。
```

## 隐私说明

- 公开版本不包含任何真实简历，`references/resume.md` 初始状态为空。
- 用户提供简历后，内容会写入本地 Skill 目录中的 `references/resume.md`。
- JD、岗位截图、岗位分析和历史岗位不写入文件。
- 不要公开、提交或转发使用后的 Skill 副本，除非已经将 `references/resume.md` 恢复为未初始化模板。

## 测试

```bash
cd skills/jobfit
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

## 适用边界

JobFit 根据简历中已有证据判断岗位能力匹配，不保证获得面试或录用。缺少简历证据不等于用户不具备相关能力，输出中的置信度用于说明判断可靠性。

## License

[MIT](LICENSE)
