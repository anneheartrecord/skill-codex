[中文](./README.md)

# skill-codex

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Skills](https://img.shields.io/badge/skills-11-8A63D2.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-marketplace-8A63D2.svg)
![Shell](https://img.shields.io/badge/shell-bash-green.svg)
![Python](https://img.shields.io/badge/python-3.x-blue.svg)

A collection of my open-source Claude Code skills. A *codex* is a bound volume of knowledge — this gathers the 11 skills I've written into one book, grouped by theme. Install the whole marketplace, or grab a single skill.

## Install

Add as a plugin marketplace (get everything):

```
/plugin marketplace add anneheartrecord/skill-codex
/plugin install content-knowledge@skill-codex     # install a group on demand
```

Or take a single skill:

```bash
git clone https://github.com/anneheartrecord/skill-codex.git
cp -r skill-codex/skills/florilegium ~/.claude/skills/
```

## Skills

### 📥 Content & Knowledge
| Skill | What it does | Source |
|-------|--------------|--------|
| `florilegium` | Turn a video/link into a readable article, filed into your Obsidian vault | [repo](https://github.com/anneheartrecord/florilegium) |
| `de-ai-flavor` | Strip AI tone from drafts/tweets, rewrite to sound human | [repo](https://github.com/anneheartrecord/de-ai-flavor) |
| `doc-memory-extractor` | Distill a writing-style DNA from your docs into a Claude Code memory file | [repo](https://github.com/anneheartrecord/doc-memory-extractor) |
| `lakebook-converter` | Batch-convert Yuque `.lakebook` exports to Markdown | [repo](https://github.com/anneheartrecord/lakebook-converter) |

### 💼 Career & Recruiting
| Skill | What it does | Source |
|-------|--------------|--------|
| `github-recruiter` | Discover developers on GitHub, collect public emails, send templated outreach | [repo](https://github.com/anneheartrecord/github-recruiter) |
| `offer-radar` | Paste a recruiting email; background-check the company/person across channels | [repo](https://github.com/anneheartrecord/offer-radar) |
| `weekly-report-generator` | Auto-generate a module-grouped weekly report from git commits + notes | [repo](https://github.com/anneheartrecord/weekly-report-generator) |

### 🧠 Personality
| Skill | What it does | Source |
|-------|--------------|--------|
| `talk-mbti` | No questionnaire — infer your MBTI through natural conversation | [repo](https://github.com/anneheartrecord/talk-mbti) |
| `agent-mbti` | Scan an agent's prompt/memory/history and give it an MBTI profile | [repo](https://github.com/anneheartrecord/agent-mbti) |

### 📈 Investing & Thinking
| Skill | What it does | Source |
|-------|--------------|--------|
| `duanyongping-perspective` | Duan Yongping's investing & business-thinking framework as a runnable skill | [repo](https://github.com/anneheartrecord/duanyongping-perspective) |

### 🛠 Dev Tools
| Skill | What it does | Source |
|-------|--------------|--------|
| `spool` | Search your local Claude Code / Codex session history | [repo](https://github.com/anneheartrecord/spool) |

## Note

Each skill is copied from its own standalone repo, which remains the source of truth. Some skills bundle scripts or dependencies — see each skill's `SKILL.md`.

## License

MIT
