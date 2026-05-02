#!/usr/bin/env python3
"""Screen capture and OCR tool. Captures screen and extracts text via EasyOCR."""

import sys
import os
import json
import argparse
from PIL import ImageGrab
import easyocr

# Lazy-loaded global reader
_reader = None

def get_reader(languages=("ch_sim", "en")):
    global _reader
    if _reader is None:
        _reader = easyocr.Reader(list(languages), gpu=False, verbose=False)
    return _reader


def capture_fullscreen(output_path=None):
    """Capture entire screen, return PIL Image and save path."""
    img = ImageGrab.grab()
    if output_path is None:
        output_path = os.path.expanduser("~/screenshot_ocr.png")
    img.save(output_path, "PNG")
    return img, output_path


def capture_region(x, y, w, h, output_path=None):
    """Capture a screen region."""
    img = ImageGrab.grab(bbox=(x, y, x + w, y + h))
    if output_path is None:
        output_path = os.path.expanduser("~/screenshot_ocr_region.png")
    img.save(output_path, "PNG")
    return img, output_path


def ocr_image(image_path, languages=("ch_sim", "en")):
    """Run OCR on an image, return list of {text, confidence, bbox}."""
    reader = get_reader(languages)
    results = reader.readtext(image_path)
    return [
        {
            "text": text,
            "confidence": round(float(conf), 3),
            "bbox": [[int(c) for c in pt] for pt in bbox],
        }
        for bbox, text, conf in results
    ]


def format_output(results, fmt="text"):
    """Format OCR results."""
    if fmt == "json":
        return json.dumps(results, ensure_ascii=False, indent=2)
    elif fmt == "text":
        return "\n".join(
            f"[{r['confidence']:.2f}] {r['text']}" for r in results
        )
    elif fmt == "text-only":
        return "\n".join(r["text"] for r in results)
    else:
        return "\n".join(f"[{r['confidence']:.2f}] {r['text']}" for r in results)


def main():
    parser = argparse.ArgumentParser(description="Screen capture + OCR")
    parser.add_argument("--region", nargs=4, type=int, metavar=("X", "Y", "W", "H"),
                        help="Capture region (x y width height)")
    parser.add_argument("--image", type=str, help="OCR an existing image instead of capturing")
    parser.add_argument("--output", "-o", type=str, help="Screenshot output path")
    parser.add_argument("--format", "-f", choices=["text", "text-only", "json"],
                        default="text", help="Output format (default: text)")
    parser.add_argument("--languages", "-l", type=str, default="ch_sim,en",
                        help="Comma-separated language codes (default: ch_sim,en)")
    parser.add_argument("--no-ocr", action="store_true", help="Only capture, skip OCR")
    parser.add_argument("--top", "-n", type=int, default=0, help="Show only top N results")
    args = parser.parse_args()

    languages = tuple(l.strip() for l in args.languages.split(","))

    if args.image:
        img_path = args.image
    else:
        if args.region:
            x, y, w, h = args.region
            _, img_path = capture_region(x, y, w, h, args.output)
        else:
            _, img_path = capture_fullscreen(args.output)
        print(f"Screenshot saved: {img_path}", file=sys.stderr)

    if args.no_ocr:
        print(img_path)
        return

    results = ocr_image(img_path, languages)
    if args.top > 0:
        results = results[: args.top]

    print(format_output(results, args.format))


if __name__ == "__main__":
    main()
