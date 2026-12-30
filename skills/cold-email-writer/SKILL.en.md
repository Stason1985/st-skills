---
name: cold-email-writer
description: "Cold outreach copy in Russian: three variants of one email plus a pre-send check. Use when asked to write a cold email, outreach message, prospecting or follow-up letter. Keywords: cold email, outreach, prospecting, lead email, first contact."
license: MIT
---

# Cold Email RU

Writes Russian cold-outreach letters and checks them before sending.

## When to use

- Someone asks for a cold email, a letter to an unfamiliar client, outreach or a follow-up.
- Three variants of the same letter are needed: short, medium, soft CTA.
- A draft must be checked before sending: CTA, spam wording, placeholder facts.
- Facts (price, name, case) are missing and placeholders are required instead of invented data.

## How to use

```bash
npx cold-email-writer-spru --generate --input letter.json
npx cold-email-writer-spru --check --input letter.json
npx cold-email-writer-spru --demo
```

Input is JSON:

```json
{"product": "...", "recipient": "...", "facts": {"price": "..."}, "cta": "..."}
```

## Rules

- Never invent facts: unknown values become `[УТОЧНИТЬ]`.
- One CTA per letter.
- Spam wording, invented facts, placeholders and length are checked before sending.
- Sending stays with a human.
