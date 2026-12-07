# 2026 AI Crawler, Content-Signal & llms.txt 50-Domain Empirical Benchmark Dataset

Open CC-BY-4.0 dataset and reproducible research findings from [**Clawdecade**](https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/).

- **Interactive Report & Per-Domain Live Re-Audit**: https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/
- **Structured JSON**: [`data/ai-crawler-benchmark-2026-12.json`](./data/ai-crawler-benchmark-2026-12.json) (also hosted at https://clawdecade.com/data/ai-crawler-benchmark.json)
- **CSV Export**: [`data/ai-crawler-benchmark-2026-12.csv`](./data/ai-crawler-benchmark-2026-12.csv)
- **CLI & GitHub Action**: https://github.com/QSothoth/clawdecade-cli (`npx clawdecade <url>`)

---

Most discussions around `robots.txt` for AI crawlers and `/llms.txt` rely on vendor blog posts rather than checking what production infrastructure actually returns over HTTPS.

On **December 7, 2026**, we ran a live HTTP audit across **50 public domains** spanning five sectors (10 AI Labs, 10 Developer Frameworks & Docs, 10 Cloud & Edge Infrastructure providers, 10 B2B SaaS engineering tools, and 10 Global Media & Standards organizations) using [Clawdecade's open HTTP readiness auditor](https://clawdecade.com/).

For each domain, we fetched `/`, `/robots.txt`, and `/llms.txt`, parsed RFC 9309 longest-match crawler groups across [22 documented AI and search crawler tokens](https://clawdecade.com/crawlers/), inspected `Content-Signal` directives, and validated `/llms.txt` Markdown structure against `llmstxt.org`.

Full dataset + live re-audit links: **[2026 AI Crawler, Content-Signal & `llms.txt` 50-Site Benchmark](https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/)** ([raw JSON](https://clawdecade.com/data/ai-crawler-benchmark.json)).

---

## Finding 1: Root `/llms.txt` crossed 56% adoption overall — and 90% in Cloud Infrastructure

Out of 50 domains, **28 (56%)** returned HTTP 200 with a valid Markdown `/llms.txt` containing a required `# H1` header:

| Sector | Audited | Valid `/llms.txt` | Disallows `GPTBot` | Disallows `ClaudeBot` | Emits `Content-Signal` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Cloud & Edge Infrastructure** | 10 | **9 / 10 (90%)** | 0 / 10 | 0 / 10 | 5 / 10 (0 `ai-train=no`) |
| **B2B SaaS & Engineering** | 10 | **8 / 10 (80%)** | 1 / 10 | 1 / 10 | 3 / 10 (1 `ai-train=no`) |
| **Developer Frameworks & Docs** | 10 | **6 / 10 (60%)** | 0 / 10 | 0 / 10 | 2 / 10 (0 `ai-train=no`) |
| **AI Labs & Agents** | 10 | **5 / 10 (50%)** | 0 / 10 | 0 / 10 | 1 / 10 (1 `ai-train=no`) |
| **Media, Standards & Reference** | 10 | **0 / 10 (0%)** | 3 / 10 | 4 / 10 | 0 / 10 |

Two details stood out:
- `cloudflare.com` (90 curated links), `stripe.com`, `vercel.com`, `github.com`, `supabase.com`, `linear.app`, `notion.so`, `posthog.com`, `sentry.io`, `datadoghq.com`, `mistral.ai`, `cohere.com`, `cursor.com`, `replicate.com`, and `together.ai` all serve valid root `/llms.txt` files.
- Ironically, both `openai.com` and `anthropic.com` returned `HTTP 404` on root `/llms.txt` (and remember: Google Search Central explicitly states that [Google Search and AI Overviews ignore `llms.txt`](https://clawdecade.com/guides/does-llms-txt-help-google-ai-overviews/)).

---

## Finding 2: 80% of Cloudflare `Content-Signal` adopters leave `ai-train=yes` enabled

**10 of the 50 domains (20% overall — half of the 20 Cloudflare-proxied domains)** emitted a `Content-Signal` directive inside `/robots.txt`.

However, **8 out of 10** (`nuxt.com`, `laravel.com`, `supabase.com`, `fly.io`, `render.com`, `netlify.com`, `sentry.io`, and `intercom.com`) served:

```text
Content-Signal: search=yes, ai-input=yes, ai-train=yes
```

Only **2 domains** (`replicate.com` and `cal.com`) customized the signal to permit RAG/search input while refusing model training (`ai-train=no, ai-input=yes`). If you turn on Cloudflare managed `robots.txt` injection without adjusting the policy, your file explicitly broadcasts `ai-train=yes`. (See our [Cloudflare Content Signals & WAF playbook](https://clawdecade.com/guides/cloudflare-content-signals/).)

---

## Finding 3: Separating AI Search Citations (`OAI-SearchBot`) from Model Training (`GPTBot`) is still rare

OpenAI, Anthropic, Apple, Google, Meta, and Amazon all publish separate mechanisms for search visibility versus model training:
- [OAI-SearchBot vs GPTBot](https://clawdecade.com/crawlers/oai-searchbot-vs-gptbot/)
- [Claude-SearchBot vs ClaudeBot](https://clawdecade.com/crawlers/claude-searchbot-vs-claudebot/)
- [Googlebot vs Google-Extended](https://clawdecade.com/crawlers/googlebot-vs-google-extended/)
- [Applebot vs Applebot-Extended](https://clawdecade.com/crawlers/applebot-vs-applebot-extended/)

In our sample:
- **`figma.com`** cleanly separates **both** OpenAI and Anthropic (`OAI-SearchBot: Allow`, `GPTBot: Disallow`; `Claude-SearchBot: Allow`, `ClaudeBot: Disallow`).
- **`bbc.com`** and **`nytimes.com`** block **both** search citation and training crawlers across OpenAI, Anthropic, and Perplexity while leaving `Googlebot` and `Applebot` open.
- **`reuters.com`** allows `OAI-SearchBot` while blocking `GPTBot` in `robots.txt`, yet returns `HTTP 401` at the edge on unauthenticated page fetches.
- **`stackoverflow.com`** returned `HTTP 418` at the Cloudflare edge even on `/robots.txt`.

---

## Finding 4: 0 of 50 domains have deployed the Oct 2026 IETF `__usage_ai-training` token yet

On October 30, 2026, `draft-kelley-aipref-training-preference-signal-00` introduced `User-agent: __usage_ai-training`, with Google, Microsoft, and OpenAI announcing plans to honor it in 2027.

Five weeks later, **0 out of 50 domains** include `__usage_ai-training` in production `robots.txt`. Furthermore, Section 4.2 of the draft mandates that wildcard groups (`User-agent: *`) **never match** `__usage_ai-training`, and neither Google nor Microsoft enforces it until early 2027 (Microsoft's crawl enforcement starts February 1, 2027). Keep explicit per-vendor training blocks in place alongside `__usage_ai-training` during the transition — full details in [`__usage_ai-training` in `robots.txt`: rules & vendor timelines](https://clawdecade.com/guides/usage-ai-training-robots-txt/).

---

## Test Your Own Domain or Export Framework Configs

- **Run a free 6-check HTTP audit**: `npx clawdecade https://yourdomain.com` or test in browser at [clawdecade.com](https://clawdecade.com/)
- **Generate RFC 9309 search-allow / training-block rules** (plain `robots.txt`, Next.js `app/robots.ts`, Shopify `robots.txt.liquid`, WordPress `mu-plugin`, Nginx): [Free AI `robots.txt` Generator](https://clawdecade.com/tools/ai-robots-txt-generator/)
- **Stack-specific implementation guides (16 frameworks & CDNs)**: [Technical Crawler Control Guides](https://clawdecade.com/guides/)

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). Attribution link: https://clawdecade.com/benchmarks/ai-crawler-llms-txt-adoption/
