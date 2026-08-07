Product photo (lifestyle / in-use scene on the support page):

  cold-therapy-in-use.png

Tutorial video (Watch Video button):

  ice-machine-for-shoulder.mp4
  (720p H.264 web-optimized; keep clarity, smaller bitrate for mobile)

Replace this file if you want a different image; then update `src` in index.html if you change the filename.

Recommended: PNG or JPEG, width 800–1200px, compressed for mobile.

---

Silk-print QR images — LOCKED (already printed on products):

  SILK_PRINT_LOCKED.txt -> lock marker; generate_qr_pngs.py refuses overwrite
  qr-entry-support.png  -> URL in ../support-qr-url.txt (Google Form by default)
  qr-entry-guide.png    -> ../site-base-url.txt base + ?entry=guide
  qr-encoded-urls.txt   -> exact URLs encoded in the PNGs

Do not regenerate unless reprinting products (python generate_qr_pngs.py --force).
