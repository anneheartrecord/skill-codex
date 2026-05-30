"""多渠道搜索引擎模块。

使用 XCrawl Search API 获取 Google 搜索结果，
通过 site: 语法定向搜索各平台（天眼查、脉脉、知乎等）。

XCrawl 在服务端处理代理池、浏览器指纹、验证码等反爬问题，
免费额度 1000 credits，无需自己搞代理和 cookie。
"""

import os
import random
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import requests

from .config import load_config


@dataclass
class SearchResult:
    """单条搜索结果。"""
    title: str
    url: str
    snippet: str


@dataclass
class ChannelResults:
    """单个渠道的搜索结果集合。"""
    channel: str
    query: str
    results: List[SearchResult] = field(default_factory=list)
    error: Optional[str] = None


class Searcher:
    """多渠道信息搜索器 — XCrawl API 版。"""

    def __init__(self, config: dict = None):
        self.config = config or load_config()
        search_cfg = self.config.get("search", {})
        # API Key 优先级: 环境变量 > 配置文件
        self.api_key = (
            os.environ.get("XCRAWL_API_KEY", "")
            or search_cfg.get("xcrawl_api_key", "")
        )
        self.delay = search_cfg.get("request_delay", 1)
        self.max_results = search_cfg.get("max_results_per_source", 5)

        if not self.api_key:
            raise ValueError(
                "缺少 XCrawl API Key，请通过以下方式之一配置：\n"
                "  1. 环境变量: export XCRAWL_API_KEY=your_key\n"
                "  2. 配置文件: config.yaml 中设置 search.xcrawl_api_key\n"
                "免费注册: https://www.xcrawl.com"
            )

    def _xcrawl_search(self, query: str) -> List[SearchResult]:
        """通过 XCrawl Search API 获取搜索结果。"""
        url = "https://run.xcrawl.com/v1/search"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }
        payload = {
            "query": query,
            "location": "US",
            "language": "zh",
            "limit": self.max_results,
        }

        try:
            resp = requests.post(url, json=payload, headers=headers, timeout=60)
            resp.raise_for_status()
            body = resp.json()
        except requests.RequestException as e:
            return []

        # 检查 API 是否成功
        if body.get("status") != "completed":
            return []

        results = []
        # XCrawl 返回结构: body.data.data 是结果列表
        outer = body.get("data")
        items = []
        if isinstance(outer, dict):
            items = outer.get("data", [])
        elif isinstance(outer, list):
            items = outer

        for item in items:
            if not isinstance(item, dict):
                continue
            title = item.get("title", "") or ""
            href = item.get("url", "") or item.get("link", "") or ""
            snippet = item.get("description", "") or item.get("snippet", "") or ""

            if title and href:
                results.append(SearchResult(
                    title=title.strip(),
                    url=href.strip(),
                    snippet=snippet.strip()[:300],
                ))

        return results

    def _search_channel(self, channel: str, query: str) -> ChannelResults:
        """搜索单个渠道并返回结果。"""
        time.sleep(self.delay * (0.3 + random.random() * 0.7))
        try:
            results = self._xcrawl_search(query)
            return ChannelResults(channel=channel, query=query, results=results)
        except Exception as e:
            return ChannelResults(channel=channel, query=query, error=str(e))

    def search_company(self, company_name: str) -> Dict[str, ChannelResults]:
        """搜索公司信息，通过多个渠道。"""
        channels = {
            "basic": f'"{company_name}" 公司 融资 介绍',
            "business": f"site:tianyancha.com {company_name}",
            "maimai": f"site:maimai.cn {company_name} 评价 工作",
            "xiaohongshu": f"site:xiaohongshu.com {company_name} 工作 面试",
            "zhihu": f"site:zhihu.com {company_name} 怎么样 工作体验",
            "v2ex": f"site:v2ex.com {company_name}",
            "github": f"site:github.com {company_name}",
        }

        results = {}
        for channel, query in channels.items():
            results[channel] = self._search_channel(channel, query)

        return results

    def search_person(
        self, person_name: str, company: str = None
    ) -> Dict[str, ChannelResults]:
        """搜索人物信息。"""
        query_base = f"{person_name} {company}" if company else person_name
        channels = {
            "linkedin": f"site:linkedin.com {query_base}",
            "general": f'"{person_name}" {company or ""} 创始人 背景',
        }

        results = {}
        for channel, query in channels.items():
            results[channel] = self._search_channel(channel, query)

        return results
