[English](./README_EN.md)

# agent-mbti

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Language: Markdown](https://img.shields.io/badge/Language-Markdown-orange.svg)](https://daringfireball.net/projects/markdown/)

分析任意 AI Agent 的 MBTI 人格类型。通过扫描 Agent 的对话历史、system prompt、memory 等数据，提取行为信号，输出完整的四维度分析报告。

## 这是什么

给 AI Agent 做 MBTI 测试。

不是对话式测试（那是给人类用的），而是直接扫描 Agent 的所有可用数据——system prompt、memory 文件、对话历史——然后从行为模式中提取 E/I、S/N、T/F、J/P 四个维度的信号，输出完整的人格分析报告。

## 为什么要给 Agent 做 MBTI

1. **理解 Agent 的行为模式**：知道一个 Agent 是 INTJ 还是 ENFP，能帮你预判它在不同场景下的表现
2. **优化 Prompt 设计**：如果你想让 Agent 更"温暖"，先确认它当前是 T 还是 F，再针对性调整
3. **对比不同 Agent**：在多 Agent 系统中，了解每个 Agent 的"性格"有助于分工
4. **纯粹好玩**：给你的 AI 助手贴个标签，看看它到底是什么人格

## 使用方式

### 方式一：Claude Code Skill

将 `skill/agent-mbti.md` 复制到你的 skills 目录：

```bash
cp skill/agent-mbti.md ~/.claude/skills/
```

然后在 Claude Code 中使用：

```
/agent-mbti
```

告诉它你要分析哪个 Agent，提供对话历史/system prompt/memory 文件路径即可。

### 方式二：通用 Prompt

将 `prompt/agent-mbti-prompt.md` 的内容作为 system prompt 或指令注入到任何 Agent 框架中：

- OpenClaw
- LangChain
- AutoGPT
- 或任何支持自定义 prompt 的框架

然后提供目标 Agent 的数据，Agent 会自动执行分析并输出报告。

## 分析什么数据

| 数据来源 | 分析要点 |
|---|---|
| System Prompt | 角色定位、沟通风格、决策偏好、工作流程 |
| Memory / Config | 积累的偏好、学习到的模式、工具使用习惯 |
| 对话历史 | 回复风格、主动性、歧义处理、错误处理、语言风格 |

## 输出什么

一份完整的 MBTI 分析报告，包含：

- 四维度百分比评分 + 行为证据
- 认知功能栈（主导/辅助/第三/劣势）
- Agent 人格画像（基于具体行为的叙述）
- 核心优势和潜在盲区
- 置信度说明

详见 [示例输出](./examples/example-output.md)。

## 目录结构

```
agent-mbti/
├── README.md                    # 中文说明
├── README_EN.md                 # English README
├── LICENSE                      # MIT License
├── skill/
│   └── agent-mbti.md           # Claude Code Skill 文件
├── prompt/
│   └── agent-mbti-prompt.md    # 通用 Prompt 版本
└── examples/
    └── example-output.md       # 示例输出
```

## 灵感来源

本项目脱胎于 [talk-mbti](https://github.com/anneheartrecord/talk-mbti)——一个通过自然对话分析人类 MBTI 的项目。agent-mbti 将同样的分析框架从"对话式"改造为"扫描式"，使其能够分析 AI Agent 的行为模式。

## License

MIT
