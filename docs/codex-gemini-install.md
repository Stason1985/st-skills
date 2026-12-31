# Установка S.T. Skills в Codex и Gemini CLI

Репозиторий: https://github.com/Stason1985/st-skills
Версия навыков: 84, детерминированные, офлайн.

Ниже — команды, которые реально существуют в Codex CLI и Gemini CLI.
Раздел «Что не проверено» отмечен явно.

## Codex CLI

### 1. Регистрация маркетплейса

Репозиторий содержит маркетплейс Codex в `.agents/plugins/marketplace.json`
(и совместимую копию в `.claude-plugin/marketplace.json`).

```bash
codex plugin marketplace add Stason1985/st-skills
```

Полезные флаги, которые описаны в документации Codex:

```bash
codex plugin marketplace add Stason1985/st-skills --ref main   # конкретная ревизия
codex plugin marketplace add Stason1985/st-skills --sparse     # только нужные каталоги
codex plugin marketplace list                                   # что подключено
codex plugin marketplace upgrade                                # обновить подключённые
codex plugin marketplace remove st-skills                       # отключить
```

### 2. Включение плагина в проекте

В trusted-проекте в файле `.codex/config.toml`:

```toml
[plugins."st-skills@st-skills"]
enabled = true
```

### 3. Проверка

```bash
codex plugin marketplace list
```

Навыки плагина лежат в `skills/<slug>/SKILL.md`, в каждом — `name`,
`description` и `license` во frontmatter. Манжест плагина Codex —
`.codex-plugin/plugin.json`, портативный (общий) манифест — `plugin.json`
в корне репозитория.

### Альтернатива: навыки без плагина

Codex читает навыки из `.agents/skills` в корне репозитория. Канонические
навыки лежат в `skills/<slug>`, а слой `.agents/skills` разворачивается из
индекса `.agents/skills.json` одной командой:

```bash
python3 tools/agent_link.py            # слой .agents/skills в текущем репозитории
python3 tools/agent_link.py --copy     # то же обычными копиями файлов
```

После этого достаточно склонировать репозиторий и указать его как рабочую
папку. То же делает установщик пакета:

```bash
npx -y @szhmi/st-skills@0.17.0 agent-link
```

Симлинков в репозитории нет — только обычные файлы, поэтому репозиторий
публикуется целиком через GitHub Contents API.

## Gemini CLI

### 1. Установка расширения из репозитория

В корне репозитория лежит `gemini-extension.json` с полями `name`,
`version`, `description` и `contextFileName` (вместо `GEMINI.md` там
`AGENTS.md`).

```bash
gemini extensions install https://github.com/Stason1985/st-skills
```

Полезные флаги:

```bash
gemini extensions install https://github.com/Stason1985/st-skills --ref main
gemini extensions update st-skills     # обновить одно расширение
gemini extensions update --all         # обновить все
```

Установленные расширения копируются в `<home>/.gemini/extensions`.

### 2. Локальная установка (при разработке)

```bash
gemini extensions link /path/to/st-skills-repo
```

`link` связывает каталог с расширением без копирования — удобно, когда
репозиторий уже склонирован локально.

### 3. Проверка

```bash
gemini extensions list
```

### MCP-сервер

В `gemini-extension.json` описан удалённый MCP-сервер рецепта SEO-аудита:

```json
"mcpServers": {
  "seo-audit": {
    "httpUrl": "https://st-skills-mcp.spru.run/mcp/seo-audit/mcp"
  }
}
```

Если сервер не нужен, удалите блок `mcpServers` из манифеста.

## Установка отдельных навыков (любой агент)

```bash
npx -y @szhmi/st-skills@0.17.0 add seo-audit
```

Через npx-установщик навыков (без плагина и расширения):

```bash
npx -y skills add Stason1985/st-skills --skill seo-audit -a claude-code
```

## Что не проверено

- Запуск `codex plugin marketplace add` и `gemini extensions install` в этой
  среде не выполнялся: CLI Codex и Gemini CLI здесь не установлены и сети
  к GitHub нет. Команды взяты из официальной документации
  (`developers.openai.com/plugins/build/plugins`,
  `developers.openai.com/plugins/build/marketplaces`,
  `github.com/gemini-cli-extensions/extensions`).
- Поле `policy.authentication` в `.agents/plugins/marketplace.json` задано
  как `ON_INSTALL` — значение из примера документации; для набора навыков
  без авторизации оно не проверялось вживую.
- Синтаксис `mcpServers.httpUrl` в `gemini-extension.json` соответствует
  документации Gemini CLI, но подключение к удалённому серверу не проверялось.
- Точный набор ключей `.codex-plugin/plugin.json` (например, `interface`)
  взят из репозитория Google `stitch-skills`; Codex читает этот файл как
  совместимый fallback к корневому `plugin.json`.

## Проверка манифестов

```bash
python3 tools/agent_manifests_check.py --demo
python3 tools/agent_manifests_check.py --self-test
python3 tools/agent_manifests_check.py
```

Инструмент проверяет наличие и валидность `plugin.json`,
`.codex-plugin/plugin.json`, `gemini-extension.json`, `AGENTS.md`,
`.agents/plugins/marketplace.json`, совпадение версий с `package.json`,
полноту слоя `.agents/skills` и отсутствие запрещённых слов в публичных
текстах.
