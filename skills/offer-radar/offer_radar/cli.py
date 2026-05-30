"""CLI 入口模块。"""

import os
import sys

import click

from . import __version__
from .config import load_config
from .extractor import extract_from_email, ExtractedInfo
from .searcher import Searcher
from .reporter import generate_report, save_report


@click.group()
@click.version_option(version=__version__, prog_name="offer-radar")
@click.option("--config", "config_path", default=None, help="配置文件路径")
@click.pass_context
def cli(ctx, config_path):
    """offer-radar: 招聘邮件公司/人物快速调查工具。

    自动分析招聘邮件，调查公司背景和关键人物信息，生成结构化报告。
    """
    ctx.ensure_object(dict)
    ctx.obj["config"] = load_config(config_path)


@cli.command()
@click.option("--text", "-t", default=None, help="邮件文本内容")
@click.option("--file", "-f", "filepath", default=None, help="邮件文本文件路径")
@click.option("--output", "-o", default=None, help="报告输出路径")
@click.option("--no-search", is_flag=True, help="仅提取信息，不执行搜索")
@click.pass_context
def analyze(ctx, text, filepath, output, no_search):
    """分析招聘邮件，提取信息并生成调查报告。"""
    config = ctx.obj["config"]

    # 获取邮件文本
    if text:
        email_text = text
    elif filepath:
        if not os.path.exists(filepath):
            click.echo(f"错误：文件不存在 - {filepath}", err=True)
            sys.exit(1)
        with open(filepath, "r", encoding="utf-8") as f:
            email_text = f.read()
    else:
        click.echo("错误：请通过 --text 或 --file 提供邮件内容", err=True)
        sys.exit(1)

    # 提取信息
    click.echo("🔍 正在提取邮件中的关键信息...")
    extracted = extract_from_email(email_text)
    _print_extracted(extracted)

    if no_search:
        click.echo("\n（已跳过搜索，仅显示提取结果）")
        return

    # 执行搜索
    searcher = Searcher(config)
    company_results = {}
    person_results = {}

    for company in extracted.companies:
        click.echo(f"\n🏢 正在调查公司：{company}")
        company_results[company] = searcher.search_company(company)
        click.echo(f"   ✅ 完成")

    for person in extracted.persons:
        company_hint = extracted.companies[0] if extracted.companies else None
        click.echo(f"\n👤 正在调查人物：{person}")
        person_results[person] = searcher.search_person(person, company_hint)
        click.echo(f"   ✅ 完成")

    # 生成报告
    click.echo("\n📝 正在生成报告...")
    report = generate_report(extracted, company_results, person_results)

    if output:
        save_report(report, output)
        click.echo(f"✅ 报告已保存到：{output}")
    else:
        default_dir = config.get("output", {}).get("default_dir", "./reports")
        os.makedirs(default_dir, exist_ok=True)
        # 用第一个公司名作为文件名
        name_part = extracted.companies[0] if extracted.companies else "unknown"
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in name_part)
        output_path = os.path.join(default_dir, f"{safe_name}_report.md")
        save_report(report, output_path)
        click.echo(f"✅ 报告已保存到：{output_path}")

    click.echo("\n" + report)


@cli.command()
@click.option("--company", "-c", required=True, help="公司名称")
@click.option("--person", "-p", default=None, help="人物姓名")
@click.option("--output", "-o", default=None, help="报告输出路径")
@click.pass_context
def check(ctx, company, person, output):
    """直接指定公司名和人名进行调查。"""
    config = ctx.obj["config"]

    # 构建 ExtractedInfo
    extracted = ExtractedInfo(
        companies=[company] if company else [],
        persons=[person] if person else [],
    )

    searcher = Searcher(config)
    company_results = {}
    person_results = {}

    click.echo(f"🏢 正在调查公司：{company}")
    company_results[company] = searcher.search_company(company)
    click.echo(f"   ✅ 完成")

    if person:
        click.echo(f"\n👤 正在调查人物：{person}")
        person_results[person] = searcher.search_person(person, company)
        click.echo(f"   ✅ 完成")

    # 生成报告
    click.echo("\n📝 正在生成报告...")
    report = generate_report(extracted, company_results, person_results)

    if output:
        save_report(report, output)
        click.echo(f"✅ 报告已保存到：{output}")
    else:
        default_dir = config.get("output", {}).get("default_dir", "./reports")
        os.makedirs(default_dir, exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in company)
        output_path = os.path.join(default_dir, f"{safe_name}_report.md")
        save_report(report, output_path)
        click.echo(f"✅ 报告已保存到：{output_path}")

    click.echo("\n" + report)


def _print_extracted(info: ExtractedInfo):
    """打印提取的信息摘要。"""
    if info.companies:
        click.echo(f"   公司: {', '.join(info.companies)}")
    if info.persons:
        click.echo(f"   人物: {', '.join(info.persons)}")
    if info.urls:
        click.echo(f"   链接: {len(info.urls)} 个")
    if info.emails:
        click.echo(f"   邮箱: {', '.join(info.emails)}")
    if info.job_keywords:
        click.echo(f"   岗位: {', '.join(info.job_keywords)}")
    if not any([info.companies, info.persons, info.urls, info.emails]):
        click.echo("   ⚠️ 未提取到关键信息，请检查输入内容")


def main():
    cli()


if __name__ == "__main__":
    main()
