---
name: video-studio
description: "Vertical video studio: turns a vague brief and a folder of assets into a finished vertical MP4, texts and a QC report. Use for reels, shorts and storyboards. Keywords: reels, shorts, vertical video, storyboard, shot list."
license: MIT
---

# Video Studio

One skill that turns a vague request and a folder of assets into a **finished vertical
MP4 + texts + a quality report**. Everything is local: `ffmpeg`, `ffprobe`, Python.
No paid APIs.

## When to use

- "make a reel about a residential complex", "assemble vertical video" → `tz` → `build` → `qc`.
- "cut these shots together" → `build` with a finished brief.
- "voiceover / music for the reel" → brief → `speech_generate` / `music_generate` → `build`.
- "subtitles / on-screen text" → text in `scenes[].text_on_screen` → `build`.
- "check the reel before sending" → `qc` (ffprobe + brightness + freeze + readability).

## How to use

Script: `scripts/video_studio.py` (Python 3.12). The `video-studio` CLI wraps the same file.

```bash
python3 scripts/video_studio.py tz --request "make a reel about our complex" --out tz.json
python3 scripts/video_studio.py build --tz tz.json --frames ./frames --out reel.mp4
python3 scripts/video_studio.py qc --file reel.mp4
python3 scripts/video_studio.py demo
```

The same through npm:

```bash
npx video-studio-spru tz --request "make a reel about our complex" --out tz.json
npx video-studio-spru build --tz tz.json --frames ./frames --out reel.mp4
npx video-studio-spru qc --file reel.mp4
npx video-studio-spru demo
```

## Rules

- Never start a render from a vague request: build the brief first.
- At most three clarifying questions; otherwise use defaults (1080×1920, 17 s, 6 shots).
- No external paid APIs, no invented facts in on-screen text.

## Permissions

- **Read:** only the input passed by the caller and files named in explicit arguments;
- **Write:** none — the skill writes nothing to disk;
- **Network:** disabled — the skill makes no network calls and needs no API keys;
- **Delete:** none — nothing is deleted;
- **External programs:** only tools shipped with the skill (e.g. ffmpeg), no network and no package installs.
- **Secrets:** never read and never logged;
- **Outside the given file:** nothing is changed, system directories are never read.
