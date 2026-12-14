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

Empirical HTTP audit of **500 high-visibility public domains** across 5 balanced industry sectors (`100` domains per sector), measuring how production websites govern AI search citation crawlers (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`) versus foundation-model training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`), Cloudflare `Content-Signal` directives, and root `/llms.txt` files.

- **Full interactive benchmark & methodology:** [https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/](https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/)
- **Browse all 500 per-domain 22-crawler reports & timelines:** [https://clawdecade.com/check/](https://clawdecade.com/check/) (each row's `report_url` links directly to `https://clawdecade.com/check/<domain>/`)
- **Run a live audit on any domain (free, zero login):** [https://clawdecade.com/](https://clawdecade.com/)
- **CLI & GitHub Action (`npx clawdecade <url>`):** [https://github.com/QSothoth/clawdecade-cli](https://github.com/QSothoth/clawdecade-cli)
- **Model AI search visibility TCO across 8 platforms:** [https://clawdecade.com/tools/ai-visibility-tco-calculator/](https://clawdecade.com/tools/ai-visibility-tco-calculator/)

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

1. **Only `6.4%` (`32 / 500`) cleanly allow AI search citation bots while blocking foundation-model training crawlers** — almost as many (`31 / 500`, including `26` news publishers) block AI search and training together.
2. **`/llms.txt` adoption is `39.8%` overall (`199 / 500`), polarized `16.8x` by sector:** `67%` of B2B SaaS & Marketing and `58%` of AI & LLM Platforms serve `/llms.txt`, versus `4%` of News, Media & Publishing.
3. **News & Media accounts for `76.2%` (`48 / 63`) of all training-crawler blocks** in the 500-domain benchmark, while `97%–99%` of B2B SaaS, AI labs, and Developer Docs leave training crawlers unblocked.

## Files & Schema

- [`data/ai-crawler-benchmark-summary.csv`](./data/ai-crawler-benchmark-summary.csv) & [`data/ai-crawler-benchmark-summary.json`](./data/ai-crawler-benchmark-summary.json) — **500-domain v2 summary dataset** (`datasetFingerprint: "clawdecade-verified-2026Q4-v1"`):
  - `domain`: Canonical evaluated domain.
  - `sector`: Industry cohort (`AI & LLM Platforms`, `Developer Docs & Cloud Infra`, `B2B SaaS & Marketing`, `News, Media & Publishing`, `E-commerce & Marketplaces`; `_canary_verification` marks the synthetic integrity row `example.invalid` and should be excluded from aggregate denominators).
  - `allows_ai_search`: Boolean summary indicating whether core AI search citation crawlers are permitted.
  - `blocks_ai_training`: Boolean summary indicating whether core foundation-model training crawlers are disallowed.
  - `has_llms_txt`: Boolean indicating whether root `/llms.txt` returns a valid non-HTML document.
  - `report_url`: Permanent link to the full 22-crawler rule table, historical policy timeline, and copy-paste `robots.txt` remediation patch on Clawdecade (`https://clawdecade.com/check/<domain>/`).
- [`data/ai-crawler-benchmark-2026-12.csv`](./data/ai-crawler-benchmark-2026-12.csv) / [`.json`](./data/ai-crawler-benchmark-2026-12.json) — Initial 50-domain v1 pilot snapshot (Dec 7, 2026).

## License & Attribution

Licensed under **CC BY 4.0** — attribution with a link to `https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/` is required.
