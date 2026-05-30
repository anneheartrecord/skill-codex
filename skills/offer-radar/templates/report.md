# Offer Radar 调查报告

> 生成时间：{{ generated_at }}

## 📋 邮件信息摘要

- **公司**: {{ companies }}
- **人物**: {{ persons }}
- **链接**: {{ urls }}
- **邮箱**: {{ emails }}
- **岗位关键词**: {{ job_keywords }}

{% for company in company_sections %}
## 🏢 公司调查：{{ company.name }}

### 综合信息
{{ company.basic }}

### 工商/融资信息（天眼查）
{{ company.business }}

### 员工评价（脉脉）
{{ company.maimai }}

### 社交媒体风评（小红书）
{{ company.xiaohongshu }}

### 社区口碑（知乎）
{{ company.zhihu }}

### 技术社区讨论（V2EX）
{{ company.v2ex }}

### 技术实力（GitHub）
{{ company.github }}
{% endfor %}

{% for person in person_sections %}
## 👤 人物调查：{{ person.name }}

### LinkedIn 背景
{{ person.linkedin }}

### 综合背景
{{ person.general }}
{% endfor %}

## ⚖️ 综合评估

{{ assessment }}

---

*本报告由 offer-radar 自动生成，信息来源于公开搜索结果，仅供参考，不构成任何建议。请自行核实关键信息。*
