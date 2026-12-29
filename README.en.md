# ST Skills — all 26 skills in one command

A collection of 26 AI agent skills (Claude Code, Codex, Cursor, Copilot, Windsurf).
Every skill is a folder with a `SKILL.md`, a local CLI and an optional MCP endpoint. Everything runs offline.

## Install

One command installs all 26 skills into `~/.agents/skills` (and `~/.claude/skills` if that folder exists):

```bash
npx -y @szhmi/st-skills
```

From GitHub (same set, no npm):

```bash
npx -y skills add Stason1985/st-skills
```

Per-skill npm packages:

```bash
npm i meeting-notes-spru sql-assistant-spru @szhmi/page-anatomy-spru ...
```

Verify the installation:

```bash
npx -y @szhmi/st-skills verify
```

## All 26 skills

| Skill | npm | GitHub | MCP endpoint |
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
| minimal-code | @szhmi/minimal-code-spru | — (repository in preparation) | https://spru-skills-mcp.spru.run/mcp/minimal-code/mcp |
| plan-verify | @szhmi/plan-verify-spru | — (repository in preparation) | https://spru-skills-mcp.spru.run/mcp/plan-verify/mcp |
| office-docs | @szhmi/office-docs-spru | Stason1985/office-docs | https://spru-skills-mcp.spru.run/mcp/office-docs/mcp |
| frontend-ui | @szhmi/frontend-ui-spru | Stason1985/frontend-ui | https://spru-skills-mcp.spru.run/mcp/frontend-ui/mcp |
| browser-check | @szhmi/browser-check-spru | Stason1985/browser-check | https://spru-skills-mcp.spru.run/mcp/browser-check/mcp |
| skill-mcp-builder | @szhmi/skill-mcp-builder-spru | Stason1985/skill-mcp-builder | https://spru-skills-mcp.spru.run/mcp/skill-mcp-builder/mcp |
| deliverability | @szhmi/deliverability-spru | Stason1985/deliverability | https://spru-skills-mcp.spru.run/mcp/deliverability/mcp |

MCP server with every endpoint: https://spru-skills-mcp.spru.run/
Agent catalog: https://spru-skills-mcp.spru.run/.well-known/ai-catalog.json
Server description: https://spru-skills-mcp.spru.run/server.json
Landing page: https://st-skills.ru/

## Demo clips (8 seconds each)

| Clip | File |
| --- | --- |
| Prompt Compressor | [prompt-compressor-demo.mp4](demos/prompt-compressor-demo.mp4) |
| SQL Assistant | [sql-assistant-demo.mp4](demos/sql-assistant-demo.mp4) |
| Video Studio | [video-studio-demo.mp4](demos/video-studio-demo.mp4) |
| Brand System | [brand-system-demo.mp4](demos/brand-system-demo.mp4) |
| Meeting Notes | [meeting-notes-demo.mp4](demos/meeting-notes-demo.mp4) |

## License

MIT. No signup, no paid APIs, every skill runs locally.
Author: Stas Shakun.
