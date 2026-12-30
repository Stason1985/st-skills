# ST Skills — 82 AI-навыков одной командой

Русскоязычные навыки для ИИ-агентов: готовый `SKILL.md` + рабочие офлайн-скрипты на Python 3.12.
Без API-ключей, без секретов, без платных внешних сервисов.

## Что внутри

**82 навыков** в 10 блоках:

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

Полный состав — таблица ниже и в `skills.json`.

## Установка

Все навыки сразу:

```bash
npx -y @szhmi/st-skills
```

Один блок (например, документы):

```bash
npx -y @szhmi/st-skills pack docs
```

Один навык:

```bash
npx -y @szhmi/st-skills add docx-writer
```

Через репозиторий (для Claude Code / Codex / Cursor):

```bash
npx -y skills add Stason1985/st-skills
```

## Команды

| Команда | Что делает |
|---|---|
| `npx -y @szhmi/st-skills` | установить все 82 навыков |
| `npx -y @szhmi/st-skills list` | каталог навыков с блоками и ценами |
| `npx -y @szhmi/st-skills packs` | девять блоков с составом и ценами |
| `npx -y @szhmi/st-skills pack <id>` | установить блок (`docs`, `video`, `lead`, `web`, `data`, `dev`, `design`, `content`, `ops`, `market`) |
| `npx -y @szhmi/st-skills add <name>` | установить один навык |
| `npx -y @szhmi/st-skills verify` | проверить, что навыки установлены |

Куда ставится: `~/.agents/skills/` и `~/.claude/skills/` (если каталог `~/.claude` есть).
Другой путь: `npx -y @szhmi/st-skills --dir ./skills`.

## Структура репозитория

```
skills/<slug>/SKILL.md      — инструкция навыка
skills/<slug>/SKILL.en.md   — английская версия
skills/<slug>/scripts/      — рабочие офлайн-скрипты (Python 3.12)
skills/<slug>/examples/     — примеры и демо
skills.json                 — манифест навыков (82)
packs.json                  — 10 блоков и цены
bin/st-skills.mjs           — установщик (тот же, что в npm-пакете)
```

Установка из репозитория:

```bash
npx -y skills add Stason1985/st-skills
```

Или весь набор одной командой через npm: `npx -y @szhmi/st-skills`.

## Цены

- Навык поштучно — **990 ₽**.
- Блок (пакет) — фиксированная цена: docs 2490 ₽, video 1490 ₽, lead 2490 ₽, web 2990 ₽, data 2990 ₽, dev 3490 ₽, design 1990 ₽, content 2990 ₽, ops 2490 ₽, market 3490 ₽.
- Полная коллекция — **4990 ₽** (Полная коллекция: 82 навыков одним установщиком).
- Тариф для агентских сценариев (MCP) — 4990 ₽.

Цены зафиксированы в `packs.json` и `skills.json` пакета.

## Состав навыков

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

## Лицензия

MIT — см. `LICENSE`. Код и тексты оригинальные, офлайн, Python 3.12.
