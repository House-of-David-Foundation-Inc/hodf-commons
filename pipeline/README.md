# Pipeline — Text-to-Audio & Audio Processing

This directory holds the scripts, configuration files, and workflows that convert verified texts from `stories/` into open-access audio tracks for the **House of David Foundation Inc.** (`hodf.space`) commons.

## Purpose
- **Open-Weight Synthesis:** Generate spoken-word and narration tracks using open-weight Text-to-Speech models (such as `Kokoro-82M` and `Orpheus`) without commercial platform lock-in.
- **Audio Formatting & Mastering:** Normalize, trim, and package audio files with `ffmpeg` according to the metadata standards defined in `schemas/`.
- **Decentralized Distribution:** Stage finished audio assets for zero-egress storage on Cloudflare R2 and archival mirroring on the Internet Archive.

## Planned Pipeline Components
- `tts/` — Text-to-Speech generation scripts, voice profile configs, and chunking helpers.
- `audio/` — Post-processing and encoding scripts (`ffmpeg` loudness normalization, format exports, and checksum verification).
- `sync/` — Helpers for pairing generated audio assets with `stories/` metadata and mirror targets.
