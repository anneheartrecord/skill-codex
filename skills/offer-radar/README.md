[English](./README_EN.md)

# offer-radar

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![CLI](https://img.shields.io/badge/Interface-CLI-green.svg)]()
[![XCrawl](https://img.shields.io/badge/Search-XCrawl%20API-orange.svg)](https://www.xcrawl.com)

收到一封招聘邮件，对面说"看到你在 GitHub 上的贡献，很有意思"，然后问你看不看机会。

**你的第一反应是什么？**

大概率不是激动，是警觉：这公司靠谱吗？创始人什么背景？有没有法律纠纷？脉脉上员工怎么说？值不值得花时间聊？

这些问题你可以一个个手动搜，天眼查查一下、脉脉翻一下、知乎搜一下、V2EX 看一下。一套流程走下来，半小时过去了。

**offer-radar 把这个过程自动化了。** 贴入邮件文本，自动提取公司名和人名，7 个渠道并行搜索，生成一份结构化的 Markdown 调查报告。

## 报告长什么样

以 `offer-radar check --company "滴滴出行"` 为例，生成的报告包含以下章节：

```markdown
# Offer Radar 调查报告

## 📋 邮件信息摘要
- 公司: 滴滴出行
- 人物: （如有）
- 链接: （如有）
- 岗位关键词: （如有）

## 🏢 公司调查：滴滴出行

### 综合信息
  36氪融资报道、维基百科、IPO 分析...

### 工商/融资信息（天眼查）
  滴滴出行科技有限公司，法人肖建，注册资本5000万，2015年成立...

### 员工评价（脉脉）
  职级 D5-D12，16薪，D7+ 有期权，绩效 S-D 五档...

### 社区口碑（知乎）
  "在滴滴工作是什么体验"、实习分享、面试经验...

### 技术社区讨论（V2EX）
  招聘帖、内推帖、用户讨论...

### 技术实力（GitHub）
  didi org，VirtualAPK、DDMQ 等开源项目...

## ⚖️ 综合评估
  ✅ 公开信息充足，脉脉有评价，GitHub 有开源项目...
```

每个渠道搜索 5 条结果，带标题、链接和摘要，可以直接点进去看原文。

## 搜索覆盖

| 渠道 | 搜什么 | 滴滴出行 | 贝壳找房 | AI 创业小厂 |
|------|--------|---------|---------|------------|
| 综合信息 | 融资报道、公司介绍 | ✅ | ✅ | ⚡ |
| 天眼查 | 工商注册、法人、资本 | ✅ | ✅ | ⚡ |
| 脉脉 | 职级、薪资、员工评价 | ✅ | ✅ | ❌ |
| 知乎 | 工作体验、面试经验 | ✅ | ✅ | ⚡ |
| V2EX | 技术讨论、招聘帖 | ✅ | ✅ | ❌ |
| GitHub | 开源项目、技术实力 | ✅ | ❌ | ❌ |
| 小红书 | 社交风评 | ❌ | ❌ | ❌ |

大厂信息密度高，各渠道基本全覆盖。创业小厂信息稀疏，但这本身就是一个信号。

## 安装

```bash
git clone https://github.com/yourname/offer-radar.git
cd offer-radar
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## 配置

搜索基于 [XCrawl](https://www.xcrawl.com) Search API，免费注册送 1000 credits，大约够跑 70 次完整调查。

```bash
# 环境变量（推荐）
export XCRAWL_API_KEY=your_key_here

# 或写入配置文件
cp config.example.yaml config.yaml
# 编辑 config.yaml，填入 xcrawl_api_key
```

## 使用

```bash
# 贴入招聘邮件，自动提取公司名和人名，生成报告
offer-radar analyze --text "看到您在开源社区github上的贡献...MappingSpace...Yuchao Luo..."

# 从文件读取邮件
offer-radar analyze --file email.txt

# 直接查公司
offer-radar check --company "滴滴出行"

# 公司 + 人名一起查
offer-radar check --company "某公司" --person "某人"

# 只提取信息不搜索（省 credits）
offer-radar analyze --text "..." --no-search

# 指定输出路径
offer-radar analyze --text "..." --output report.md
```

## 项目结构

```
offer-radar/
├── offer_radar/
│   ├── cli.py           # CLI 入口（analyze / check）
│   ├── extractor.py     # 邮件信息提取（上下文感知，非暴力正则）
│   ├── searcher.py      # XCrawl Search API 多渠道搜索
│   ├── reporter.py      # Markdown 报告生成
│   └── config.py        # 配置加载（环境变量 > 配置文件）
├── templates/
│   └── report.md        # 报告模板
├── config.example.yaml
├── requirements.txt
└── setup.py
```

## License

MIT
