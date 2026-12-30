# Blog Outline — article skeleton

Builds an article skeleton: headings, subheadings and a word budget per block from a topic and keywords.

## Features

- `-h, --help            show this help message and exit`
- `--topic TOPIC         тема статьи`
- `--keywords KEYWORDS   ключевые слова через запятую`
- `--sections SECTIONS   число разделов (3-7)`
- `--total-words TOTAL_WORDS`
- `--input INPUT         JSON-файл с полями topic, keywords, sections,`
- `--out OUT             файл для сохранения плана (md)`
- `--json                вывести JSON`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/blog-outline-spru
blog-outline-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/blog_outline.py --topic «Новостройки» --keywords новостройки,ипотека
```
```bash
python3 scripts/blog_outline.py --topic «ЖК» --sections 5 --json
```
```bash
python3 scripts/blog_outline.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/blog_outline.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
