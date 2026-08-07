# -*- coding: utf-8 -*-
"""Generate assets/qr-entry-support.png and assets/qr-entry-guide.png.

- Support PNG: encodes URL from support-qr-url.txt (default: Google Form).
- Guide PNG: encodes GitHub Pages base from site-base-url.txt + ?entry=guide.

Silk-print lock: if assets/SILK_PRINT_LOCKED.txt exists, PNG overwrite is refused
unless you pass --force (do NOT do this after codes are already printed on products).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H

ROOT = Path(__file__).resolve().parent
SITE_FILE = ROOT / "site-base-url.txt"
SUPPORT_FILE = ROOT / "support-qr-url.txt"
OUT_SUPPORT = ROOT / "assets" / "qr-entry-support.png"
OUT_GUIDE = ROOT / "assets" / "qr-entry-guide.png"
OUT_README = ROOT / "assets" / "qr-encoded-urls.txt"
LOCK_FILE = ROOT / "assets" / "SILK_PRINT_LOCKED.txt"

LOCKED_PNGS = (OUT_SUPPORT, OUT_GUIDE)


def first_url_line(path: Path) -> str:
    if not path.is_file():
        sys.exit(f"Missing file: {path.name}")
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if re.match(r"^https?://", s, re.I):
            return s.strip()
    sys.exit(f"No http(s) URL line in {path.name}")


def read_base_url() -> str:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if args and args[0].strip().lower() not in ("", "-h", "--help"):
        return normalize_base(args[0].strip())
    return normalize_base(first_url_line(SITE_FILE))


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


def is_force() -> bool:
    return "--force" in sys.argv[1:]


def is_silk_locked() -> bool:
    return LOCK_FILE.is_file()


def clear_read_only(path: Path) -> None:
    if path.is_file():
        try:
            path.chmod(path.stat().st_mode | 0o222)
        except OSError:
            pass


def write_png(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    clear_read_only(path)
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


def refuse_if_locked() -> None:
    if not is_silk_locked():
        return
    if is_force():
        print(
            "WARNING: --force overrides silk-print lock. "
            "Existing product prints will NOT match new PNGs."
        )
        return
    print("REFUSED — silk-print QR PNGs are locked (already printed on products).")
    print()
    print("Locked files (do not change):")
    for p in LOCKED_PNGS:
        print(f"  {p}")
    print()
    print(f"Lock marker: {LOCK_FILE}")
    print("Encoded URLs reference: assets/qr-encoded-urls.txt")
    print()
    print("You may still edit the website (index.html) and push — guide QR stays valid.")
    print("To intentionally regenerate (requires reprinting products), pass --force:")
    print("  python generate_qr_pngs.py --force")
    sys.exit(2)


def main() -> None:
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(
            "Usage: python generate_qr_pngs.py [base-url] [--force]\n"
            "  Without --force: refuses overwrite when assets/SILK_PRINT_LOCKED.txt exists."
        )
        return

    refuse_if_locked()

    base = read_base_url()
    u_support = first_url_line(SUPPORT_FILE)
    u_guide = full_url(base, "guide")

    write_png(OUT_SUPPORT, u_support)
    write_png(OUT_GUIDE, u_guide)

    OUT_README.write_text(
        "These URLs are encoded inside the PNG files (for silk print verification):\n\n"
        f"qr-entry-support.png (opens Google Form directly)\n  {u_support}\n\n"
        f"qr-entry-guide.png (opens site Quick start)\n  {u_guide}\n",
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
