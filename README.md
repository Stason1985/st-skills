# ST Skills — 80 AI-навыков одной командой

Русскоязычные навыки для ИИ-агентов: готовый `SKILL.md` + рабочие офлайн-скрипты на Python 3.12.
Без API-ключей, без секретов, без платных внешних сервисов.

## Что внутри

**80 навыков** в девяти блоках:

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
| `npx -y @szhmi/st-skills` | установить все 80 навыков |
| `npx -y @szhmi/st-skills list` | каталог навыков с блоками и ценами |
| `npx -y @szhmi/st-skills packs` | девять блоков с составом и ценами |
| `npx -y @szhmi/st-skills pack <id>` | установить блок (`docs`, `video`, `lead`, `web`, `data`, `dev`, `design`, `content`, `ops`) |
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
skills.json                 — манифест навыков (80)
packs.json                  — девять блоков и цены
bin/st-skills.mjs           — установщик (тот же, что в npm-пакете)
```

Установка из репозитория:

```bash
npx -y skills add Stason1985/st-skills
```

Или весь набор одной командой через npm: `npx -y @szhmi/st-skills`.

## Цены

- Навык поштучно — **990 ₽**.
- Блок (пакет) — фиксированная цена: docs 2490 ₽, video 1490 ₽, lead 2490 ₽, web 2990 ₽, data 2990 ₽, dev 3490 ₽, design 1990 ₽, content 2990 ₽, ops 2490 ₽.
- Полная коллекция — **4990 ₽** (Полная коллекция: 100 навыков одним установщиком).
- Тариф для агентских сценариев (MCP) — 4990 ₽.

Цены зафиксированы в `packs.json` и `skills.json` пакета.

## Состав навыков

| Навык | Блок | npm-пакет | Цена |
|---|---|---|---|
| `blog-outline` | content | `@szhmi/blog-outline-spru` | 990 ₽ |
| `cold-email` | content | `cold-email-spru` | 990 ₽ |
| `fact-check-lite` | content | `@szhmi/fact-check-lite-spru` | 990 ₽ |
| `glossary` | content | `@szhmi/glossary-spru` | 0 ₽ |
| `interview-notes` | content | `@szhmi/interview-notes-spru` | 990 ₽ |
| `meeting-notes` | content | `meeting-notes-spru` | 990 ₽ |
| `newsletter-draft` | content | `@szhmi/newsletter-draft-spru` | 990 ₽ |
| `plain-translate` | content | `@szhmi/plain-translate-spru` | 990 ₽ |
| `quote-card` | content | `@szhmi/quote-card-spru` | 990 ₽ |
| `readability` | content | `@szhmi/readability-spru` | 990 ₽ |
| `research-brief` | content | `@szhmi/research-brief-spru` | 990 ₽ |
| `style-guide` | content | `@szhmi/style-guide-spru` | 990 ₽ |
| `summarize` | content | `@szhmi/summarize-spru` | 0 ₽ |
| `text-humanizer` | content | `@szhmi/text-humanizer-spru` | 990 ₽ |
| `tone-editor` | content | `@szhmi/tone-editor-spru` | 990 ₽ |
| `anomaly-scan` | data | `@szhmi/anomaly-scan-spru` | 990 ₽ |
| `budget-check` | data | `@szhmi/budget-check-spru` | 990 ₽ |
| `cohort-lite` | data | `@szhmi/cohort-lite-spru` | 990 ₽ |
| `correlation-scan` | data | `@szhmi/correlation-scan-spru` | 990 ₽ |
| `data-dictionary` | data | `@szhmi/data-dictionary-spru` | 990 ₽ |
| `expense-categorize` | data | `@szhmi/expense-categorize-spru` | 990 ₽ |
| `forecast-simple` | data | `@szhmi/forecast-simple-spru` | 1490 ₽ |
| `log-parser` | data | `@szhmi/log-parser-spru` | 1490 ₽ |
| `metric-defs` | data | `@szhmi/metric-defs-spru` | 0 ₽ |
| `pivot-lite` | data | `@szhmi/pivot-lite-spru` | 990 ₽ |
| `price-tracker` | data | `@szhmi/price-tracker-spru` | 990 ₽ |
| `spreadsheet-insights` | data | `@szhmi/spreadsheet-insights-spru` | 990 ₽ |
| `survey-parse` | data | `@szhmi/survey-parse-spru` | 990 ₽ |
| `top-n-report` | data | `@szhmi/top-n-report-spru` | 990 ₽ |
| `brand-system` | design | `brand-system-spru` | 990 ₽ |
| `design-audit` | design | `design-audit-spru` | 990 ₽ |
| `frontend-ui` | design | `@szhmi/frontend-ui-spru` | 990 ₽ |
| `motion-rules` | design | `motion-rules-spru` | 990 ₽ |
| `palette-from-image` | design | `@szhmi/palette-from-image-spru` | 990 ₽ |
| `svg-icon-gen` | design | `@szhmi/svg-icon-gen-spru` | 990 ₽ |
| `api-client-gen` | dev | `@szhmi/api-client-gen-spru` | 1490 ₽ |
| `browser-check` | dev | `@szhmi/browser-check-spru` | 990 ₽ |
| `deliverability` | dev | `@szhmi/deliverability-spru` | 990 ₽ |
| `json-schema-gen` | dev | `@szhmi/json-schema-gen-spru` | 990 ₽ |
| `minimal-code` | dev | `@szhmi/minimal-code-spru` | 990 ₽ |
| `model-router` | dev | `@szhmi/model-router-spru` | 990 ₽ |
| `pii-redactor` | dev | `@szhmi/pii-redactor-spru` | 990 ₽ |
| `plan-verify` | dev | `@szhmi/plan-verify-spru` | 990 ₽ |
| `pr-description` | dev | `@szhmi/pr-description-spru` | 990 ₽ |
| `project-map` | dev | `@szhmi/project-map-spru` | 990 ₽ |
| `secrets-scan` | dev | `@szhmi/secrets-scan-spru` | 990 ₽ |
| `semver-check` | dev | `@szhmi/semver-check-spru` | 990 ₽ |
| `skill-mcp-builder` | dev | `@szhmi/skill-mcp-builder-spru` | 990 ₽ |
| `sql-assistant` | dev | `sql-assistant-spru` | 990 ₽ |
| `trust-check` | dev | `@szhmi/trust-check-spru` | 990 ₽ |
| `decision-log` | docs | `@szhmi/decision-log-spru` | 990 ₽ |
| `doc-extract` | docs | `@szhmi/doc-extract-spru` | 990 ₽ |
| `docx-writer` | docs | `@szhmi/docx-writer-spru` | 1490 ₽ |
| `invoice-gen` | docs | `@szhmi/invoice-gen-spru` | 990 ₽ |
| `meeting-agenda` | docs | `@szhmi/meeting-agenda-spru` | 990 ₽ |
| `office-docs` | docs | `@szhmi/office-docs-spru` | 990 ₽ |
| `pdf-report` | docs | `@szhmi/pdf-report-spru` | 990 ₽ |
| `quote-calc` | docs | `@szhmi/quote-calc-spru` | 1490 ₽ |
| `unit-economics` | docs | `@szhmi/unit-economics-spru` | 1490 ₽ |
| `xlsx-formulas` | docs | `@szhmi/xlsx-formulas-spru` | 990 ₽ |
| `ad-copy` | lead | `@szhmi/ad-copy-spru` | 990 ₽ |
| `cold-call-script` | lead | `@szhmi/cold-call-script-spru` | 990 ₽ |
| `lead-qualifier` | lead | `@szhmi/lead-qualifier-spru` | 990 ₽ |
| `lead-score` | lead | `@szhmi/lead-score-spru` | 990 ₽ |
| `pricing-copy` | lead | `@szhmi/pricing-copy-spru` | 990 ₽ |
| `markdown-toc` | ops | `@szhmi/markdown-toc-spru` | 990 ₽ |
| `okr-draft` | ops | `@szhmi/okr-draft-spru` | 990 ₽ |
| `prompt-template` | ops | `@szhmi/prompt-template-spru` | 990 ₽ |
| `ffmpeg-recipe` | video | `@szhmi/ffmpeg-recipe-spru` | 1490 ₽ |
| `storyboard-cards` | video | `@szhmi/storyboard-cards-spru` | 990 ₽ |
| `subtitle-srt` | video | `@szhmi/subtitle-srt-spru` | 1490 ₽ |
| `thumbnail-plan` | video | `@szhmi/thumbnail-plan-spru` | 1490 ₽ |
| `video-studio` | video | `video-studio-spru` | 990 ₽ |
| `keyword-density` | web | `@szhmi/keyword-density-spru` | 990 ₽ |
| `landing-composer` | web | `landing-composer-spru` | 990 ₽ |
| `page-anatomy` | web | `@szhmi/page-anatomy-spru` | 990 ₽ |
| `page-speed-checklist` | web | `@szhmi/page-speed-checklist-spru` | 990 ₽ |
| `redirect-map` | web | `@szhmi/redirect-map-spru` | 990 ₽ |
| `robots-gen` | web | `@szhmi/robots-gen-spru` | 990 ₽ |
| `sitemap-gen` | web | `@szhmi/sitemap-gen-spru` | 990 ₽ |

## Лицензия

MIT — см. `LICENSE`. Код и тексты оригинальные, офлайн, Python 3.12.
