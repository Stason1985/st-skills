# ST Skills — 82 AI skills in one command

Russian-language skills for AI agents: a ready `SKILL.md` plus working offline Python 3.12 scripts.
No API keys, no secrets, no paid external services.

## What's inside

**82 skills** in 10 packs:

| Блок | Навыков | Цена | Для кого |
|---|---|---|---|
| **Документы и отчёты** (`docs`) | 12 | 2490 ₽ | Бухгалтер, экономист, юрист по договорам |
| **Видео и визуал** (`video`) | 6 | 1490 ₽ | SMM, видеограф, рилс-мейкер |
| **Лиды и продажи** (`lead`) | 3 | 2490 ₽ | Агент, менеджер по продажам, риелтор |
| **Сайт и SEO** (`web`) | 10 | 2990 ₽ | Фрилансер-веб, SEO-специалист, маркетолог |
| **Данные и аналитика** (`data`) | 18 | 2990 ₽ | Аналитик, продакт, бухгалтер |
| **Разработка и код** (`dev`) | 15 | 3490 ₽ | Разработчик, DevOps, ИИ-инженер |
| **Дизайн и бренд** (`design`) | 3 | 1990 ₽ | Дизайнер, моушн-дизайнер, бренд-менеджер |
| **Контент и текст** (`content`) | 7 | 2990 ₽ | Копирайтер, редактор, SMM |
| **Операционка и процессы** (`ops`) | 6 | 2490 ₽ | Руководитель, продюсер, операционщик |
| **Анализ рынка и быстрый рост** (`market`) | 2 | 3490 ₽ | Аналитик, маркетолог, собственник бизнеса |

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
| `npx -y @szhmi/st-skills` | install all 82 skills |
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

- Single skill — **990 RUB**.
- Pack — fixed price: docs 2490 RUB, video 1490 RUB, lead 2490 RUB, web 2990 RUB, data 2990 RUB, dev 3490 RUB, design 1990 RUB, content 2990 RUB, ops 2490 RUB.
- Full collection — **4990 RUB** (Полная коллекция: 82 навыка одним установщиком).
- Agent/MCP plan — 4990 RUB.

Prices are pinned in `packs.json` and `skills.json`.

## Skill roster

| Навык | Блок | npm-пакет | Цена |
|---|---|---|---|
| `ad-copy` | Контент и текст | `ad-copy-spru` | 990 ₽ |
| `i18n-audit` | Контент и текст | `i18n-audit-spru` | 990 ₽ |
| `newsletter-draft` | Контент и текст | `newsletter-draft-spru` | 990 ₽ |
| `plain-translate` | Контент и текст | `plain-translate-spru` | 990 ₽ |
| `style-guide` | Контент и текст | `style-guide-spru` | 990 ₽ |
| `tone-editor` | Контент и текст | `tone-editor-spru` | 990 ₽ |
| `trust-check` | Контент и текст | `trust-check-spru` | 990 ₽ |
| `anomaly-scan` | Данные и аналитика | `anomaly-scan-spru` | 1490 ₽ |
| `cohort` | Данные и аналитика | `cohort-spru` | 1490 ₽ |
| `competitor-deep-dive` | Данные и аналитика | `competitor-deep-dive-spru` | 1490 ₽ |
| `correlation-scan` | Данные и аналитика | `correlation-scan-spru` | 1490 ₽ |
| `forecast-simple` | Данные и аналитика | `forecast-simple-spru` | 1490 ₽ |
| `growth-plan-fast` | Данные и аналитика | `growth-plan-fast-spru` | 1490 ₽ |
| `invoice-gen` | Данные и аналитика | `invoice-gen-spru` | 1490 ₽ |
| `json-schema-gen` | Данные и аналитика | `json-schema-gen-spru` | 1490 ₽ |
| `metric-defs` | Данные и аналитика | `metric-defs-spru` | 1490 ₽ |
| `pivot` | Данные и аналитика | `pivot-spru` | 1490 ₽ |
| `price-tracker` | Данные и аналитика | `price-tracker-spru` | 1490 ₽ |
| `quote-calc` | Данные и аналитика | `quote-calc-spru` | 1490 ₽ |
| `research-brief` | Данные и аналитика | `research-brief-spru` | 1490 ₽ |
| `spreadsheet-insights` | Данные и аналитика | `spreadsheet-insights-spru` | 1490 ₽ |
| `sql-assistant` | Данные и аналитика | `sql-assistant-spru` | 1490 ₽ |
| `sql-migrate` | Данные и аналитика | `sql-migrate-spru` | 1490 ₽ |
| `survey-parse` | Данные и аналитика | `survey-parse-spru` | 1490 ₽ |
| `xlsx-formulas` | Данные и аналитика | `xlsx-formulas-spru` | 1490 ₽ |
| `a11y-audit` | Дизайн и бренд | `a11y-audit-spru` | 1490 ₽ |
| `brand-system` | Дизайн и бренд | `brand-system-spru` | 1490 ₽ |
| `deliverability` | Дизайн и бренд | `deliverability-spru` | 1490 ₽ |
| `api-client-gen` | Разработка и код | `api-client-gen-spru` | 990 ₽ |
| `calendar-plan` | Разработка и код | `calendar-plan-spru` | 990 ₽ |
| `data-dictionary` | Разработка и код | `data-dictionary-spru` | 990 ₽ |
| `decision-log` | Разработка и код | `decision-log-spru` | 990 ₽ |
| `ffmpeg-recipe` | Разработка и код | `ffmpeg-recipe-spru` | 990 ₽ |
| `log-parser` | Разработка и код | `log-parser-spru` | 990 ₽ |
| `minimal-code` | Разработка и код | `minimal-code-spru` | 990 ₽ |
| `palette-from-image` | Разработка и код | `palette-from-image-spru` | 990 ₽ |
| `pii-redactor` | Разработка и код | `pii-redactor-spru` | 990 ₽ |
| `pricing-copy` | Разработка и код | `pricing-copy-spru` | 990 ₽ |
| `project-map` | Разработка и код | `project-map-spru` | 990 ₽ |
| `secrets-scan` | Разработка и код | `secrets-scan-spru` | 990 ₽ |
| `semver-check` | Разработка и код | `semver-check-spru` | 990 ₽ |
| `svg-icon-gen` | Разработка и код | `svg-icon-gen-spru` | 990 ₽ |
| `test-gen` | Разработка и код | `test-gen-spru` | 990 ₽ |
| `content-audit` | Документы и отчёты | `content-audit-spru` | 990 ₽ |
| `doc-extract` | Документы и отчёты | `doc-extract-spru` | 990 ₽ |
| `docx-writer` | Документы и отчёты | `docx-writer-spru` | 990 ₽ |
| `expense-categorize` | Документы и отчёты | `expense-categorize-spru` | 990 ₽ |
| `fact-check` | Документы и отчёты | `fact-check-spru` | 990 ₽ |
| `markdown-toc` | Документы и отчёты | `markdown-toc-spru` | 990 ₽ |
| `market-report` | Документы и отчёты | `market-report-spru` | 990 ₽ |
| `meeting-notes` | Документы и отчёты | `meeting-notes-spru` | 990 ₽ |
| `office-docs` | Документы и отчёты | `office-docs-spru` | 990 ₽ |
| `pdf-report` | Документы и отчёты | `pdf-report-spru` | 990 ₽ |
| `summarize` | Документы и отчёты | `summarize-spru` | 990 ₽ |
| `top-n-report` | Документы и отчёты | `top-n-report-spru` | 990 ₽ |
| `cold-call-script` | Лиды и продажи | `cold-call-script-spru` | 990 ₽ |
| `cold-email` | Лиды и продажи | `cold-email-spru` | 990 ₽ |
| `lead-score` | Лиды и продажи | `lead-score-spru` | 990 ₽ |
| `demand-trends` | Анализ рынка и быстрый рост | `demand-trends-spru` | 1490 ₽ |
| `market-sizing` | Анализ рынка и быстрый рост | `market-sizing-spru` | 1490 ₽ |
| `budget-check` | Операционка и процессы | `budget-check-spru` | 990 ₽ |
| `mcp-skill-builder` | Операционка и процессы | `mcp-skill-builder-spru` | 990 ₽ |
| `okr-draft` | Операционка и процессы | `okr-draft-spru` | 990 ₽ |
| `plan-verify` | Операционка и процессы | `plan-verify-spru` | 990 ₽ |
| `pr-description` | Операционка и процессы | `pr-description-spru` | 990 ₽ |
| `unit-economics` | Операционка и процессы | `unit-economics-spru` | 990 ₽ |
| `browser-check` | Видео и визуал | `browser-check-spru` | 1490 ₽ |
| `motion-rules` | Видео и визуал | `motion-rules-spru` | 1490 ₽ |
| `storyboard-cards` | Видео и визуал | `storyboard-cards-spru` | 1490 ₽ |
| `subtitle-srt` | Видео и визуал | `subtitle-srt-spru` | 1490 ₽ |
| `thumbnail-plan` | Видео и визуал | `thumbnail-plan-spru` | 1490 ₽ |
| `video-studio` | Видео и визуал | `video-studio-spru` | 1490 ₽ |
| `blog-outline` | Сайт и SEO | `blog-outline-spru` | 1490 ₽ |
| `design-audit` | Сайт и SEO | `design-audit-spru` | 1490 ₽ |
| `frontend-ui` | Сайт и SEO | `frontend-ui-spru` | 1490 ₽ |
| `landing-composer` | Сайт и SEO | `landing-composer-spru` | 1490 ₽ |
| `model-router` | Сайт и SEO | `model-router-spru` | 1490 ₽ |
| `page-anatomy` | Сайт и SEO | `page-anatomy-spru` | 1490 ₽ |
| `page-speed-checklist` | Сайт и SEO | `page-speed-checklist-spru` | 1490 ₽ |
| `redirect-map` | Сайт и SEO | `redirect-map-spru` | 1490 ₽ |
| `robots-gen` | Сайт и SEO | `robots-gen-spru` | 1490 ₽ |
| `sitemap-gen` | Сайт и SEO | `sitemap-gen-spru` | 1490 ₽ |

## License

MIT — see `LICENSE`. Original code and texts, fully offline, Python 3.12.
