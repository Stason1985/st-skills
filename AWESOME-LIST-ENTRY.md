## S.T. Skills — deterministic offline skills for AI agents

83 deterministic, offline skills (Python 3.12 stdlib only, no API keys) plus one recipe "SEO-аудит за 4 шага" that ends in a client-ready PDF. Every skill ships a golden eval; the portfolio currently passes 83/84 with a 99.9 average.

- Repo: https://github.com/Stason1985/st-skills
- Landing with a free, keyless live demo: https://st-skills.ru/demo/
- One-command install (Claude Code / Cursor / Codex / Gemini / OpenCode):
  `npx -y skills add Stason1985/st-skills --skill seo-audit -a claude-code`
- MCP: https://st-skills-mcp.spru.run/mcp/seo-audit/mcp
- npm: `@szhmi/st-skills`
- Free without registration: `seo-audit`, `landing-page-anatomy`, `keyword-research`, `content-audit`, `pdf-report-builder` + the recipe.

No network calls, no invented facts, no external APIs — each skill declares its own limits (read input, optional report file, no network) and is verified by a golden-output eval.
