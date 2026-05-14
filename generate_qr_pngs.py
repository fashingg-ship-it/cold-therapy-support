# -*- coding: utf-8 -*-
"""Generate assets/qr-entry-support.png and assets/qr-entry-guide.png from site-base-url.txt."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H

ROOT = Path(__file__).resolve().parent
SITE_FILE = ROOT / "site-base-url.txt"
OUT_SUPPORT = ROOT / "assets" / "qr-entry-support.png"
OUT_GUIDE = ROOT / "assets" / "qr-entry-guide.png"
OUT_README = ROOT / "assets" / "qr-encoded-urls.txt"


def read_base_url() -> str:
    if len(sys.argv) >= 2 and sys.argv[1].strip().lower() not in ("", "-h", "--help"):
        return normalize_base(sys.argv[1].strip())

    if not SITE_FILE.is_file():
        sys.exit("Missing site-base-url.txt")

    lines: list[str] = []
    for raw in SITE_FILE.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lines.append(s)
    if not lines:
        sys.exit("site-base-url.txt has no non-comment line. Add one base URL line.")

    return normalize_base(lines[0])


def normalize_base(raw: str) -> str:
    s = raw.strip()
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s
    if not s.endswith("/"):
        s += "/"
    return s


def full_url(base: str, entry: str) -> str:
    b = base.rstrip("/")
    return f"{b}/?entry={entry}"


def write_png(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=14,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)


def main() -> None:
    base = read_base_url()
    u_support = full_url(base, "support")
    u_guide = full_url(base, "guide")

    write_png(OUT_SUPPORT, u_support)
    write_png(OUT_GUIDE, u_guide)

    OUT_README.write_text(
        "These URLs are encoded inside the PNG files (for silk print verification):\n\n"
        f"qr-entry-support.png\n  {u_support}\n\n"
        f"qr-entry-guide.png\n  {u_guide}\n",
        encoding="utf-8",
    )

    print("OK — wrote:")
    print(" ", OUT_SUPPORT)
    print(" ", OUT_GUIDE)
    print(" ", OUT_README)
    print("\nEncoded:")
    print(" ", u_support)
    print(" ", u_guide)


if __name__ == "__main__":
    main()
