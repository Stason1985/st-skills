# ST Skills — 83 AI skills in one command

Russian-language skills for AI agents: a ready `SKILL.md` plus working offline Python 3.12 scripts.
No API keys, no secrets, no paid external services.

## What's inside

**83 skills** in 9 packs:

| Блок | Навыков | Цена | Для кого |
|---|---|---|---|
| **Маркетинг и контент-продвижение** (`marketing`) | 13 | 0 ₽ | 13 навыков |
| **Продажи и outreach** (`sales`) | 6 | 0 ₽ | 6 навыков |
| **Качество веба** (`web-quality`) | 10 | 0 ₽ | 10 навыков |
| **Данные и аналитика** (`data`) | 12 | 0 ₽ | 12 навыков |
| **Финансы и расчёты** (`finance`) | 5 | 0 ₽ | 5 навыков |
| **Операции и планирование** (`ops`) | 6 | 0 ₽ | 6 навыков |
| **Инфраструктура агента** (`agent-infra`) | 10 | 0 ₽ | 10 навыков |
| **Контент и документы** (`content`) | 14 | 0 ₽ | 14 навыков |
| **Безопасность и риск** (`risk`) | 7 | 0 ₽ | 7 навыков |

Full roster below and in `skills.json`.

## Install

All skills at once:

```bash
npx -y @szhmi/st-skills
```

One pack (documents, for example):

```bash
npx -y @szhmi/st-skills pack docs
```

A single skill:

```bash
npx -y @szhmi/st-skills add docx-writer
```

Via the repository (Claude Code / Codex / Cursor):

```bash
npx -y skills add Stason1985/st-skills
```

### Where else you can install it

| Platform | How |
|---|---|
| Claude Code | `/plugin marketplace add Stason1985/st-skills`, then `/plugin install st-skills` |
| Cursor | `npx -y skills add Stason1985/st-skills` — skills land in `~/.cursor/skills` |
| Codex CLI / Gemini CLI / OpenCode | `npx -y skills add Stason1985/st-skills` |
| MCP agents | `https://st-skills-mcp.spru.run/mcp/<skill>/mcp` — 83 servers, HTTP streamable |
| skills.sh | `npx -y skills add Stason1985/st-skills` — the index reads the same format |
| npm | `npx -y @szhmi/st-skills` |
| Any Agent Skills protocol client | `https://st-skills.ru/.well-known/agent-skills/index.json` |

[![skills.sh](https://skills.sh/b/Stason1985/st-skills)](https://skills.sh/Stason1985/st-skills)

## Commands

| Command | What it does |
|---|---|
| `npx -y @szhmi/st-skills` | install all 83 skills |
| `npx -y @szhmi/st-skills list` | catalogue with packs and prices |
| `npx -y @szhmi/st-skills packs` | the nine packs with contents and prices |
| `npx -y @szhmi/st-skills pack <id>` | install a pack (`docs`, `video`, `lead`, `web`, `data`, `dev`, `design`, `content`, `ops`, `market`) |
| `npx -y @szhmi/st-skills add <name>` | install one skill |
| `npx -y @szhmi/st-skills verify` | check what is installed |

Target directories: `~/.agents/skills/` and `~/.claude/skills/` (when `~/.claude` exists).
Custom path: `npx -y @szhmi/st-skills --dir ./skills`.

## Repository layout

```
skills/<slug>/SKILL.md      — skill instructions
skills/<slug>/SKILL.en.md   — English version
skills/<slug>/scripts/      — working offline scripts (Python 3.12)
skills/<slug>/examples/     — examples and demos
skills.json                 — skill manifest (82)
packs.json                  — the nine packs and prices
bin/st-skills.mjs           — installer (same as in the npm package)
```

Install from the repository:

```bash
npx -y skills add Stason1985/st-skills
```

Or the whole set in one command via npm: `npx -y @szhmi/st-skills`.

## Prices

- **Free Starter Pack** — **0 RUB**, forever, no registration: 10 skills plus the "SEO audit in 4 steps" recipe.
- **Pro Pack** — **19,900 RUB** one-time: 83 skills, recipes, eval reports, updates. One payment, no subscription.
- **Lifetime** — **19,900 RUB** once: the same, forever.
- **Team** — **4,900 RUB/month**: private registry and support. Opens once external MCP calls exist.

No per-skill purchases: 83 separate payments kill conversion. Prices are pinned in `catalog.json`, `packs.json` and `skills.json`.

## Skill roster

| Навык | Блок | npm-пакет | Цена |
|---|---|---|---|
| `api-client-generator` | Инфраструктура агента | `api-client-generator-spru` | 1490 ₽ |
| `code-redundancy-auditor` | Инфраструктура агента | `code-redundancy-auditor-spru` | 1490 ₽ |
| `ffmpeg-recipe` | Инфраструктура агента | `ffmpeg-recipe-spru` | 1490 ₽ |
| `json-schema-generator` | Инфраструктура агента | `json-schema-generator-spru` | 1490 ₽ |
| `llm-model-router` | Инфраструктура агента | `llm-model-router-spru` | 1490 ₽ |
| `mcp-skill-builder` | Инфраструктура агента | `mcp-skill-builder-spru` | 1490 ₽ |
| `semver-check` | Инфраструктура агента | `semver-check-spru` | 1490 ₽ |
| `subtitle-srt` | Инфраструктура агента | `subtitle-srt-spru` | 1490 ₽ |
| `test-case-generator` | Инфраструктура агента | `test-case-generator-spru` | 1490 ₽ |
| `video-studio` | Инфраструктура агента | `video-studio-spru` | 1490 ₽ |
| `competitor-deep-dive` | Контент и документы | `competitor-deep-dive-spru` | 990 ₽ |
| `demand-trends` | Контент и документы | `demand-trends-spru` | 990 ₽ |
| `document-extractor` | Контент и документы | `document-extractor-spru` | 990 ₽ |
| `docx-writer` | Контент и документы | `docx-writer-spru` | 990 ₽ |
| `growth-plan-90d` | Контент и документы | `growth-plan-90d-spru` | 990 ₽ |
| `markdown-toc` | Контент и документы | `markdown-toc-spru` | 990 ₽ |
| `meeting-notes-summarizer` | Контент и документы | `meeting-notes-summarizer-spru` | 990 ₽ |
| `office-doc-generator` | Контент и документы | `office-doc-generator-spru` | 990 ₽ |
| `pdf-report-builder` | Контент и документы | `pdf-report-builder-spru` | 0 ₽ |
| `plain-translate` | Контент и документы | `plain-translate-spru` | 990 ₽ |
| `storyboard-card-writer` | Контент и документы | `storyboard-card-writer-spru` | 990 ₽ |
| `tam-sam-som-calculator` | Контент и документы | `tam-sam-som-calculator-spru` | 990 ₽ |
| `text-summarizer` | Контент и документы | `text-summarizer-spru` | 990 ₽ |
| `tone-of-voice-editor` | Контент и документы | `tone-of-voice-editor-spru` | 990 ₽ |
| `anomaly-scan` | Данные и аналитика | `anomaly-scan-spru` | 1490 ₽ |
| `cohort` | Данные и аналитика | `cohort-spru` | 1490 ₽ |
| `correlation-scan` | Данные и аналитика | `correlation-scan-spru` | 1490 ₽ |
| `data-dictionary` | Данные и аналитика | `data-dictionary-spru` | 1490 ₽ |
| `log-parser` | Данные и аналитика | `log-parser-spru` | 1490 ₽ |
| `metric-defs` | Данные и аналитика | `metric-defs-spru` | 1490 ₽ |
| `pivot` | Данные и аналитика | `pivot-spru` | 1490 ₽ |
| `spreadsheet-insight-analyzer` | Данные и аналитика | `spreadsheet-insight-analyzer-spru` | 1490 ₽ |
| `sql-explainer-optimizer` | Данные и аналитика | `sql-explainer-optimizer-spru` | 1490 ₽ |
| `sql-migration-planner` | Данные и аналитика | `sql-migration-planner-spru` | 1490 ₽ |
| `top-n-report` | Данные и аналитика | `top-n-report-spru` | 1490 ₽ |
| `xlsx-formulas` | Данные и аналитика | `xlsx-formulas-spru` | 1490 ₽ |
| `budget-check` | Финансы и расчёты | `budget-check-spru` | 990 ₽ |
| `expense-categorizer` | Финансы и расчёты | `expense-categorizer-spru` | 990 ₽ |
| `forecast-simple` | Финансы и расчёты | `forecast-simple-spru` | 990 ₽ |
| `invoice-generator` | Финансы и расчёты | `invoice-generator-spru` | 990 ₽ |
| `unit-economics-calculator` | Финансы и расчёты | `unit-economics-calculator-spru` | 990 ₽ |
| `ad-copy-generator` | Маркетинг и контент-продвижение | `ad-copy-generator-spru` | 1490 ₽ |
| `blog-outline-builder` | Маркетинг и контент-продвижение | `blog-outline-builder-spru` | 1490 ₽ |
| `brand-system` | Маркетинг и контент-продвижение | `brand-system-spru` | 1490 ₽ |
| `motion-rules` | Маркетинг и контент-продвижение | `motion-rules-spru` | 1490 ₽ |
| `newsletter-draft-writer` | Маркетинг и контент-продвижение | `newsletter-draft-writer-spru` | 1490 ₽ |
| `palette-from-image` | Маркетинг и контент-продвижение | `palette-from-image-spru` | 1490 ₽ |
| `pr-description` | Маркетинг и контент-продвижение | `pr-description-spru` | 1490 ₽ |
| `redirect-map` | Маркетинг и контент-продвижение | `redirect-map-spru` | 1490 ₽ |
| `robots-txt-generator` | Маркетинг и контент-продвижение | `robots-txt-generator-spru` | 1490 ₽ |
| `sitemap-xml-generator` | Маркетинг и контент-продвижение | `sitemap-xml-generator-spru` | 1490 ₽ |
| `style-guide` | Маркетинг и контент-продвижение | `style-guide-spru` | 1490 ₽ |
| `svg-icon-gen` | Маркетинг и контент-продвижение | `svg-icon-gen-spru` | 1490 ₽ |
| `thumbnail-plan` | Маркетинг и контент-продвижение | `thumbnail-plan-spru` | 1490 ₽ |
| `calendar-plan` | Операции и планирование | `calendar-plan-spru` | 990 ₽ |
| `decision-log` | Операции и планирование | `decision-log-spru` | 990 ₽ |
| `market-research-report` | Операции и планирование | `market-research-report-spru` | 990 ₽ |
| `okr-drafting-assistant` | Операции и планирование | `okr-drafting-assistant-spru` | 990 ₽ |
| `plan-verification-check` | Операции и планирование | `plan-verification-check-spru` | 990 ₽ |
| `project-map` | Операции и планирование | `project-map-spru` | 990 ₽ |
| `citation-fact-checker` | Безопасность и риск | `citation-fact-checker-spru` | 1490 ₽ |
| `deliverability` | Безопасность и риск | `deliverability-spru` | 1490 ₽ |
| `i18n-audit` | Безопасность и риск | `i18n-audit-spru` | 1490 ₽ |
| `pii-redactor` | Безопасность и риск | `pii-redactor-spru` | 1490 ₽ |
| `secrets-scan` | Безопасность и риск | `secrets-scan-spru` | 1490 ₽ |
| `survey-parse` | Безопасность и риск | `survey-parse-spru` | 1490 ₽ |
| `trust-signal-auditor` | Безопасность и риск | `trust-signal-auditor-spru` | 1490 ₽ |
| `cold-call-script-writer` | Продажи и outreach | `cold-call-script-writer-spru` | 1490 ₽ |
| `cold-email-writer` | Продажи и outreach | `cold-email-writer-spru` | 1490 ₽ |
| `lead-scoring-rubric` | Продажи и outreach | `lead-scoring-rubric-spru` | 1490 ₽ |
| `price-monitoring-tracker` | Продажи и outreach | `price-monitoring-tracker-spru` | 1490 ₽ |
| `pricing-page-copywriter` | Продажи и outreach | `pricing-page-copywriter-spru` | 1490 ₽ |
| `quote-calc` | Продажи и outreach | `quote-calc-spru` | 1490 ₽ |
| `a11y-audit` | Качество веба | `a11y-audit-spru` | 1490 ₽ |
| `browser-qa-check` | Качество веба | `browser-qa-check-spru` | 1490 ₽ |
| `content-audit` | Качество веба | `content-audit-spru` | 0 ₽ |
| `design-audit` | Качество веба | `design-audit-spru` | 1490 ₽ |
| `frontend-ui-review` | Качество веба | `frontend-ui-review-spru` | 1490 ₽ |
| `keyword-research` | Качество веба | `keyword-research-spru` | 0 ₽ |
| `landing-composer` | Качество веба | `landing-composer-spru` | 1490 ₽ |
| `landing-page-anatomy` | Качество веба | `landing-page-anatomy-spru` | 0 ₽ |
| `seo-audit` | Качество веба | `seo-audit-spru` | 0 ₽ |
| `web-performance-auditor` | Качество веба | `web-performance-auditor-spru` | 1490 ₽ |

## Telemetry

Telemetry is **enabled by default**. It is anonymous: only a random install id
(uuid), the number of installed skills, the package version, the skill name on
run and the status (`ok`, `exit_<code>` or the exception type) are sent. No
paths, file contents, user input, IP addresses or keys are transmitted.

Disable it:

```bash
npx -y @szhmi/st-skills --no-telemetry
ST_SKILLS_TELEMETRY=0 npx -y @szhmi/st-skills
```

`off` and `false` are accepted too. The `--telemetry` flag is kept for
compatibility and simply turns telemetry on.

## License

MIT — see `LICENSE`. Original code and texts, fully offline, Python 3.12.
