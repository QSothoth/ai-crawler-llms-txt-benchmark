---
license: cc-by-4.0
task_categories:
  - text-classification
  - tabular-classification
tags:
  - robots-txt
  - llms-txt
  - ai-crawlers
  - technical-seo
  - geo
  - web-governance
pretty_name: 500-Domain AI Search vs. Training Crawler & llms.txt Benchmark (2026 Q4)
size_categories:
  - n<1K
---

# 500-Domain AI Search vs. Training Crawler & `/llms.txt` Benchmark (2026 Q4)

[Explore the 500 domains by sector and crawler policy](https://qsothoth.github.io/ai-crawler-llms-txt-benchmark/) · [Compare your site with a peer](https://clawdecade.com/tools/robots-txt-ai-diff/?utm_source=github&utm_medium=referral&utm_campaign=benchmark-readme)

Empirical HTTP audit of **500 high-visibility public domains** across 5 balanced industry sectors (`100` domains per sector), measuring how production websites govern AI search citation crawlers (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`) versus foundation-model training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`), Cloudflare `Content-Signal` directives, and root `/llms.txt` files.

- **Full interactive benchmark & methodology:** [https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/](https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/)
- **Browse all 500 per-domain 22-crawler reports & timelines:** [https://clawdecade.com/check/](https://clawdecade.com/check/) (each row's `report_url` links directly to `https://clawdecade.com/check/<domain>/`)
- **Run a live audit on any domain (free, zero login):** [https://clawdecade.com/](https://clawdecade.com/)
- **CLI & GitHub Action:** [https://github.com/QSothoth/clawdecade-cli](https://github.com/QSothoth/clawdecade-cli)
- **Model AI search visibility TCO by seats and daily prompts:** [https://clawdecade.com/tools/ai-visibility-tco-calculator/](https://clawdecade.com/tools/ai-visibility-tco-calculator/)

The summary compares OAI-SearchBot (search) with GPTBot (training). It cannot establish policy for other crawlers.

## Where did search crawler rules differ on Dec 26, 2026?

The [Dec 26 CSV](./data/ai-search-crawler-rules-2026-12-26.csv) compares robots.txt rules for OAI-SearchBot, Claude-SearchBot, and PerplexityBot at `/`. The Dec 12 summary and explorer compare search with training on the same 500 domains.

**38 of 432 sites** with same-day observations allowed one search crawler and blocked another. Among sites that allowed OAI-SearchBot, 31 of 400 blocked at least one other crawler. Among sites that blocked OAI-SearchBot, 7 of 32 allowed at least one other crawler. Both counts exclude 11 earlier observations and 57 unknowns. Root rules cannot establish access to other paths, visits, or citations.

The split appeared at **33 of 89 news and publishing sites** and **5 of 343 other sites** in this panel. We noticed the sector pattern after examining the sample. The five sectors each have 100 selected domains, so these rates do not describe the web.

Could the missing observations reverse the comparison? Hold every observed rule fixed. Count none of the 11 unresolved news sites as mixed, and count all 57 unresolved sites in other sectors as mixed. Even that gives 33/100 versus 62/400, a gap of 17.5 percentage points. This check only addresses missing observations in this panel. It cannot correct sampling bias or errors in observed rules.

Run [search_rules.py](./search_rules.py) offline with Python 3. The first command verifies the snapshot, prints sector counts and computes this bound. The second lists the six news sites that blocked OAI-SearchBot and allowed Claude-SearchBot or PerplexityBot.

```sh
python3 search_rules.py
python3 search_rules.py --news
```

Cite Clawdecade, *AI search crawler rules*, 2026-12-26, [CC BY 4.0](./LICENSE). Link to the [rolling benchmark](https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/#search-crawlers). Use the dated CSV for historical counts as the benchmark and domain reports change.

## Summary Results (`n = 500`, verified Dec 12, 2026)

| Sector (`n = 100` each) | Allows AI Search | Blocks AI Training | Clean Split (`Search=Yes`, `Train=Blocked`) | Serves `/llms.txt` |
| :--- | :---: | :---: | :---: | :---: |
| **B2B SaaS & Marketing** | 96 (`96.0%`) | 3 (`3.0%`) | 3 (`3.0%`) | **67 (`67.0%`)** |
| **AI & LLM Platforms** | 87 (`87.0%`) | 3 (`3.0%`) | 0 (`0.0%`) | **58 (`58.0%`)** |
| **Developer Docs & Cloud Infra** | 90 (`90.0%`) | 1 (`1.0%`) | 0 (`0.0%`) | **49 (`49.0%`)** |
| **E-commerce & Marketplaces** | 71 (`71.0%`) | 8 (`8.0%`) | 7 (`7.0%`) | **21 (`21.0%`)** |
| **News, Media & Publishing** | 65 (`65.0%`) | **48 (`48.0%`)** | **22 (`22.0%`)** | **4 (`4.0%`)** |
| **Overall (`n = 500`)** | **409 (`81.8%`)** | **63 (`12.6%`)** | **32 (`6.4%`)** | **199 (`39.8%`)** |

### Key Findings

1. **Only `6.4%` (`32 / 500`) allow OAI-SearchBot while blocking GPTBot** — almost as many (`31 / 500`, including `26` news publishers) block both bots.
2. **`/llms.txt` adoption is `39.8%` overall (`199 / 500`), polarized `16.8x` by sector:** `67%` of B2B SaaS & Marketing and `58%` of AI & LLM Platforms serve `/llms.txt`, versus `4%` of News, Media & Publishing.
3. **News & Media accounts for `76.2%` (`48 / 63`) of all training-crawler blocks** in the 500-domain benchmark, with 8 in e-commerce, 3 in B2B SaaS, 3 in AI platforms and 1 in developer infrastructure.

## Does OAI-SearchBot access require an llms.txt file?

Among 231 sites with no detected root file, **185 allowed search**, 30 blocked it and 16 had unknown rules. The study measured policy only. A detected file does not prove an actual visit or citation.

[Inspect the 185 domains](https://qsothoth.github.io/ai-crawler-llms-txt-benchmark/#policy=allowed-missing) · [Read the industry breakdown](https://qsothoth.github.io/ai-crawler-llms-txt-benchmark/search-access.html) · [Download counts](./docs/search-access.csv)

## Reproduce the counts

Run `python3 evidence.py` to rebuild the research note and summary CSV. Run `python3 verify.py` from the repository root. This checks the CSV against the JSON and verifies all 500 explorer records. Exclude the synthetic integrity row before calculating percentages. Of the remaining domains, 58 lack a search and training classification and 70 have unknown llms.txt status. Treat missing values as unknown. The percentages above use all 500 domains or all 100 in each sector.

## Files & Schema

- [`data/ai-crawler-benchmark-summary.csv`](./data/ai-crawler-benchmark-summary.csv) & [`data/ai-crawler-benchmark-summary.json`](./data/ai-crawler-benchmark-summary.json) — **500-domain v2 summary dataset** (`datasetFingerprint: "clawdecade-verified-2026Q4-v1"`):
  - `domain`: Canonical evaluated domain.
  - `sector`: Industry cohort (`AI & LLM Platforms`, `Developer Docs & Cloud Infra`, `B2B SaaS & Marketing`, `News, Media & Publishing`, `E-commerce & Marketplaces`; `_canary_verification` marks the synthetic integrity row `example.invalid` and should be excluded from aggregate denominators).
  - `allows_ai_search`: Boolean summary indicating whether OAI-SearchBot is permitted.
  - `blocks_ai_training`: Boolean summary indicating whether GPTBot is disallowed.
  - `has_llms_txt`: Boolean indicating whether root `/llms.txt` was detected, including malformed files.
  - `report_url`: Permanent link to the full 22-crawler rule table, historical policy timeline, and copy-paste `robots.txt` remediation patch on Clawdecade (`https://clawdecade.com/check/<domain>/`).
- [`data/ai-crawler-benchmark-2026-12.csv`](./data/ai-crawler-benchmark-2026-12.csv) / [`.json`](./data/ai-crawler-benchmark-2026-12.json) — Initial 50-domain v1 pilot snapshot (Dec 7, 2026).

## License & Attribution

Licensed under **CC BY 4.0** — attribution with a link to `https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/` is required.
