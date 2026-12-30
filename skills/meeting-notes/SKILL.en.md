---
name: meeting-notes
description: "Meeting notes, transcript parsing and action items from a Russian meeting. Use when a recording or transcript of a call, stand-up or review is provided. Keywords: meeting notes, minutes, transcript, action items, decisions."
license: MIT
---

# Meeting Notes RU

Splits a Russian meeting (text or audio) into four slices: **decisions**,
**tasks with owners and deadlines**, **risks**, **open questions**.
Returns Markdown and JSON.

## When to use

- A recording or transcript of a call, stand-up or review is provided.
- The request is "make notes", "what was decided", "who owes what by when".
- Audio of a Russian meeting is provided (ogg, mp3, m4a, wav).
- Tasks from the conversation must be entered into a tracker or CRM.

## How to use

```bash
npx meeting-notes-spru --text transcript.txt --out ./notes
npx meeting-notes-spru --demo
```

Output in `./notes`: `notes.md`, `notes.json`, `transcript.txt`.

## Rules

- Never invent owners, deadlines or amounts.
- The speaker is not automatically the responsible person.
- Names, dates and amounts are verified against the transcript.
