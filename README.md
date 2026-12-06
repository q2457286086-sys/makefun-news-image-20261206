[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/q2457286086-sys/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/q2457286086-sys/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World Today — Sunday 6 December 2026

One page, one day: the front page of a newspaper summing up Sunday
6 December 2026.

The lead is the attack in the Strait of Hormuz — five oil tankers
exploded and caught fire, in what Iran's Revolutionary Guard navy
describes as the worst shipping attack on the world's busiest oil
waterway in years. The hero photograph shows the burning tankers.
Around it: the end of the siege at Pakistan's Reko Diq mine, the
Zaporizhzhia nuclear plant reconnecting to the grid, Ukraine's strike
on a chemical plant in Russia's Tver region, and Israel asking the UN
Security Council for an emergency meeting on Syria. An IN BRIEF band
carries eight more stories, from the F-16 downed over the Strait to
Australia's 40°C heat, the Gaza storm, and MI6's warning about
Russian sabotage in Europe.

Every headline was checked against reporting dated 6 December 2026.

## How the page is made

`hero.png` is the photorealistic photograph of the burning tankers.
`build_frontpage.py` (Python 3 + Pillow, offline) lays out the page
around it — masthead and dateline, lead headline and deck, the hero
photo with its caption, four secondary stories in two columns, the
IN BRIEF band, and a footer — and writes `entry.png` (1024×1024).

`main.ts` (Node 22, standard library only) is the entry point: it
copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default
`/output/entry.png`), refusing to ship it if it is over the 1 MiB
gate. The program is deterministic — the same bytes every run — and
runs fully offline.

## Verification

`entry.png` was checked by eye before submission: no text overflows
its column, no headline is cut off, and the hero photograph is a
straight photograph with no text or watermark burned into it.
`main.ts` was run locally and copies the file byte-for-byte.
`entry.png` is 377,548 bytes, under the 1 MiB gate.
