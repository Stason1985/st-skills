# ST Skills — 80 AI skills in one command

Russian-language skills for AI agents: a ready `SKILL.md` plus working offline Python 3.12 scripts.
No API keys, no secrets, no paid external services.

## What's inside

**80 skills** in nine packs:

| Блок | Навыков | Цена | Для кого |
|---|---|---|---|
| **Документы и отчёты** (`docs`) | 11 | 2490 ₽ | Бухгалтер, экономист, юрист по договорам |
| **Видео и визуал** (`video`) | 7 | 1490 ₽ | SMM, видеограф, рилс-мейкер |
| **Лиды и продажи** (`lead`) | 6 | 2490 ₽ | Агент, менеджер по продажам, риелтор |
| **Сайт и SEO** (`web`) | 9 | 2990 ₽ | Фрилансер-веб, SEO-специалист, маркетолог |
| **Данные и аналитика** (`data`) | 12 | 2990 ₽ | Аналитик, продакт, бухгалтер |
| **Разработка и код** (`dev`) | 15 | 3490 ₽ | Разработчик, DevOps, ИИ-инженер |
| **Дизайн и бренд** (`design`) | 4 | 1990 ₽ | Дизайнер, моушн-дизайнер, бренд-менеджер |
| **Контент и текст** (`content`) | 15 | 2990 ₽ | Копирайтер, редактор, SMM |
| **Операционка и процессы** (`ops`) | 12 | 2490 ₽ | Руководитель, продюсер, операционщик |
| **Анализ рынка и быстрый рост** (`market`) | 6 | 3490 ₽ | Аналитик, маркетолог, собственник бизнеса |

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

## Commands

| Command | What it does |
|---|---|
| `npx -y @szhmi/st-skills` | install all 86 skills |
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
skills.json                 — skill manifest (80)
packs.json                  — the nine packs and prices
bin/st-skills.mjs           — installer (same as in the npm package)
```

Install from the repository:

```bash
npx -y skills add Stason1985/st-skills
```

Or the whole set in one command via npm: `npx -y @szhmi/st-skills`.

## Prices

- Single skill — **990 RUB**.
- Pack — fixed price: docs 2490 RUB, video 1490 RUB, lead 2490 RUB, web 2990 RUB, data 2990 RUB, dev 3490 RUB, design 1990 RUB, content 2990 RUB, ops 2490 RUB.
- Full collection — **4990 RUB** (Полная коллекция: 100 навыков одним установщиком).
- Agent/MCP plan — 4990 RUB.

Prices are pinned in `packs.json` and `skills.json`.

## Skill roster

| Навык | Блок | npm-пакет | Цена |
|---|---|---|---|
| `blog-outline` | Контент и текст | `@szhmi/blog-outline-spru` | 990 ₽ |
| `cold-email` | Контент и текст | `cold-email-spru` | 990 ₽ |
| `fact-check-lite` | Контент и текст | `@szhmi/fact-check-lite-spru` | 990 ₽ |
| `glossary` | Контент и текст | `@szhmi/glossary-spru` | 0 ₽ |
| `interview-notes` | Контент и текст | `@szhmi/interview-notes-spru` | 990 ₽ |
| `meeting-notes` | Контент и текст | `meeting-notes-spru` | 990 ₽ |
| `newsletter-draft` | Контент и текст | `@szhmi/newsletter-draft-spru` | 990 ₽ |
| `plain-translate` | Контент и текст | `@szhmi/plain-translate-spru` | 990 ₽ |
| `quote-card` | Контент и текст | `@szhmi/quote-card-spru` | 990 ₽ |
| `readability` | Контент и текст | `@szhmi/readability-spru` | 990 ₽ |
| `research-brief` | Контент и текст | `@szhmi/research-brief-spru` | 990 ₽ |
| `style-guide` | Контент и текст | `@szhmi/style-guide-spru` | 990 ₽ |
| `summarize` | Контент и текст | `@szhmi/summarize-spru` | 0 ₽ |
| `text-humanizer` | Контент и текст | `@szhmi/text-humanizer-spru` | 990 ₽ |
| `tone-editor` | Контент и текст | `@szhmi/tone-editor-spru` | 990 ₽ |
| `anomaly-scan` | Данные и аналитика | `@szhmi/anomaly-scan-spru` | 990 ₽ |
| `budget-check` | Данные и аналитика | `@szhmi/budget-check-spru` | 990 ₽ |
| `cohort-lite` | Данные и аналитика | `@szhmi/cohort-lite-spru` | 990 ₽ |
| `correlation-scan` | Данные и аналитика | `@szhmi/correlation-scan-spru` | 990 ₽ |
| `data-dictionary` | Данные и аналитика | `@szhmi/data-dictionary-spru` | 990 ₽ |
| `expense-categorize` | Данные и аналитика | `@szhmi/expense-categorize-spru` | 990 ₽ |
| `forecast-simple` | Данные и аналитика | `@szhmi/forecast-simple-spru` | 1490 ₽ |
| `log-parser` | Данные и аналитика | `@szhmi/log-parser-spru` | 1490 ₽ |
| `metric-defs` | Данные и аналитика | `@szhmi/metric-defs-spru` | 0 ₽ |
| `pivot-lite` | Данные и аналитика | `@szhmi/pivot-lite-spru` | 990 ₽ |
| `price-tracker` | Данные и аналитика | `@szhmi/price-tracker-spru` | 990 ₽ |
| `spreadsheet-insights` | Данные и аналитика | `@szhmi/spreadsheet-insights-spru` | 990 ₽ |
| `survey-parse` | Данные и аналитика | `@szhmi/survey-parse-spru` | 990 ₽ |
| `top-n-report` | Данные и аналитика | `@szhmi/top-n-report-spru` | 990 ₽ |
| `brand-system` | Дизайн и бренд | `brand-system-spru` | 990 ₽ |
| `design-audit` | Дизайн и бренд | `design-audit-spru` | 990 ₽ |
| `frontend-ui` | Дизайн и бренд | `@szhmi/frontend-ui-spru` | 990 ₽ |
| `motion-rules` | Дизайн и бренд | `motion-rules-spru` | 990 ₽ |
| `palette-from-image` | Дизайн и бренд | `@szhmi/palette-from-image-spru` | 990 ₽ |
| `svg-icon-gen` | Дизайн и бренд | `@szhmi/svg-icon-gen-spru` | 990 ₽ |
| `api-client-gen` | Разработка и код | `@szhmi/api-client-gen-spru` | 1490 ₽ |
| `browser-check` | Разработка и код | `@szhmi/browser-check-spru` | 990 ₽ |
| `deliverability` | Разработка и код | `@szhmi/deliverability-spru` | 990 ₽ |
| `json-schema-gen` | Разработка и код | `@szhmi/json-schema-gen-spru` | 990 ₽ |
| `minimal-code` | Разработка и код | `@szhmi/minimal-code-spru` | 990 ₽ |
| `model-router` | Разработка и код | `@szhmi/model-router-spru` | 990 ₽ |
| `pii-redactor` | Разработка и код | `@szhmi/pii-redactor-spru` | 990 ₽ |
| `plan-verify` | Разработка и код | `@szhmi/plan-verify-spru` | 990 ₽ |
| `pr-description` | Разработка и код | `@szhmi/pr-description-spru` | 990 ₽ |
| `project-map` | Разработка и код | `@szhmi/project-map-spru` | 990 ₽ |
| `secrets-scan` | Разработка и код | `@szhmi/secrets-scan-spru` | 990 ₽ |
| `semver-check` | Разработка и код | `@szhmi/semver-check-spru` | 990 ₽ |
| `skill-mcp-builder` | Разработка и код | `@szhmi/skill-mcp-builder-spru` | 990 ₽ |
| `sql-assistant` | Разработка и код | `sql-assistant-spru` | 990 ₽ |
| `trust-check` | Разработка и код | `@szhmi/trust-check-spru` | 990 ₽ |
| `decision-log` | Документы и отчёты | `@szhmi/decision-log-spru` | 990 ₽ |
| `doc-extract` | Документы и отчёты | `@szhmi/doc-extract-spru` | 990 ₽ |
| `docx-writer` | Документы и отчёты | `@szhmi/docx-writer-spru` | 1490 ₽ |
| `invoice-gen` | Документы и отчёты | `@szhmi/invoice-gen-spru` | 990 ₽ |
| `meeting-agenda` | Документы и отчёты | `@szhmi/meeting-agenda-spru` | 990 ₽ |
| `office-docs` | Документы и отчёты | `@szhmi/office-docs-spru` | 990 ₽ |
| `pdf-report` | Документы и отчёты | `@szhmi/pdf-report-spru` | 990 ₽ |
| `quote-calc` | Документы и отчёты | `@szhmi/quote-calc-spru` | 1490 ₽ |
| `unit-economics` | Документы и отчёты | `@szhmi/unit-economics-spru` | 1490 ₽ |
| `xlsx-formulas` | Документы и отчёты | `@szhmi/xlsx-formulas-spru` | 990 ₽ |
| `ad-copy` | Лиды и продажи | `@szhmi/ad-copy-spru` | 990 ₽ |
| `cold-call-script` | Лиды и продажи | `@szhmi/cold-call-script-spru` | 990 ₽ |
| `lead-qualifier` | Лиды и продажи | `@szhmi/lead-qualifier-spru` | 990 ₽ |
| `lead-score` | Лиды и продажи | `@szhmi/lead-score-spru` | 990 ₽ |
| `pricing-copy` | Лиды и продажи | `@szhmi/pricing-copy-spru` | 990 ₽ |
| `competitor-deep-dive` | Анализ рынка и быстрый рост | `@szhmi/competitor-deep-dive-spru` | 990 ₽ |
| `demand-trends` | Анализ рынка и быстрый рост | `@szhmi/demand-trends-spru` | 990 ₽ |
| `growth-plan-fast` | Анализ рынка и быстрый рост | `@szhmi/growth-plan-fast-spru` | 990 ₽ |
| `market-report` | Анализ рынка и быстрый рост | `@szhmi/market-report-spru` | 990 ₽ |
| `market-sizing` | Анализ рынка и быстрый рост | `@szhmi/market-sizing-spru` | 990 ₽ |
| `price-positioning` | Анализ рынка и быстрый рост | `@szhmi/price-positioning-spru` | 990 ₽ |
| `markdown-toc` | Операционка и процессы | `@szhmi/markdown-toc-spru` | 990 ₽ |
| `okr-draft` | Операционка и процессы | `@szhmi/okr-draft-spru` | 990 ₽ |
| `prompt-template` | Операционка и процессы | `@szhmi/prompt-template-spru` | 990 ₽ |
| `ffmpeg-recipe` | Видео и визуал | `@szhmi/ffmpeg-recipe-spru` | 1490 ₽ |
| `storyboard-cards` | Видео и визуал | `@szhmi/storyboard-cards-spru` | 990 ₽ |
| `subtitle-srt` | Видео и визуал | `@szhmi/subtitle-srt-spru` | 1490 ₽ |
| `thumbnail-plan` | Видео и визуал | `@szhmi/thumbnail-plan-spru` | 1490 ₽ |
| `video-studio` | Видео и визуал | `video-studio-spru` | 990 ₽ |
| `keyword-density` | Сайт и SEO | `@szhmi/keyword-density-spru` | 990 ₽ |
| `landing-composer` | Сайт и SEO | `landing-composer-spru` | 990 ₽ |
| `page-anatomy` | Сайт и SEO | `@szhmi/page-anatomy-spru` | 990 ₽ |
| `page-speed-checklist` | Сайт и SEO | `@szhmi/page-speed-checklist-spru` | 990 ₽ |
| `redirect-map` | Сайт и SEO | `@szhmi/redirect-map-spru` | 990 ₽ |
| `robots-gen` | Сайт и SEO | `@szhmi/robots-gen-spru` | 990 ₽ |
| `sitemap-gen` | Сайт и SEO | `@szhmi/sitemap-gen-spru` | 990 ₽ |

## License

MIT — see `LICENSE`. Original code and texts, fully offline, Python 3.12.
