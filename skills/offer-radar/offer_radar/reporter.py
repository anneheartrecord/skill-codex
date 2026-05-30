"""Markdown 报告生成模块。"""

import os
from datetime import datetime
from typing import Dict, Optional

from .extractor import ExtractedInfo
from .searcher import ChannelResults


# 渠道名称映射
_CHANNEL_NAMES = {
    "basic": "综合信息",
    "business": "工商/融资信息（天眼查）",
    "maimai": "员工评价（脉脉）",
    "xiaohongshu": "社交媒体风评（小红书）",
    "zhihu": "社区口碑（知乎）",
    "v2ex": "技术社区讨论（V2EX）",
    "github": "技术实力（GitHub）",
    "linkedin": "LinkedIn 背景",
    "general": "综合背景",
}


def generate_report(
    extracted: ExtractedInfo,
    company_results: Dict[str, ChannelResults] = None,
    person_results: Dict[str, Dict[str, ChannelResults]] = None,
    template_path: str = None,
) -> str:
    """生成 Markdown 格式的调查报告。

    Args:
        extracted: 从邮件中提取的信息
        company_results: 公司搜索结果 {company_name: {channel: ChannelResults}}
        person_results: 人物搜索结果 {person_name: {channel: ChannelResults}}
        template_path: 报告模板路径（暂未使用，预留扩展）

    Returns:
        Markdown 格式的报告字符串
    """
    lines = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines.append("# Offer Radar 调查报告")
    lines.append("")
    lines.append(f"> 生成时间：{now}")
    lines.append("")

    # === 提取信息摘要 ===
    lines.append("## 📋 邮件信息摘要")
    lines.append("")

    if extracted.companies:
        lines.append(f"- **公司**: {', '.join(extracted.companies)}")
    if extracted.persons:
        lines.append(f"- **人物**: {', '.join(extracted.persons)}")
    if extracted.urls:
        lines.append("- **链接**:")
        for url in extracted.urls:
            lines.append(f"  - {url}")
    if extracted.emails:
        lines.append(f"- **邮箱**: {', '.join(extracted.emails)}")
    if extracted.domains:
        lines.append(f"- **域名推断**: {', '.join(extracted.domains)}")
    if extracted.job_keywords:
        lines.append(f"- **岗位关键词**: {', '.join(extracted.job_keywords)}")
    lines.append("")

    # === 公司调查 ===
    if company_results:
        for company_name, channels in company_results.items():
            lines.append(f"## 🏢 公司调查：{company_name}")
            lines.append("")
            lines.extend(_render_channels(channels))

    # === 人物调查 ===
    if person_results:
        for person_name, channels in person_results.items():
            lines.append(f"## 👤 人物调查：{person_name}")
            lines.append("")
            lines.extend(_render_channels(channels))

    # === 综合评估 ===
    lines.append("## ⚖️ 综合评估")
    lines.append("")
    lines.append(_generate_assessment(company_results, person_results))
    lines.append("")

    # === 免责声明 ===
    lines.append("---")
    lines.append("")
    lines.append(
        "*本报告由 offer-radar 自动生成，信息来源于公开搜索结果，"
        "仅供参考，不构成任何建议。请自行核实关键信息。*"
    )
    lines.append("")

    return "\n".join(lines)


def _render_channels(channels: Dict[str, ChannelResults]) -> list:
    """渲染各渠道的搜索结果。"""
    lines = []
    for channel_key, channel_data in channels.items():
        display_name = _CHANNEL_NAMES.get(channel_key, channel_key)
        lines.append(f"### {display_name}")
        lines.append("")

        if channel_data.error:
            lines.append(f"⚠️ 搜索出错：{channel_data.error}")
            lines.append("")
            continue

        if not channel_data.results:
            lines.append("未找到相关结果。")
            lines.append("")
            continue

        for i, result in enumerate(channel_data.results, 1):
            lines.append(f"**{i}. [{result.title}]({result.url})**")
            if result.snippet:
                lines.append(f"  > {result.snippet}")
            lines.append("")

    return lines


def _generate_assessment(
    company_results: Optional[Dict] = None,
    person_results: Optional[Dict] = None,
) -> str:
    """基于搜索结果数量生成简单评估。"""
    notes = []

    if company_results:
        for company, channels in company_results.items():
            total = sum(len(ch.results) for ch in channels.values())
            if total == 0:
                notes.append(f"- ⚠️ **{company}**：几乎没有搜索到公开信息，需要高度警惕。")
            elif total < 5:
                notes.append(f"- ⚡ **{company}**：公开信息较少，可能是早期公司或知名度不高，建议进一步了解。")
            else:
                notes.append(f"- ✅ **{company}**：有一定量的公开信息可供参考，建议仔细阅读上方各渠道结果。")

            # 特定渠道检查
            github_ch = channels.get("github")
            if github_ch and github_ch.results:
                notes.append(f"  - GitHub 上有相关项目，技术实力可参考。")
            maimai_ch = channels.get("maimai")
            if maimai_ch and maimai_ch.results:
                notes.append(f"  - 脉脉上有相关讨论，建议查看员工评价。")

    if person_results:
        for person, channels in person_results.items():
            total = sum(len(ch.results) for ch in channels.values())
            if total == 0:
                notes.append(f"- ⚠️ **{person}**：未找到此人公开信息。")
            else:
                notes.append(f"- ✅ **{person}**：找到相关公开信息，详见上方人物调查部分。")

    if not notes:
        return "暂无足够信息进行评估。"

    return "\n".join(notes)


def save_report(report: str, output_path: str) -> str:
    """保存报告到文件。

    Args:
        report: 报告内容
        output_path: 输出路径

    Returns:
        实际保存的文件路径
    """
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    return output_path
