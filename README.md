# ST Skills — все 26 навыков одной командой

Коллекция из 26 русскоязычных AI-скилла для агентов (Claude Code, Codex, Cursor, Copilot, Windsurf).
Каждый скилл — папка с `SKILL.md`, локальный CLI и опциональный MCP-эндпоинт. Всё работает офлайн.

## Установка

Одна команда — ставит все 26 навыков в `~/.agents/skills` (и в `~/.claude/skills`, если папка есть):

```bash
npx -y @szhmi/st-skills
```

Через GitHub (тот же набор, без npm):

```bash
npx -y skills add Stason1985/st-skills
```

Через npm-пакеты по одному:

```bash
npm i meeting-notes-spru sql-assistant-spru @szhmi/page-anatomy-spru ...
```

Проверка установки:

```bash
npx -y @szhmi/st-skills verify
```

## Все 26 навыков

| Скилл | npm | GitHub | MCP-эндпоинт |
| --- | --- | --- | --- |
| meeting-notes | meeting-notes-spru | Stason1985/meeting-notes | https://spru-skills-mcp.spru.run/mcp/meeting-notes/mcp |
| sql-assistant | sql-assistant-spru | Stason1985/sql-assistant-spru | https://spru-skills-mcp.spru.run/mcp/sql-assistant/mcp |
| cold-email | cold-email-spru | Stason1985/cold-email-spru | https://spru-skills-mcp.spru.run/mcp/cold-email/mcp |
| video-studio | video-studio-spru | Stason1985/video-studio-spru | https://spru-skills-mcp.spru.run/mcp/video-studio/mcp |
| design-audit | design-audit-spru | Stason1985/design-audit | https://spru-skills-mcp.spru.run/mcp/design-audit/mcp |
| landing-composer | landing-composer-spru | Stason1985/landing-composer | https://spru-skills-mcp.spru.run/mcp/landing-composer/mcp |
| motion-rules | motion-rules-spru | Stason1985/motion-rules | https://spru-skills-mcp.spru.run/mcp/motion-rules/mcp |
| brand-system | brand-system-spru | Stason1985/brand-system | https://spru-skills-mcp.spru.run/mcp/brand-system/mcp |
| page-anatomy | @szhmi/page-anatomy-spru | Stason1985/page-anatomy | https://spru-skills-mcp.spru.run/mcp/page-anatomy/mcp |
| doc-extract | @szhmi/doc-extract-spru | Stason1985/doc-extract | https://spru-skills-mcp.spru.run/mcp/doc-extract/mcp |
| pdf-report | @szhmi/pdf-report-spru | Stason1985/pdf-report | https://spru-skills-mcp.spru.run/mcp/pdf-report/mcp |
| spreadsheet-insights | @szhmi/spreadsheet-insights-spru | Stason1985/spreadsheet-insights | https://spru-skills-mcp.spru.run/mcp/spreadsheet-insights/mcp |
| lead-qualifier | @szhmi/lead-qualifier-spru | Stason1985/lead-qualifier | https://spru-skills-mcp.spru.run/mcp/lead-qualifier/mcp |
| research-brief | @szhmi/research-brief-spru | Stason1985/research-brief | https://spru-skills-mcp.spru.run/mcp/research-brief/mcp |
| price-tracker | @szhmi/price-tracker-spru | Stason1985/price-tracker | https://spru-skills-mcp.spru.run/mcp/price-tracker/mcp |
| trust-check | @szhmi/trust-check-spru | Stason1985/trust-check | https://spru-skills-mcp.spru.run/mcp/trust-check/mcp |
| text-humanizer | @szhmi/text-humanizer-spru | Stason1985/text-humanizer | https://spru-skills-mcp.spru.run/mcp/text-humanizer/mcp |
| model-router | @szhmi/model-router-spru | Stason1985/model-router | https://spru-skills-mcp.spru.run/mcp/model-router/mcp |
| project-map | @szhmi/project-map-spru | Stason1985/project-map | https://spru-skills-mcp.spru.run/mcp/project-map/mcp |
| minimal-code | @szhmi/minimal-code-spru | https://github.com/Stason1985/minimal-code | https://spru-skills-mcp.spru.run/mcp/minimal-code/mcp |
| plan-verify | @szhmi/plan-verify-spru | https://github.com/Stason1985/plan-verify | https://spru-skills-mcp.spru.run/mcp/plan-verify/mcp |
| office-docs | @szhmi/office-docs-spru | Stason1985/office-docs | https://spru-skills-mcp.spru.run/mcp/office-docs/mcp |
| frontend-ui | @szhmi/frontend-ui-spru | Stason1985/frontend-ui | https://spru-skills-mcp.spru.run/mcp/frontend-ui/mcp |
| browser-check | @szhmi/browser-check-spru | Stason1985/browser-check | https://spru-skills-mcp.spru.run/mcp/browser-check/mcp |
| skill-mcp-builder | @szhmi/skill-mcp-builder-spru | Stason1985/skill-mcp-builder | https://spru-skills-mcp.spru.run/mcp/skill-mcp-builder/mcp |
| deliverability | @szhmi/deliverability-spru | Stason1985/deliverability | https://spru-skills-mcp.spru.run/mcp/deliverability/mcp |

MCP-сервер со всеми эндпоинтами: https://spru-skills-mcp.spru.run/
Каталог для агентов: https://spru-skills-mcp.spru.run/.well-known/ai-catalog.json
Описание сервера: https://spru-skills-mcp.spru.run/server.json
Лендинг линейки: https://st-skills.ru/

## Демо-ролики (по 8 секунд)

| Ролик | Файл |
| --- | --- |
| Prompt Compressor | [prompt-compressor-demo.mp4](demos/prompt-compressor-demo.mp4) |
| SQL Assistant | [sql-assistant-demo.mp4](demos/sql-assistant-demo.mp4) |
| Video Studio | [video-studio-demo.mp4](demos/video-studio-demo.mp4) |
| Brand System | [brand-system-demo.mp4](demos/brand-system-demo.mp4) |
| Meeting Notes | [meeting-notes-demo.mp4](demos/meeting-notes-demo.mp4) |

Полные ролики — 22 шт. по 24 секунды — по запросу.

## Лицензия

MIT. Без регистрации, без платных API, все скиллы работают локально.
Автор: Stas Shakun (ИП).
