[中文](./README.md)

# agent-mbti

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Language: Markdown](https://img.shields.io/badge/Language-Markdown-orange.svg)](https://daringfireball.net/projects/markdown/)

Analyze the MBTI personality type of any AI Agent. Scans conversation history, system prompts, and memory files to extract behavioral signals and generate a complete four-dimension analysis report.

## What Is This

MBTI testing for AI Agents.

Not a conversational test (that's for humans), but a direct scan of all available Agent data — system prompts, memory files, conversation history — extracting E/I, S/N, T/F, J/P signals from behavioral patterns and outputting a full personality analysis report.

## Why MBTI for Agents

1. **Understand Agent behavior patterns**: Knowing whether an Agent is INTJ or ENFP helps predict its performance in different scenarios
2. **Optimize Prompt design**: If you want an Agent to be "warmer", first confirm whether it's currently T or F, then adjust accordingly
3. **Compare different Agents**: In multi-Agent systems, understanding each Agent's "personality" helps with task allocation
4. **Just for fun**: Label your AI assistant and see what personality it has

## Usage

### Option 1: Claude Code Skill

Copy `skill/agent-mbti.md` to your skills directory:

```bash
cp skill/agent-mbti.md ~/.claude/skills/
```

Then use in Claude Code:

```
/agent-mbti
```

Tell it which Agent to analyze and provide conversation history/system prompt/memory file paths.

### Option 2: Universal Prompt

Use the content of `prompt/agent-mbti-prompt.md` as a system prompt or instruction injection in any Agent framework:

- OpenClaw
- LangChain
- AutoGPT
- Or any framework that supports custom prompts

Then provide the target Agent's data, and the Agent will automatically perform the analysis and output a report.

## What Data Is Analyzed

| Data Source | Analysis Focus |
|---|---|
| System Prompt | Role positioning, communication style, decision preferences, workflow |
| Memory / Config | Accumulated preferences, learned patterns, tool usage habits |
| Conversation History | Reply style, proactiveness, ambiguity handling, error handling, tone |

## What's the Output

A complete MBTI analysis report containing:

- Four-dimension percentage scores + behavioral evidence
- Cognitive function stack (dominant/auxiliary/tertiary/inferior)
- Agent personality portrait (narrative based on concrete behavior)
- Core strengths and potential blind spots
- Confidence notes

See [example output](./examples/example-output.md).

## Directory Structure

```
agent-mbti/
├── README.md                    # Chinese README
├── README_EN.md                 # English README
├── LICENSE                      # MIT License
├── skill/
│   └── agent-mbti.md           # Claude Code Skill file
├── prompt/
│   └── agent-mbti-prompt.md    # Universal Prompt version
└── examples/
    └── example-output.md       # Example output
```

## Inspiration

This project is derived from [talk-mbti](https://github.com/anneheartrecord/talk-mbti) — a project that analyzes human MBTI through natural conversation. agent-mbti transforms the same analysis framework from "conversational" to "scanning", enabling it to analyze AI Agent behavioral patterns.

## License

MIT
