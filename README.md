[English](./README_EN.md)

# skill-codex

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Skills](https://img.shields.io/badge/skills-11-8A63D2.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-marketplace-8A63D2.svg)
![Shell](https://img.shields.io/badge/shell-bash-green.svg)
![Python](https://img.shields.io/badge/python-3.x-blue.svg)

我开源的 Claude Code skill 合集。codex 是「汇编成册的知识集」，这里把我写过的 11 个 skill 收成一册，按主题分组，既能整册作为插件市场安装，也能单取某一个用。

## 安装

作为插件市场添加（一次拿到全部）：

```
/plugin marketplace add anneheartrecord/skill-codex
/plugin install content-knowledge@skill-codex     # 按需安装某一组
```

或者只取单个 skill：

```bash
git clone https://github.com/anneheartrecord/skill-codex.git
cp -r skill-codex/skills/florilegium ~/.claude/skills/
```

## 技能清单

### 📥 内容与知识沉淀
| Skill | 做什么 | 原始仓库 |
|-------|--------|----------|
| `florilegium` | 给一个视频/链接，转写成可读文章，剪藏进 Obsidian「他山之石」 | [repo](https://github.com/anneheartrecord/florilegium) |
| `de-ai-flavor` | 去除文章/推文的 AI 味，改写成真人感 | [repo](https://github.com/anneheartrecord/de-ai-flavor) |
| `doc-memory-extractor` | 从你的文档里提炼写作风格 DNA，生成 Claude Code 记忆文件 | [repo](https://github.com/anneheartrecord/doc-memory-extractor) |
| `lakebook-converter` | 把语雀（Yuque）`.lakebook` 批量转成 Markdown | [repo](https://github.com/anneheartrecord/lakebook-converter) |

### 💼 求职与招聘
| Skill | 做什么 | 原始仓库 |
|-------|--------|----------|
| `github-recruiter` | 从 GitHub 发现开发者、采集公开邮箱、按模板发招聘邮件 | [repo](https://github.com/anneheartrecord/github-recruiter) |
| `offer-radar` | 贴入招聘邮件，多渠道并行背调公司/人物，输出结构化报告 | [repo](https://github.com/anneheartrecord/offer-radar) |
| `weekly-report-generator` | 根据 git 提交和手动输入，自动生成按模块归类的周报 | [repo](https://github.com/anneheartrecord/weekly-report-generator) |

### 🧠 人格分析
| Skill | 做什么 | 原始仓库 |
|-------|--------|----------|
| `talk-mbti` | 不做问卷，只聊天，在对话中分析你的 MBTI | [repo](https://github.com/anneheartrecord/talk-mbti) |
| `agent-mbti` | 扫描 Agent 的 prompt/记忆/对话，给它做 MBTI 测试 | [repo](https://github.com/anneheartrecord/agent-mbti) |

### 📈 投资与思维
| Skill | 做什么 | 原始仓库 |
|-------|--------|----------|
| `duanyongping-perspective` | 把段永平的投资哲学和商业思维蒸馏成可运行的 skill | [repo](https://github.com/anneheartrecord/duanyongping-perspective) |

### 🛠 开发者工具
| Skill | 做什么 | 原始仓库 |
|-------|--------|----------|
| `spool` | 搜索本地 Claude Code / Codex 的会话历史 | [repo](https://github.com/anneheartrecord/spool) |

## 说明

每个 skill 的内容从对应独立仓库拷贝而来，单独仓库仍是各自的权威来源。部分 skill 自带脚本或依赖（见各自目录的 `SKILL.md`）。

## License

MIT
