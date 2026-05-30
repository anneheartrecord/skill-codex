"""从邮件文本中提取公司名、人名、链接等关键信息。

使用上下文感知的启发式规则，而非纯正则暴力匹配。
"""

import re
from dataclasses import dataclass, field


@dataclass
class ExtractedInfo:
    """从邮件中提取的结构化信息。"""
    companies: list = field(default_factory=list)
    persons: list = field(default_factory=list)
    urls: list = field(default_factory=list)
    emails: list = field(default_factory=list)
    domains: list = field(default_factory=list)
    job_keywords: list = field(default_factory=list)


# ─── 常量 ───

_EMAIL_STOP_DOMAINS = {
    "github", "linkedin", "google", "gmail", "outlook", "hotmail",
    "yahoo", "qq", "163", "126", "sina", "foxmail", "icloud",
}

_JOB_KEYWORDS = [
    "后端", "前端", "全栈", "运维", "SRE", "DevOps", "架构师",
    "backend", "frontend", "fullstack", "engineer", "developer",
    "Go", "Golang", "Python", "Java", "Rust", "C++", "Node",
    "Kubernetes", "K8s", "云原生", "infra", "AI Agent", "LLM",
    "机器学习", "深度学习", "NLP", "CV",
]

# 职位词（排除用）
_TITLE_WORDS = {
    "senior", "junior", "staff", "principal", "lead", "manager",
    "engineer", "developer", "architect", "director", "vp",
    "backend", "frontend", "fullstack", "software", "devops",
    "intern", "head", "chief", "officer", "president", "specialist",
}

# 非人名短语
_NON_NAME_PHRASES = {
    "Dear Sir", "Dear Madam", "Best Regards", "Kind Regards",
    "Looking Forward", "Open Source", "New York", "San Francisco",
    "Palo Alto", "Series A", "Series B", "Thank You",
}


def extract_from_email(text: str) -> ExtractedInfo:
    """从邮件文本中提取关键信息。

    策略：先提取高置信度的结构化信息（URL、邮箱），
    再利用上下文线索提取公司名和人名。
    """
    info = ExtractedInfo()

    # ━━━ 1. URL ━━━
    url_re = re.compile(r"https?://[^\s<>\"')\]，。、！？；：）】}]+")
    info.urls = list(set(url_re.findall(text)))

    # ━━━ 2. 邮箱 ━━━
    email_re = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
    info.emails = list(set(email_re.findall(text)))

    # ━━━ 3. 从邮箱域名推断公司 ━━━
    for email in info.emails:
        domain = email.split("@")[1].split(".")[0].lower()
        if domain not in _EMAIL_STOP_DOMAINS:
            info.domains.append(domain)

    # ━━━ 4. 公司名提取（多策略） ━━━
    companies = set()

    # 策略 A：带标准后缀的英文公司名
    suffix_re = re.compile(
        r"\b([A-Z][A-Za-z0-9]*(?:\s+[A-Z][A-Za-z0-9]*)*"
        r"\s+(?:Inc|Corp|Ltd|LLC|Co|Labs|AI|Tech|Technologies|Studio|Software|Systems))"
        r"\.?\b"
    )
    companies.update(suffix_re.findall(text))

    # 策略 B：中文公司名（含"公司/科技/技术"等后缀的）
    # 要求名称部分是合理的公司名（不含常见动词/虚词开头）
    cn_company_re = re.compile(
        r"([\u4e00-\u9fff]{2,20}(?:公司|科技|技术|网络|信息|集团|有限|数据|智能|云计算))"
    )
    _cn_company_stopwords = {"这两家", "创业", "两家", "一家", "几家", "多家", "那家", "某家"}
    for match in cn_company_re.findall(text):
        # 过滤：太短的、以虚词开头的
        if len(match) < 4:
            continue
        if any(match.startswith(sw) for sw in _cn_company_stopwords):
            continue
        companies.add(match)

    # 策略 C：上下文感知 —— "XXX: 年份年创立" 或 "XXX：年份年成立"
    # 例如 "MappingSpace: 2021年创立"
    founding_re = re.compile(
        r"([A-Za-z][A-Za-z0-9 ]*?)\s*[:：]\s*\d{4}年(?:创立|成立|创办|创建|建立|注册)"
    )
    for m in founding_re.finditer(text):
        name = m.group(1).strip()
        if len(name) >= 2:
            companies.add(name)

    # 策略 D：URL 关联 —— 提取 URL 前面紧跟的品牌词
    # 匹配 "BrandName: 描述 https://..." 或 "BrandName https://..."
    # 只取冒号前的品牌词部分
    for url in info.urls:
        # 找 URL 在原文中的位置，向前看 200 字符
        idx = text.find(url)
        if idx < 0:
            continue
        prefix = text[max(0, idx - 200):idx]
        # 尝试匹配 "BrandName: 描述文字" 或 "BrandName 描述文字"
        brand_m = re.search(
            r"([A-Z][A-Za-z0-9]*(?:\s+[A-Z][A-Za-z0-9]*){0,3})\s*[:：]",
            prefix
        )
        if brand_m:
            candidate = brand_m.group(1).strip()
            if len(candidate) >= 3 and candidate.lower() not in _TITLE_WORDS:
                companies.add(candidate)

    # 策略 E：从邮箱域名反推（大写化）
    for domain in info.domains:
        companies.add(domain.capitalize())

    # 策略 F：从 URL 中提取域名作为公司名候选
    for url in info.urls:
        m = re.match(r"https?://(?:www\.)?([a-zA-Z0-9-]+)\.", url)
        if m:
            domain_name = m.group(1).lower()
            if domain_name not in {"github", "linkedin", "google", "twitter",
                                    "x", "youtube", "facebook", "instagram",
                                    "bing", "baidu"}:
                # 不直接加入，但可以用来验证已提取的公司名
                pass

    info.companies = list(dict.fromkeys(companies))  # 去重保序

    # ━━━ 5. 人名提取（上下文感知） ━━━
    persons = []

    # 策略 A：英文人名（两三个首字母大写单词）
    en_name_re = re.compile(r"\b([A-Z][a-z]{1,15}(?:\s+[A-Z][a-z]{1,15}){1,3})\b")
    for m in en_name_re.finditer(text):
        name = m.group(1)
        if name in _NON_NAME_PHRASES:
            continue
        words = name.split()
        if len(words) < 2:
            continue
        if any(w.lower() in _TITLE_WORDS for w in words):
            continue
        # 额外检查：不应该是已提取的公司名的一部分
        is_company = False
        for c in info.companies:
            if name in c or c in name:
                is_company = True
                break
        if not is_company:
            persons.append(name)

    # 策略 B：上下文感知的人名提取
    # "创始人的介绍" + 后面紧跟的人名
    # "XXX | LinkedIn" 模式
    linkedin_name_re = re.compile(
        r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3})\s*\|\s*LinkedIn"
    )
    for m in linkedin_name_re.finditer(text):
        name = m.group(1).strip()
        if name not in persons:
            persons.append(name)

    # 策略 C：中文人名（严格模式）
    # 只在特定上下文中提取：创始人、CEO、CTO、负责人 等后面的名字
    # 要求是合法的中文名（2-4字，常见姓氏开头）
    _common_surnames = (
        "赵钱孙李周吴郑王冯陈褚卫蒋沈韩杨朱秦尤许何吕施张孔曹严华金魏陶姜"
        "戚谢邹喻柏水窦章云苏潘葛奚范彭郎鲁韦昌马苗凤花方俞任袁柳酆鲍史唐"
        "费廉岑薛雷贺倪汤滕殷罗毕郝邬安常乐于时傅皮卞齐康伍余元卜顾孟平黄"
        "穆萧尹姚邵湛汪祁毛禹狄米贝明臧计伏成戴谈宋茅庞熊纪舒屈项祝董梁杜"
        "阮蓝闵席季麻强贾路娄危江童颜郭梅盛林刁钟徐邱骆高夏蔡田樊胡凌霍虞"
        "万支柯昝管卢莫经房裘缪干解应宗丁宣贲邓郁单杭洪包诸左石崔吉钮龚程"
        "罗"
    )
    cn_person_context_re = re.compile(
        r"(?:创始人|CEO|CTO|COO|负责人|总裁|总经理|合伙人|联合创始人)"
        r"[^\u4e00-\u9fff]{0,10}"
        r"([" + _common_surnames + r"][\u4e00-\u9fff]{1,3})"
    )
    for m in cn_person_context_re.finditer(text):
        name = m.group(1).strip()
        if 2 <= len(name) <= 4 and name not in persons:
            persons.append(name)

    info.persons = list(dict.fromkeys(persons))  # 去重保序

    # ━━━ 6. 岗位关键词 ━━━
    text_lower = text.lower()
    for kw in _JOB_KEYWORDS:
        if kw.lower() in text_lower:
            info.job_keywords.append(kw)
    info.job_keywords = list(dict.fromkeys(info.job_keywords))

    return info
