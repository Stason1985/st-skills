## 0.18.0 — Тариф Starter: один навык за 490 ₽

- Новый план `single` (код 5) с префиксом ключа `SK-XXXX-XXXX-XXXX`. Подпись Ed25519 та же, в payload — `plan: "single"` и `skill`; навык входит в подпись, подмена отклоняется.
- Старые ключи `ST-` не сломаны: проверка по префиксу, `ST-` идёт по-старому.
- Поддержано в Python (`tools/st_license.py`, `tools/sign_license.py`) и в JS-CLI (`bin/st-license.mjs`): `single` открывает 5 бесплатных навыков + купленный.
- Выдача: `выдать-ключ.py --plan single --skill price-monitoring-tracker` (490 ₽, ручная оплата по СБП).
- Страница навыка: `/skills/price-monitoring-tracker/`, кнопка «Купить Starter 490 ₽» → `/purchase/?plan=single`.
- Редирект `/skills/price-tracker/` → `/skills/price-monitoring-tracker/`.

# Changelog S.T. Skills

Формат: SemVer. Версия скилла растёт при изменении поведения.

## 0.17.0 — Атрибуция источника трафика
- Установщик `bin/st-skills.mjs` принимает флаг `--src <источник>` (и `--src=<источник>`, переменную `ST_SKILLS_SRC`) и передаёт источник в счётчики: `reddit`, `clawhub`, `github`, `youtube`, `npm`, `direct`, `telegram`, `max`, `instagram`. Неизвестное значение -> `direct`.
- Флаг `--src` не попадает в аргументы навыка при `run <name>`.
- README (RU/EN) и главная страница сайта, `/stats/` и `llms.txt` используют одну и ту же фразу-обещание бренда.
- Навыки, тарифы и число не изменились: 84 навыка, тарифы 0 / 19 900 / 39 900 / 4 900 ₽.

## 0.16.0 — Навык-герой на первом экране и наборы под персону
- Первый экран README и лендинга: один навык-герой с острой болью, команда установки `npx -y @szhmi/st-skills` в первом экране и рядом 5–7 строк «что сказать агенту после установки»; остальные навыки — ниже как каталог.
- `bundles.json`: добавлены наборы под персону «Набор для Excel», «Набор для Git», «Набор для текстов и продаж» (существующие славы навыков, без дублей между наборами); «Набор для документов» — прежний `docs-kit`. Прежние 6 наборов по сценариям не сломаны.
- Генератор бандлов больше не переписывает историю CHANGELOG.
- Навыки, тарифы и число не изменились: 84 навыка, 9 категорий, тарифы 0 / 19 900 / 39 900 / 4 900 ₽.

## 0.15.1 — Починка skill_core при установке навыка
- Устранена ошибка `ModuleNotFoundError: No module named 'skill_core'` при запуске установленного адаптера: пакет `skill_core/` теперь копируется рядом с каталогом навыков (`~/.agents/skill_core`, `~/.claude/skill_core`) при установке, при `agent-link --copy` и при `engine` / `engine update`.
- Импорт `skill_core` во всех 84 адаптерах стал устойчивым к месту установки: перебираются корень пакета, родитель каталога skills, каталог навыка и его родитель — берётся первый, где пакет реально лежит. Только стандартная библиотека.
- Права на запись: существующий `skill_core` не перетирается без `--force`.
- Навыки, тарифы и число не изменились: 84 навыка, тарифы 0 / 19 900 / 39 900 / 4 900 ₽.

## 0.15.0 — Слой навыков без симлинков, полное зеркало на GitHub
- Слой `.agents/skills` больше не состоит из симлинков: канонические навыки лежат в `skills/<slug>`, а индекс `.agents/skills.json` перечисляет все 84 навыка обычным файлом.
- `tools/agent_link.py` разворачивает слой `.agents/skills` из индекса (ссылками или копиями файлов); проверка `tools/agent_manifests_check.py` проверяет индекс и материализатор, самопроверка 17/17.
- Команда `npx -y @szhmi/st-skills@0.15.0 agent-link [--target DIR] [--copy]` разворачивает слой в рабочем каталоге.
- GitHub-репозиторий публикуется целиком через Contents API: 1099 обычных файлов, без потери на слое симлинков.
- Навыки, тарифы и число не изменились: 84 навыка, версии 0.1.0 у каждого.

## 0.14.0 — S.T. Engine: установщик по купленному пакету
- `npx -y @szhmi/st-skills@0.14.0 --key "ST-XXXX-XXXX-XXXX:<подпись>" engine` — ставит набор своего тарифа, проверяет каждый навык его собственным `--self-test` и печатает отчёт.
- Команды: `engine`, `engine verify`, `engine status`, `engine update`.
- Лицензия проверяется офлайн: подпись Ed25519, открытый ключ в `keys/`, тариф и срок внутри ключа.
- Без ключа доступны 5 бесплатных навыков; платный навык — понятная ошибка с тарифом и ценой.
- `tools/sign_license.py` — выпуск ключей покупателям (ручной выпуск).
- Манифесты Codex (`.codex-plugin/`), Gemini CLI (`gemini-extension.json`) и слой `.agents/skills/`.
- Починка бандлов: 6 наборов покрывают все 84 навыка без пересечений.

- **a11y-audit** 0.1.0 (beta) — Аудит доступности (a11y-audit)
- **ad-copy-generator** 0.1.0 (beta) — Ad Copy — тексты объявлений
- **anomaly-scan** 0.1.0 (beta) — Сканер аномалий (anomaly-scan)
- **api-client-generator** 0.1.0 (beta) — API Client Gen — генератор клиента
- **blog-outline-builder** 0.1.0 (beta) — Blog Outline — каркас статьи
- **brand-system** 0.1.0 (beta) — Brand System — дизайн-токены бренда
- **browser-qa-check** 0.1.0 (beta) — Browser Check — проверка веб-флоу по снапшотам
- **budget-check** 0.1.0 (beta) — Budget Check — сверка бюджета
- **calendar-plan** 0.1.0 (beta) — План по календарю (calendar-plan)
- **citation-fact-checker** 0.1.0 (beta) — Fact Check Lite — проверка фактов
- **code-redundancy-auditor** 0.1.0 (beta) — Minimal Code — ревью лишнего кода
- **cohort** 0.1.0 (beta) — Когорты (лайт) (cohort-lite)
- **cold-call-script-writer** 0.1.0 (beta) — Скрипт холодного звонка (cold-call-script-writer)
- **cold-email-writer** 0.1.0 (beta) — Холодная рассылка RU
- **competitor-deep-dive** 0.1.0 (beta) — Competitor Deep Dive — углублённый разбор конкурентов
- **content-audit** 0.1.0 (beta) — Content Audit — читаемость + плотность ключевых слов
- **correlation-scan** 0.1.0 (beta) — Correlation Scan — корреляции в CSV
- **data-dictionary** 0.1.0 (beta) — Словарь данных
- **decision-log** 0.1.0 (beta) — Decision Log — журнал решений
- **deliverability** 0.1.0 (beta) — Deliverability — SPF, DKIM, DMARC и риск баунса
- **demand-trends** 0.1.0 (beta) — Demand Trends — спрос, тренд, прогноз
- **design-audit** 0.1.0 (beta) — Design Audit — ревью вёрстки на шаблонные паттерны
- **dev-workflow-planner** 0.1.0 (beta) — Планировщик системной разработки (dev-workflow-planner)
- **document-extractor** 0.1.0 (beta) — Doc Extract — документы в markdown + оценка токенов
- **docx-writer** 0.1.0 (beta) — DOCX Writer — сборка документа
- **expense-categorizer** 0.1.0 (beta) — Expense Categorize — разбор расходов
- **ffmpeg-recipe** 0.1.0 (beta) — Команды ffmpeg
- **forecast-simple** 0.1.0 (beta) — Простой прогноз ряда
- **frontend-ui-review** 0.1.0 (beta) — Frontend UI — разбор интерфейса и доступность
- **growth-plan-90d** 0.1.0 (beta) — Growth Plan Fast — план достижения цели за минимальный срок
- **i18n-audit** 0.1.0 (beta) — Аудит локализации (i18n-audit)
- **invoice-generator** 0.1.0 (beta) — Генератор счёта (invoice-generator)
- **json-schema-generator** 0.1.0 (beta) — Генератор JSON Schema (json-schema-generator)
- **keyword-research** 0.1.0 (beta) — Keyword Research — семантика страницы
- **landing-composer** 0.1.0 (beta) — Landing Composer — сборка лендинга из брифа
- **landing-page-anatomy** 0.1.0 (beta) — Page Anatomy — карта страницы и чек-лист
- **lead-scoring-rubric** 0.1.0 (beta) — Lead Score — оценка лидов
- **llm-model-router** 0.1.0 (beta) — Model Router — выбор модели и резервная маршрутизация
- **log-parser** 0.1.0 (beta) — Разбор логов
- **markdown-toc** 0.1.0 (beta) — Оглавление Markdown (markdown-toc)
- **market-research-report** 0.1.0 (beta) — Market Research Report — рыночное досье и итоговый отчёт
- **mcp-skill-builder** 0.1.0 (beta) — Skill MCP Builder — генератор скилла и MCP-сервера
- **meeting-notes-summarizer** 0.1.0 (beta) — Конспекты встреч RU
- **metric-defs** 0.1.0 (beta) — Metric Defs — словарь метрик
- **motion-rules** 0.1.0 (beta) — Motion Rules — токены и правила анимации
- **newsletter-draft-writer** 0.1.0 (beta) — Черновик рассылки (newsletter-draft-writer)
- **office-doc-generator** 0.1.0 (beta) — Office Docs — DOCX и PPTX без библиотек
- **okr-drafting-assistant** 0.1.0 (beta) — Черновик OKR (okr-drafting-assistant)
- **palette-from-image** 0.1.0 (beta) — Палитра из картинки
- **pdf-report-builder** 0.1.0 (beta) — PDF Report — отчёт в PDF из Markdown/CSV/JSON
- **pii-redactor** 0.1.0 (beta) — Маскировка персональных данных (pii-redactor)
- **pivot** 0.1.0 (beta) — Сводная таблица из CSV
- **plain-translate** 0.1.0 (beta) — Plain Translate — простым языком
- **plan-verification-check** 0.1.0 (beta) — Plan Verify — планирование с проверкой
- **pr-description** 0.1.0 (beta) — Описание проекта (pr-description)
- **price-monitoring-tracker** 0.1.0 (beta) — Price Tracker — мониторинг цен
- **pricing-page-copywriter** 0.1.0 (beta) — Тексты о цене (pricing-page-copywriter)
- **project-map** 0.1.0 (beta) — Project Map — карта проекта
- **quote-calc** 0.1.0 (beta) — Quote Calc — смета по прайсу
- **redirect-map** 0.1.0 (beta) — Redirect Map — карта редиректов
- **robots-txt-generator** 0.1.0 (beta) — Генератор robots.txt (robots-txt-generator)
- **secrets-scan** 0.1.0 (beta) — Secrets Scan — поиск секретов
- **semver-check** 0.1.0 (beta) — SemVer Check — проверка версий
- **seo-audit** 0.1.0 (beta) — SEO Audit — технический аудит страницы
- **sitemap-xml-generator** 0.1.0 (beta) — Sitemap Gen — карта сайта
- **spreadsheet-insight-analyzer** 0.1.0 (beta) — Spreadsheet Insights — анализ CSV/XLSX без pandas
- **sql-explainer-optimizer** 0.1.0 (beta) — SQL-ассистент
- **sql-migration-planner** 0.1.0 (beta) — План миграции схемы (sql-migration-planner)
- **storyboard-card-writer** 0.1.0 (beta) — Карточки раскадровки (storyboard-card-writer)
- **style-guide** 0.1.0 (beta) — Гайд по стилю (style-guide)
- **subtitle-srt** 0.1.0 (beta) — Субтитры SRT
- **survey-parse** 0.1.0 (beta) — Разбор анкет (survey-parse)
- **svg-icon-gen** 0.1.0 (beta) — Генератор SVG-иконок
- **tam-sam-som-calculator** 0.1.0 (beta) — Market Sizing — оценка объёма рынка
- **test-case-generator** 0.1.0 (beta) — Генератор тест-кейсов (test-case-generator)
- **text-summarizer** 0.1.0 (beta) — Summarize — выжимка текста
- **thumbnail-plan** 0.1.0 (beta) — Thumbnail Plan — план обложек
- **tone-of-voice-editor** 0.1.0 (beta) — Редактор тона (tone-of-voice-editor)
- **top-n-report** 0.1.0 (beta) — Отчёт топ-N
- **trust-signal-auditor** 0.1.0 (beta) — Trust Check — проверка перед отправкой
- **unit-economics-calculator** 0.1.0 (beta) — Unit Economics — юнит-экономика
- **video-studio** 0.1.0 (beta) — Видео-студия
- **web-performance-auditor** 0.1.0 (beta) — Page Speed Checklist — чек-лист скорости
- **xlsx-formulas** 0.1.0 (beta) — Формулы в XLSX (xlsx-formulas)
