# Служебные инструменты репозитория

14 инструментов для проверки, сборки и сопровождения навыков. Только
стандартная библиотека Python 3.12, без сети и без API-ключей.

У всех инструментов есть `--help`, `--demo` (быстрый пример работы) и
`--self-test` (самопроверка, не меньше 10 проверок).

| Инструмент | Что делает | Ключевые флаги |
|---|---|---|
| `lint_skills.py` | Проверка структуры, frontmatter, манифестов и README всех навыков | `--slug`, `--json` |
| `package_skill.py` | Сборка zip-пакетов навыков в `dist/` (без `__pycache__`) | `--slug`, `--all` |
| `skill_manifest.py` | Сверка и генерация `manifest.yaml`, индекс «категория → навыки» | `--check`, `--generate`, `--index` |
| `skill_index_search.py` | Поиск навыка по задаче на русском и английском | запрос, `--top`, `--json` |
| `release_notes.py` | Сводка версии по eval-отчёту и запись в `CHANGELOG.md` | `--version`, `--write` |
| `marketplace_meta.py` | Метаданные для витрин: `marketplace/metadata.json` и карточки | `--all`, `--slug`, `--dry-run` |
| `license_check.py` | Проверка MIT и поиск чужих лицензий и чужих маркеров | `--root`, `--json` |
| `skill_demo_gen.py` | Генерация `examples/demo.md` по золотой фикстуре | `--slug`, `--all`, `--write`, `--run` |
| `prompt_injection_guard.py` | Офлайн-сканер текста на конструкции prompt injection | `--file`, `--text` |
| `privacy_redactor.py` | Маскирование email, телефона, ИНН, СНИЛС, карты и имён | `--file`, `--text` |
| `citation_verifier.py` | Проверка URL и источников без обращения к сети | `--file`, `--text` |
| `i18n_localizer.py` | Поиск непереведённых английских фраз в русских навыках | `--slug`, `--write` |
| `feedback_collector.py` | Классификация отзывов, журнал `feedback/feedback.jsonl` | `--text`, `--summary` |
| `eval_runner.py` | Прогон eval-проверок по золотым фикстурам, отчёт `tests/eval-report.json` | `--all`, `--slug`, `--strict` |

## Запуск

```bash
python3 tools/lint_skills.py            # проверка всех навыков
python3 tools/lint_skills.py --json     # тот же результат в JSON
python3 tools/eval_runner.py --all      # eval по всем навыкам
python3 tools/eval_runner.py --slug a11y-audit
```

## Правила

* код возврата 0 при успехе, 1 при найденных проблемах;
* вывод и комментарии — на русском;
* сеть, API-ключи и внешние сервисы не используются;
* служебные файлы (`dist/`, `marketplace/`, `feedback/`) создаются только
  по явным флагам `--write` / `--all`.

Общий модуль `_stkit.py` содержит общие пути, разбор YAML и frontmatter,
загрузку таксономии, каталога и eval-отчёта, а также помощник самопроверок.
