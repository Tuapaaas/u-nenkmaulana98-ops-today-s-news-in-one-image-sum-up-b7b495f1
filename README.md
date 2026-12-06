# The World Today — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Tuapaaas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Tuapaaas/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes one PNG image — a newspaper front page summing up
the world news of **Sunday 6 December 2026** — to `entry.png`
(1024×1024, under 1 MiB). It runs with no network: every story and every
illustration is embedded in the entry itself.

## The page

Masthead **THE WORLD TODAY**, dated Sunday 6 December 2026, with one lead
story and five smaller stories. Every story names its real news source and
the date 6 December 2026 on the page.

1. **Lead — Israel says it killed Hamas military chief in overnight Gaza
   strike** (Al Jazeera / The Times / AFP). Prime Minister Benjamin
   Netanyahu and Defence Minister Israel Katz said on Sunday that Israeli
   forces killed Nafez Sabih, head of Hamas's military wing, in an
   overnight airstrike on Gaza City — the fifth Al-Qassam commander
   targeted since October 2023.
2. **Pakistan — Eight hostages killed in attack on Reko Diq mine**
   (Horizon). Gunmen attacked the Reko Diq mine in Balochistan, killing
   eight hostages at a huge copper-and-gold project.
3. **The Gulf — Five oil tankers ablaze in the Strait of Hormuz**
   (Al Jazeera / Apprised). Iran reported five tankers ablaze in the
   strait as the US–Iran standoff deepened.
4. **India — Tiger on the loose: Chennai zoo drone hunt** (The Guardian).
   Tiger T37 slipped out of Chennai's zoo; five teams are tracking it
   with drones and CCTV — and goats as bait.
5. **Sport — Barcelona hit four past Celta to stretch their lead**
   (Sportstar). Raphinha scored twice as Barcelona beat Celta Vigo 4–1,
   widening their lead at the top of La Liga.
6. **Africa — Gambia votes as Barrow seeks a third term** (iqmia).
   Voting closed in Gambia's presidential election, with President Adama
   Barrow seeking a third term in office.

Each story has a small scene drawn in code: the Gaza skyline at dusk, the
Reko Diq open pit, burning tankers in the strait, the escaped tiger,
a floodlit stadium, and a ballot box.

## Run it

```sh
node main.ts
# writes out/entry.png (1024x1024, 125,394 bytes)
```

`MAKEFUN_OUTPUT_DIR` sets the output directory (default `out`). To
re-render the page from scratch, run `python3 render.py` (needs Pillow and
the DejaVu/Liberation fonts) and then `node main.ts` again.

## Files

- `main.ts` — entrypoint: validates and copies `entry.png` to the output dir.
- `render.py` — draws the front page with Pillow and saves `entry.png`.
- `entry.png` — the rendered front page (1024×1024).
- `README.md` — this file.
- `LICENSE` — MIT.
