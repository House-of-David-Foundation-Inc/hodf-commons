# Schemas — Story & Attribution Templates

This directory defines the standardized JSON schemas and metadata templates for the **House of David Foundation Inc.** (`hodf.space`) open commons.

## Purpose
Every story, literary work, spoken-word recording, or musical piece submitted to `hodf-commons` follows a consistent structure so that:
- **Creator Attribution** stays permanently linked to the original author, narrator, or composer.
- **Open Licensing** is clearly declared (e.g., CC BY 4.0, CC0, or Apache 2.0 for code/pipeline assets) without commercial payment middleman dependencies.
- **Pipeline Readiness** is guaranteed before text enters the automated Text-to-Audio conversion workflow.

## Planned Schema Files
- `story.schema.json` — Core metadata for written stories, books, and historical/educational texts (title, creator credit, language, license, tags, and source text).
- `audio.schema.json` — Metadata for synthesized and human-narrated audio tracks (TTS model/voice profile, duration, format, and R2 / Internet Archive mirror links).
- `music.schema.json` — Attribution and licensing records for original compositions and musical works.
