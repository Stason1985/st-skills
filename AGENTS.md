# S.T. Skills — контекст для агентов

В репозитории 84 детерминированных офлайн-навыка (`skills/<slug>/SKILL.md`).
Каждый навык — отдельный каталог с одним `SKILL.md` (frontmatter: `name`,
`description`, `license`), скриптами в `scripts/`, примером в `examples/`
и проверкой в `evals/`.

## Как выбирать навык

- Триггер задачи — поле `description` в frontmatter: там слова, которыми
  пользователь описывает задачу.
- Имя навыка совпадает с именем каталога и уникально.
- Навыки работают офлайн: без API-ключей и без сети (кроме помеченных
  в `skill.yaml` как `network_flag: true`).

## Как запускать

```
python3 skills/<slug>/scripts/<script>.py --demo
```

Коды выхода: `0` — успех, `1` — ошибка данных, `2` — ошибка выполнения,
`3` — нарушение контракта.

## Установка

```
npx -y @szhmi/st-skills@0.14.0 add <slug>
```

Полный список слагов — в `catalog.json` и `skills.json`, наборы — в `packs.json`.

## Проверки

```
python3 tools/lint_skills.py
python3 tools/eval_runner.py --all
python3 tools/plugin_marketplace_check.py
python3 tools/agent_manifests_check.py
```

Каталог навыков — источник правды: `catalog.json` пересобирается из
`skills/*/skill.yaml`, а не редактируется руками.
