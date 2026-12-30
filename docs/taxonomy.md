# Таксономия навыков S.T. Skills

Все навыки репозитория разложены по 9 категориям. Список категорий
зафиксирован в `taxonomy.json` — этот файл является источником правды
для линтера `tools/lint_skills.py` и генератора `tools/skill_manifest.py`.

| Категория | slug | Навыков | Что внутри |
|---|---|---|---|
| Маркетинг и контент для продаж (`marketing`) | `marketing` | 13 | Рекламные тексты, письма, посты и описания, которые готовятся под задачу продаж. |
| Продажи и работа с лидами (`sales`) | `sales` | 6 | Холодные письма, сценарии звонков, оценка лидов и страницы с ценами. |
| Качество сайтов и веб-продуктов (`web-quality`) | `web-quality` | 10 | Аудиты доступности, производительности, UX и оформления веб-страниц. |
| Данные и аналитика (`data`) | `data` | 12 | Разбор данных, словари, аномалии, корреляции и когортный анализ. |
| Финансы и учёт (`finance`) | `finance` | 5 | Бюджеты, счета, расходы, прогнозы и финансовые проверки. |
| Операции и процессы (`ops`) | `ops` | 6 | Планы, цели, журнал решений, карта проекта и проверка исполнения. |
| Инфраструктура агентов и разработка (`agent-infra`) | `agent-infra` | 10 | MCP-навыки, маршрутизация моделей, API-клиенты, схемы JSON и пайплайны. |
| Работа с контентом и текстом (`content`) | `content` | 14 | Суммаризация, встречи, конкурентный анализ, исследования и калькуляторы. |
| Риск, безопасность и приватность (`risk`) | `risk` | 7 | Секреты, персональные данные, доставляемость, доверие и безопасность. |

## Категории подробно

### Маркетинг и контент для продаж (`marketing`)

Рекламные тексты, письма, посты и описания, которые готовятся под задачу продаж.

Навыки:
- `ad-copy-generator`
- `blog-outline-builder`
- `newsletter-draft-writer`
- `pr-description`
- `robots-txt-generator`
- `sitemap-xml-generator`
- `redirect-map`
- `brand-system`
- `style-guide`
- `palette-from-image`
- `svg-icon-gen`
- `motion-rules`
- `thumbnail-plan`

### Продажи и работа с лидами (`sales`)

Холодные письма, сценарии звонков, оценка лидов и страницы с ценами.

Навыки:
- `cold-email-writer`
- `cold-call-script-writer`
- `lead-scoring-rubric`
- `pricing-page-copywriter`
- `price-monitoring-tracker`
- `quote-calc`

### Качество сайтов и веб-продуктов (`web-quality`)

Аудиты доступности, производительности, UX и оформления веб-страниц.

Навыки:
- `browser-qa-check`
- `frontend-ui-review`
- `web-performance-auditor`
- `a11y-audit`
- `design-audit`
- `content-audit`
- `landing-page-anatomy`
- `landing-composer`
- `seo-audit`
- `keyword-research`

### Данные и аналитика (`data`)

Разбор данных, словари, аномалии, корреляции и когортный анализ.

Навыки:
- `anomaly-scan`
- `cohort`
- `correlation-scan`
- `data-dictionary`
- `metric-defs`
- `pivot`
- `spreadsheet-insight-analyzer`
- `sql-explainer-optimizer`
- `sql-migration-planner`
- `xlsx-formulas`
- `top-n-report`
- `log-parser`

### Финансы и учёт (`finance`)

Бюджеты, счета, расходы, прогнозы и финансовые проверки.

Навыки:
- `budget-check`
- `expense-categorizer`
- `invoice-generator`
- `forecast-simple`
- `unit-economics-calculator`

### Операции и процессы (`ops`)

Планы, цели, журнал решений, карта проекта и проверка исполнения.

Навыки:
- `okr-drafting-assistant`
- `decision-log`
- `project-map`
- `plan-verification-check`
- `calendar-plan`
- `market-research-report`

### Инфраструктура агентов и разработка (`agent-infra`)

MCP-навыки, маршрутизация моделей, API-клиенты, схемы JSON и пайплайны.

Навыки:
- `mcp-skill-builder`
- `llm-model-router`
- `api-client-generator`
- `json-schema-generator`
- `code-redundancy-auditor`
- `test-case-generator`
- `semver-check`
- `video-studio`
- `ffmpeg-recipe`
- `subtitle-srt`

### Работа с контентом и текстом (`content`)

Суммаризация, встречи, конкурентный анализ, исследования и калькуляторы.

Навыки:
- `text-summarizer`
- `meeting-notes-summarizer`
- `competitor-deep-dive`
- `tam-sam-som-calculator`
- `demand-trends`
- `growth-plan-90d`
- `office-doc-generator`
- `pdf-report-builder`
- `document-extractor`
- `docx-writer`
- `markdown-toc`
- `plain-translate`
- `storyboard-card-writer`
- `tone-of-voice-editor`

### Риск, безопасность и приватность (`risk`)

Секреты, персональные данные, доставляемость, доверие и безопасность.

Навыки:
- `secrets-scan`
- `pii-redactor`
- `trust-signal-auditor`
- `deliverability`
- `i18n-audit`
- `survey-parse`
- `citation-fact-checker`

## Подгруппы

Подгруппы пересекают категории и описывают один тип задачи.

- **sales-outreach**: `cold-email-writer`, `cold-call-script-writer`, `email-sequence-planner`, `sales-playbook-builder`
- **audits**: `a11y-audit`, `design-audit`, `content-audit`, `seo-audit`

## Навыки с повышенными требованиями к приватности

Для этих навыков в описании указано, что именно не попадает в лог и наружу.

### `secrets-scan`

- Суть: Ищет секреты в коде и маскирует совпадения в отчёте.
- Приватность: в лог уходят только маскированные совпадения; исходный файл не меняется.

### `cold-email-writer`

- Суть: Готовит письма по входным данным клиента.
- Приватность: не отправляет письма сам; персональные данные клиента не логируются.

### `lead-scoring-rubric`

- Суть: Оценивает лид по входным признакам.
- Приватность: не связывается с CRM и не передаёт данные наружу.

### `invoice-generator`

- Суть: Формирует счёт по входным позициям.
- Приватность: не выставляет счёт в системе учёта; реквизиты берутся только из входа.

### `pii-redactor`

- Суть: Маскирует персональные данные в тексте.
- Приватность: работает локально: маскирование обратимо только по исходному тексту.

### `deliverability`

- Суть: Проверяет текст на спам-признаки и доставляемость.
- Приватность: не отправляет письма и не проверяет реальные почтовые ящики.

### `cold-call-script-writer`

- Суть: Готовит сценарий звонка по входным данным.
- Приватность: не звонит и не обещает результаты, которых нет во входе.

### `email-sequence-planner`

- Суть: Планирует цепочку писем.
- Приватность: не отправляет письма и не проверяет доставляемость.

## Как пользоваться

1. Найти подходящий навык: `python tools/skill_index_search.py "нужно написать холодное письмо"`.
2. Проверить, что категория навыка совпадает с ожидаемой: `python tools/skill_manifest.py --index`.
3. Прогнать линтер перед публикацией: `python tools/lint_skills.py`.
