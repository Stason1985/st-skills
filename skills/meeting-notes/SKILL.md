---
name: meeting-notes
description: 'Meeting notes, transcript and action items from a Russian meeting (text or audio): decisions, tasks with owners and deadlines, risks, open questions; output Markdown + JSON. Keywords: meeting notes, minutes, transcript, transcription, action items, decisions, summary, notes, notas, протокол, конспект, планёрка, совещание, созвон, расшифровка, задачи, сроки, ответственные. Use when someone sends a recording or transcript of a meeting, call, planning session, standup or interview, or asks «сделай конспект», «что решили», «кто что должен», «задачи и сроки», «кратко о встрече», or asks to parse an audio/ogg/mp3 recording of a meeting. Nothing is invented: unknown details stay empty. Русский и английский.'
---

# Конспекты встреч RU

Разбирает русскую встречу (текст или аудио) на четыре среза: **решения**,
**задачи с ответственными и сроками**, **риски**, **открытые вопросы**.
Отдаёт Markdown и JSON.

## Когда применять

- Прислали запись или расшифровку встречи, созвона, планёрки, совещания.
- Просят: «сделай конспект», «что решили», «кто что должен и к какому сроку»,
  «задачи после встречи», «кратко о том, что обсуждали».
- Прислали аудио (ogg, mp3, m4a, wav) встречи на русском.
- Нужно завести задачи из разговора в трекер или в CRM.

## Как использовать

### 1. Текст

```bash
npx meeting-notes-spru --text transcript.txt --out ./notes
```

На выходе в `./notes`: `notes.md` (человеческий конспект), `notes.json` (структура),
`transcript.txt` (исходная расшифровка). Только JSON в stdout: `--json`.

### 2. Аудио

```bash
npx meeting-notes-spru --audio meeting.ogg --out ./notes
```

Аудио уходит на ASR-сервис (`https://asr-szhmi.spru.run/asr` по умолчанию,
переопределяется `--asr-url` или `MEETING_NOTES_ASR_URL`), дальше — тот же разбор.

### 3. Как MCP-сервер (stdio)

```json
{ "mcpServers": { "meeting-notes": { "command": "npx",
  "args": ["-y", "meeting-notes-spru-mcp"] } } }
```

Инструменты: `extract_meeting`, `meeting_notes_markdown`, `transcribe_audio`,
`meeting_notes_from_audio`.

### 4. Общий MCP-эндпоинт Spru

`https://<общее-приложение>/mcp/meeting-notes` — тот же набор инструментов
по Streamable HTTP.

## Правила (важно)

- **Не выдумывай.** Если в тексте нет ответственного или срока — поле пустое
  (`null` в JSON, «не указан» в Markdown), и запись попадает в раздел
  «Чего нет в тексте».
- **Не переписывай смысл.** Формулировка задачи остаётся как в разговоре,
  убираются только вводные слова-маркеры («нужно», «прошу»).
- **Говорящий ≠ ответственный.** Если задача не привязана к имени, ответственный
  остаётся пустым, даже если реплику произносил известный участник.
- **Проверяй перед выкладкой.** Сверь JSON с исходной расшифровкой: имена, даты,
  суммы. Если сомневаешься в дате — оставь как в тексте.

## Что внутри

| Файл | Назначение |
|---|---|
| `lib/meeting_notes/core.py` | правила извлечения решений, задач, рисков, сроков |
| `lib/meeting_notes/asr.py` | отправка аудио на ASR (urllib, без зависимостей) |
| `lib/meeting_notes/render.py` | сборка Markdown |
| `lib/meeting_notes/cli.py` | CLI, включая `--check` (реальный разбор + живой ASR) |
| `lib/meeting_notes/mcp_stdio.py` | MCP-сервер (stdio) без внешних зависимостей |

## Пример

```bash
$ npx meeting-notes-spru --text examples/meeting-ru.txt --json | head -40
```
