# ST Skills — 84 skills in one command

[![Listed in Awesome Agent Skills](https://sagargupta.online/awesome-skills/badge.svg)](https://github.com/Sagargupta16/awesome-skills)

> 84 ready-made work scenarios for your agent: reports, audits, spreadsheets — one install, no API keys, no network.


Russian-language skills for agents: a ready `SKILL.md` plus working offline Python 3.12 scripts.
No API keys, no secrets, no paid external services.

## Hero skill: seo-audit — "why isn't this page ranking?"

The pain: a client sends a URL and asks "why aren't we showing up in search", and the agent has no idea where to start.
The `seo-audit` skill parses an HTML file and returns findings with priorities: P0 — breaks indexing,
P1 — hurts ranking, P2 — minor. Plus an overall score. The report lands on disk — no network, no keys.

```bash
npx -y @szhmi/st-skills
```

This installs the free skills (5 of them, `seo-audit` included) into `~/.agents/skills/` and `~/.claude/skills/`.
All 84 need a tier key: `npx -y @szhmi/st-skills@0.17.0 --key "ST-XXXX-XXXX-XXXX:<signature>" engine`.

Where you came from can be set with `--src` (for example `--src reddit`): `reddit`, `clawhub`, `github`, `youtube`, `npm`, `direct`, `telegram`, `max`, `instagram`. It is an anonymous counter for statistics; telemetry can be turned off with `--no-telemetry`.

### What to say to the agent after installing

1. "Audit this page for technical SEO: `python3 ~/.agents/skills/seo-audit/scripts/seo_audit.py --file page.html`"
2. "Turn the findings into a report: add `--out report.md` and group the list by P0 / P1 / P2."
3. "Go through every P0 finding and tell me what to fix first."
4. "Check the page copy: `content-audit --file page.txt --keywords '...' — give me readability and keyword density`."
5. "Map the page: `landing-page-anatomy --file page.html — return the blocks and the checklist`."
6. "Build a PDF report from the results: `pdf-report-builder --input report.md — the report goes to the client`."
7. "Show what is left: `npx -y @szhmi/st-skills@0.17.0 list` — and name the bundle for my task."

## What's inside

**84 skills** in 9 packs:

| Блок | Навыков | Цена | Для кого |
|---|---|---|---|
| **Маркетинг и контент-продвижение** (`marketing`) | 13 | входит в Pro | 13 навыков |
| **Продажи и outreach** (`sales`) | 6 | входит в Pro | 6 навыков |
| **Качество веба** (`web-quality`) | 10 | входит в Pro | 10 навыков |
| **Данные и аналитика** (`data`) | 12 | входит в Pro | 12 навыков |
| **Финансы и расчёты** (`finance`) | 5 | входит в Pro | 5 навыков |
| **Операции и планирование** (`ops`) | 6 | входит в Pro | 6 навыков |
| **Инфраструктура агента** (`agent-infra`) | 11 | входит в Pro | 11 навыков |
| **Контент и документы** (`content`) | 14 | входит в Pro | 14 навыков |
| **Безопасность и риск** (`risk`) | 7 | входит в Pro | 7 навыков |

Full roster below and in `skills.json`.

## Persona bundles

Not "84 skills", but bundles per job. Every bundle is built from existing skill slugs. The four persona bundles contain no duplicates among themselves: together they cover all 84 skills exactly once.

| Bundle | Skills | What it covers | Install |
|---|---|---|---|
| **Excel bundle** | 17 | formulas, pivot tables, metrics, SQL, budget | `npx -y @szhmi/st-skills@0.17.0 bundle excel-kit` |
| **Git bundle** | 24 | dev plan, versions, dead code, tests, secrets | `npx -y @szhmi/st-skills@0.17.0 bundle git-kit` |
| **Documents bundle** | 14 | PDF/DOCX, reports, meeting notes, translations | `npx -y @szhmi/st-skills@0.17.0 bundle docs-kit` |
| **Texts and sales bundle** | 29 | cold emails, pricing, ads, SEO, page copy | `npx -y @szhmi/st-skills@0.17.0 bundle text-sales-kit` |

These skills are paid (included in Pro Pack), so install them with a tier key:

```
npx -y @szhmi/st-skills@0.17.0 --key "ST-XXXX-XXXX-XXXX:<signature>" bundle excel-kit
```

The six scenario bundles (`sales-kit`, `data-kit`, `frontend-kit`, `docs-kit`, `video-kit`, `ops-kit`) keep working as before — their ids and contents did not change; they are a second view over the same 84 skills.

## Install

All skills at once:

```bash
npx -y @szhmi/st-skills@0.17.0
```

One pack (documents, for example):

```bash
npx -y @szhmi/st-skills@0.17.0 pack marketing
```

A single skill:

```bash
npx -y @szhmi/st-skills@0.17.0 add docx-writer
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
| MCP agents | `https://st-skills-mcp.spru.run/mcp/<skill>/mcp` — 84 servers, HTTP streamable |
| skills.sh | `npx -y skills add Stason1985/st-skills` — the index reads the same format |
| npm | `npx -y @szhmi/st-skills@0.17.0` |
| ClawHub / OpenClaw | `clawhub install @Stason1985/st-<skill>` — every skill is published as `st-<slug>` |
| Any Agent Skills protocol client | `https://st-skills.ru/.well-known/agent-skills/index.json` |

[![skills.sh](https://skills.sh/b/Stason1985/st-skills)](https://skills.sh/Stason1985/st-skills)

## Commands

| Command | What it does |
|---|---|
| `npx -y @szhmi/st-skills@0.17.0` | install all 84 skills |
| `npx -y @szhmi/st-skills@0.17.0 list` | catalogue with packs and prices |
| `npx -y @szhmi/st-skills@0.17.0 packs` | the nine packs with contents and prices |
| `npx -y @szhmi/st-skills@0.17.0 pack <id>` | install a pack (`docs`, `video`, `lead`, `web`, `data`, `dev`, `design`, `content`, `ops`, `market`) |
| `npx -y @szhmi/st-skills@0.17.0 add <name>` | install one skill |
| `npx -y @szhmi/st-skills@0.17.0 verify` | check what is installed |

Target directories: `~/.agents/skills/` and `~/.claude/skills/` (when `~/.claude` exists).
Custom path: `npx -y @szhmi/st-skills@0.17.0 --dir ./skills`.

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

Or the whole set in one command via npm: `npx -y @szhmi/st-skills@0.17.0`.

## Prices

- **Free Starter Pack** — **0 RUB**, forever, no registration: 10 skills plus the "SEO audit in 4 steps" recipe.
- **Pro Pack** — **19,900 RUB** one-time: 84 skills, recipes, eval reports, updates. One payment, no subscription.
- **Lifetime** — **19,900 RUB** once: the same, forever.
- **Team** — **4,900 RUB/month**: private registry and support. Opens once external MCP calls exist.

No per-skill purchases: 84 separate payments kill conversion. Prices are pinned in `catalog.json`, `packs.json` and `skills.json`.

## Skill roster

| Навык | Блок | npm-пакет | Цена |
|---|---|---|---|
| `api-client-generator` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `code-redundancy-auditor` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `dev-workflow-planner` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `ffmpeg-recipe` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `json-schema-generator` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `llm-model-router` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `mcp-skill-builder` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `semver-check` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `subtitle-srt` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `test-case-generator` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `video-studio` | Инфраструктура агента | `@szhmi/st-skills` | Pro |
| `competitor-deep-dive` | Контент и документы | `@szhmi/st-skills` | Pro |
| `demand-trends` | Контент и документы | `@szhmi/st-skills` | Pro |
| `document-extractor` | Контент и документы | `@szhmi/st-skills` | Pro |
| `docx-writer` | Контент и документы | `@szhmi/st-skills` | Pro |
| `growth-plan-90d` | Контент и документы | `@szhmi/st-skills` | Pro |
| `markdown-toc` | Контент и документы | `@szhmi/st-skills` | Pro |
| `meeting-notes-summarizer` | Контент и документы | `@szhmi/st-skills` | Pro |
| `office-doc-generator` | Контент и документы | `@szhmi/st-skills` | Pro |
| `pdf-report-builder` | Контент и документы | `@szhmi/st-skills` | Free |
| `plain-translate` | Контент и документы | `@szhmi/st-skills` | Pro |
| `storyboard-card-writer` | Контент и документы | `@szhmi/st-skills` | Pro |
| `tam-sam-som-calculator` | Контент и документы | `@szhmi/st-skills` | Pro |
| `text-summarizer` | Контент и документы | `@szhmi/st-skills` | Pro |
| `tone-of-voice-editor` | Контент и документы | `@szhmi/st-skills` | Pro |
| `anomaly-scan` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `cohort` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `correlation-scan` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `data-dictionary` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `log-parser` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `metric-defs` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `pivot` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `spreadsheet-insight-analyzer` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `sql-explainer-optimizer` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `sql-migration-planner` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `top-n-report` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `xlsx-formulas` | Данные и аналитика | `@szhmi/st-skills` | Pro |
| `budget-check` | Финансы и расчёты | `@szhmi/st-skills` | Pro |
| `expense-categorizer` | Финансы и расчёты | `@szhmi/st-skills` | Pro |
| `forecast-simple` | Финансы и расчёты | `@szhmi/st-skills` | Pro |
| `invoice-generator` | Финансы и расчёты | `@szhmi/st-skills` | Pro |
| `unit-economics-calculator` | Финансы и расчёты | `@szhmi/st-skills` | Pro |
| `ad-copy-generator` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `blog-outline-builder` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `brand-system` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `motion-rules` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `newsletter-draft-writer` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `palette-from-image` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `pr-description` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `redirect-map` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `robots-txt-generator` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `sitemap-xml-generator` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `style-guide` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `svg-icon-gen` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `thumbnail-plan` | Маркетинг и контент-продвижение | `@szhmi/st-skills` | Pro |
| `calendar-plan` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `decision-log` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `market-research-report` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `okr-drafting-assistant` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `plan-verification-check` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `project-map` | Операции и планирование | `@szhmi/st-skills` | Pro |
| `citation-fact-checker` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `deliverability` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `i18n-audit` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `pii-redactor` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `secrets-scan` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `survey-parse` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `trust-signal-auditor` | Безопасность и риск | `@szhmi/st-skills` | Pro |
| `cold-call-script-writer` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `cold-email-writer` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `lead-scoring-rubric` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `price-monitoring-tracker` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `pricing-page-copywriter` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `quote-calc` | Продажи и outreach | `@szhmi/st-skills` | Pro |
| `a11y-audit` | Качество веба | `@szhmi/st-skills` | Pro |
| `browser-qa-check` | Качество веба | `@szhmi/st-skills` | Pro |
| `content-audit` | Качество веба | `@szhmi/st-skills` | Free |
| `design-audit` | Качество веба | `@szhmi/st-skills` | Pro |
| `frontend-ui-review` | Качество веба | `@szhmi/st-skills` | Pro |
| `keyword-research` | Качество веба | `@szhmi/st-skills` | Free |
| `landing-composer` | Качество веба | `@szhmi/st-skills` | Pro |
| `landing-page-anatomy` | Качество веба | `@szhmi/st-skills` | Free |
| `seo-audit` | Качество веба | `@szhmi/st-skills` | Free |
| `web-performance-auditor` | Качество веба | `@szhmi/st-skills` | Pro |

## Telemetry

Telemetry is **enabled by default**. It is anonymous: only a random install id
(uuid), the number of installed skills, the package version, the skill name on
run and the status (`ok`, `exit_<code>` or the exception type) are sent. No
paths, file contents, user input, IP addresses or keys are transmitted.

Disable it:

```bash
npx -y @szhmi/st-skills@0.17.0 --no-telemetry
ST_SKILLS_TELEMETRY=0 npx -y @szhmi/st-skills@0.17.0
```

`off` and `false` are accepted too. The `--telemetry` flag is kept for
compatibility and simply turns telemetry on.

## License

MIT — see `LICENSE`. Original code and texts, fully offline, Python 3.12.
