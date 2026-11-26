# Wednesday 25 November 2026 — one image

An editorial front page that sums up the day's world news in a single
1024×1024 PNG. The lead is the US proposal for tariffs on 14 economies;
the page also covers the Asian chip-stock rout, Shenzhou-24's first foreign
visitor, the Volga refinery strikes, the UK energy-price shock, Bangladesh's
garment wage deal, and seven further stories from the day's front page.

## Files

- `entry.png` — the finished image, generated at build time.
- `build_image.py` — deterministic Pillow renderer for `entry.png`.
- `qa_text.py` — font-metric checks that every string fits its container.
- `main.py` — copies `entry.png` to `/output/entry.png` (or
  `$MAKEFUN_OUTPUT_DIR/entry.png` locally).

## Reproducibility

`build_image.py` uses fixed fonts, fixed colours and no randomness or network
access. `main.py` only copies the committed PNG, so both grader runs produce
identical bytes. No model weights, keys or external assets are needed.

## Sources

Story selection and wording follow the 25 November 2026 edition of
[news.make.fun](https://news.make.fun/2026-11-25.md), which cites Reuters,
CNBC, Al Jazeera, AFP, Xinhua, UNODC and others.
