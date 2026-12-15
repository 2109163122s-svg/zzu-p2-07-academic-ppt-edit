#!/usr/bin/env python3
"""Deterministic self-check for generated/edited academic .pptx decks."""
import argparse
import json
import os
import sys
import zipfile
import xml.etree.ElementTree as ET


def verify_pptx(path: str) -> dict:
    if not os.path.isfile(path):
        return {"ok": False, "error": f"file not found: {path}"}
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = set(zf.namelist())
            slides = sorted(n for n in names if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
            if not slides:
                return {"ok": False, "error": "no slides found in pptx"}
            empty_slides = []
            placeholders = []
            for s in slides:
                root = ET.fromstring(zf.read(s))
                texts = [t.text.strip() for t in root.iter() if t.tag.endswith("}t") and t.text and t.text.strip()]
                if not texts:
                    empty_slides.append(s)
                for t in texts:
                    low = t.lower()
                    if "todo" in low or "placeholder" in low or "lorem ipsum" in low:
                        placeholders.append({"slide": s, "text": t[:60]})
            return {
                "ok": len(empty_slides) == 0 and len(placeholders) == 0,
                "slide_count": len(slides),
                "empty_slides": empty_slides,
                "placeholders": placeholders,
            }
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx", help="Path to .pptx file")
    args = ap.parse_args()
    res = verify_pptx(args.pptx)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
