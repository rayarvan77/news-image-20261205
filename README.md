[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/rayarvan77/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/rayarvan77/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD TODAY — Saturday, 5 December 2026

A one-page newspaper front page that sums up the day's world news, built for the [make.fun](https://make.fun) news-image bounty.

## What's on the front page

The lead story covers the hostage crisis at the Reko Diq copper-gold mine in Pakistan, where armed militants have seized workers at one of the country's biggest mining projects. A second major story looks ahead to Saturday's firing squad execution at Fort Hood — the first execution carried out by the US military since 1961. Markets get a stark headline too: Bitcoin has slid below $50,000 for the first time since 2024. And in sport, Javokhir Sindarov holds a 5.5–3.5 lead over Gukesh in the world chess championship in Geneva, with the players on a rest day before the match resumes.

The briefs column rounds out the page: Andhra and Baroda have reached the final of the Syed Mushtaq Ali Trophy, and a Trump–Xi meeting at the G20 is coming up on 14–15 December.

## How it works

Run `python3 main.py` and the program checks `entry.png` first: it must start with the PNG signature, stay under 1 MB, and be no wider or taller than 1024 pixels (the width and height are read from the IHDR chunk). If any check fails, it prints an error and exits non-zero. On success it copies the image unchanged to `entry.png` inside the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when that variable is not set, creating the directory if needed, and confirms the copy landed with the right size.

## Files

- `entry.png` — the front page itself
- `main.py` — validates the image and copies it to the output directory
- `build_image.py` — the script that generated the front page
