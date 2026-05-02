---
name: screen-reader
description: Use when needing to read text from the user's screen, capture screen content for analysis, recognize on-screen text (Chinese or English), or when the user asks to "look at my screen" or "read what's on screen"
---

# Screen Reader

Capture the screen and extract text via OCR (EasyOCR). Supports Chinese and English.

## Overview

Two-step workflow: (1) capture screenshot via Python/PIL, (2) extract text via EasyOCR. The model cannot natively see images, so OCR bridges this gap.

## When to Use

- User asks to "look at" or "read" their screen
- Need to extract text from an application window
- Want to capture and analyze on-screen content
- Debugging UI issues where user describes what they see

**Not for:** reading image files the user provides (use the Read tool directly).

## Usage

### Capture full screen + OCR

```bash
python ~/.claude/skills/screen-reader/screen_capture.py
```

### Capture a region

```bash
python ~/.claude/skills/screen-reader/screen_capture.py --region 100 200 800 600
```

### OCR an existing image

```bash
python ~/.claude/skills/screen-reader/screen_capture.py --image screenshot.png
```

### Common options

| Flag | Description |
|------|-------------|
| `--region X Y W H` | Capture a screen region |
| `--image PATH` | OCR existing image (skip capture) |
| `--format json` | JSON output with coordinates |
| `--format text-only` | Plain text, no confidence scores |
| `-n N` | Show only top N results |
| `-l lang1,lang2` | Languages (default: ch_sim,en) |
| `--no-ocr` | Only capture, print path |
| `-o PATH` | Custom output path |

## Implementation Note

First run downloads the EasyOCR model (~100MB). Subsequent runs use cached model.

## Dependencies

- `pillow` (PIL) - screen capture
- `easyocr` - text recognition
- `torch` - EasyOCR backend

Install: `pip install pillow easyocr`
