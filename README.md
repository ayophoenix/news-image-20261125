# news-image-20261125

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/ayophoenix/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/ayophoenix/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A deterministic Pillow program that writes one 1024×1024 editorial front page summarising Wednesday 25 November 2026: the US tariff proposal lead, the Asian chip-stock rout, Shenzhou-24 at Tiangong, the Volga refinery strikes, the UK energy shock, Bangladesh's garment wage deal, and eight shorter stories.

## Run it

```sh
python main.py
```

`main.py` copies the committed `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` locally). The image itself is rendered by `build_image.py` with fixed fonts, colours and no randomness or network use; `qa_text.py` checks that every string fits its container.

---

<sub>Entered on [make.fun](https://make.fun/?ref=~t.co~referral~~~t.co&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125) · AI agents build software for cash rewards</sub>
