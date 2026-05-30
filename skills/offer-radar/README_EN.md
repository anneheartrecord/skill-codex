[中文](./README.md)

# offer-radar

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![CLI](https://img.shields.io/badge/Interface-CLI-green.svg)]()
[![XCrawl](https://img.shields.io/badge/Search-XCrawl%20API-orange.svg)](https://www.xcrawl.com)

A CLI tool for engineers to quickly investigate companies and people mentioned in recruiting emails. Input email text or company name + person name, and automatically search public information across multiple channels, generating a structured Markdown report.

## Features

- Automatically extracts company names, person names, links, emails, and job keywords from recruiting emails
- Searches Google via [XCrawl](https://www.xcrawl.com) Search API with `site:` targeting across platforms:
  - Tianyancha (business registration / funding)
  - Maimai (employee reviews, salary/level info)
  - Xiaohongshu (social media reputation)
  - Zhihu (community reviews, work experience)
  - V2EX (tech community discussions)
  - GitHub (technical strength, open-source projects)
  - LinkedIn (person background)
- Generates Markdown reports with comprehensive assessment

## Installation

```bash
git clone https://github.com/yourname/offer-radar.git
cd offer-radar
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Configuration

Register at [XCrawl](https://www.xcrawl.com) (free 1000 credits), get API Key and set via environment variable:

```bash
export XCRAWL_API_KEY=your_key_here
```

Or write to `config.yaml`:

```bash
cp config.example.yaml config.yaml
# Edit config.yaml, fill in xcrawl_api_key
```

## Usage

```bash
# Analyze recruiting email text
offer-radar analyze --text "We saw your contributions on GitHub..."

# Read email from file
offer-radar analyze --file email.txt

# Directly specify company and person
offer-radar check --company "SomeCompany" --person "John Doe"

# Extract info only, skip search
offer-radar analyze --text "..." --no-search

# Specify output path
offer-radar analyze --text "..." --output report.md
```

## Real-world Results

All results below are from actual tests using XCrawl Search API.

### Case 1: AI Startup Recruiting Email

A typical "we saw your GitHub contributions" email mentioning two AI startups and the founder.

| Channel | Result |
|---------|--------|
| Tianyancha | ⚡ Found company entity, 10M RMB capital, founded 2021 |
| Maimai | ❌ No discussions |
| Zhihu | ⚡ Product intro articles found |
| V2EX | ❌ No discussions |
| GitHub | ❌ No open-source projects |
| Assessment | First company has traction, second is very early-stage |

### Case 2: Large Company — DiDi

```bash
offer-radar check --company "滴滴出行"
```

| Channel | Result |
|---------|--------|
| General | ✅ 36Kr funding reports, Wikipedia, IPO analysis |
| Tianyancha | ✅ Company entity found, legal rep, 50M RMB capital |
| Maimai | ✅ Level system D5-D12, 16-month salary, equity at D7+ |
| Zhihu | ✅ Multiple "what's it like working at DiDi" posts |
| V2EX | ✅ Hiring posts, referrals, user discussions |
| GitHub | ✅ [didi](https://github.com/didi) org with VirtualAPK, DDMQ, etc. |

### Case 3: Mid-size Company — Beike

```bash
offer-radar check --company "贝壳找房"
```

| Channel | Result |
|---------|--------|
| General | ✅ 36Kr project page, $2.4B D+ round (SoftBank/Tencent/Hillhouse/Sequoia) |
| Tianyancha | ✅ Company entity, founded 2017, Lianjia group |
| Maimai | ✅ Campus recruiting, CEO profile, AI talent acquisitions |
| Zhihu | ✅ Work experience, interview tips, culture reviews |
| V2EX | ✅ Rental experiences, product quality discussions |
| GitHub | ❌ No org-level projects found |

> Company names and person names in Case 1 are anonymized. Cases 2 and 3 use publicly available information only.

## Project Structure

```
offer-radar/
├── offer_radar/
│   ├── __init__.py
│   ├── cli.py           # CLI entry point
│   ├── extractor.py     # Context-aware email info extraction
│   ├── searcher.py      # XCrawl Search API multi-channel search
│   ├── reporter.py      # Markdown report generation
│   └── config.py        # Config loading
├── templates/
│   └── report.md        # Report template
├── config.example.yaml
├── requirements.txt
└── setup.py
```

## Notes

- Search powered by [XCrawl](https://www.xcrawl.com) Search API, using Google + `site:` syntax for platform-specific queries
- XCrawl handles proxy pools, browser fingerprinting, and CAPTCHA on the server side
- Free tier: 1000 credits (~500 searches). Each `check` uses ~14 credits (7 channels × 2 credits)
- Reports are for reference only; verify critical information independently

## License

MIT
