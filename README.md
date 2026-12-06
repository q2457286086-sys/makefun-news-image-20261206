[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/q2457286086-sys/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/q2457286086-sys/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World Today — Sunday 6 December 2026

A one-page newspaper front page summing up the world's news of
Sunday 6 December 2026. The lead story is the attack in the Strait of
Hormuz, where five oil tankers exploded and caught fire, according to
Iran's Revolutionary Guard navy — the worst shipping attack on the
world's busiest oil waterway in years. The page also covers the end of
the Reko Diq mine siege in Pakistan, the Zaporizhzhia nuclear plant
being reconnected to the grid, Ukraine striking a chemical plant in
Russia's Tver region, and Israel seeking an emergency UN Security
Council meeting on Syria — plus an IN BRIEF band: the F-16 downed over
the Strait of Hormuz, Australia's 40°C heat and bushfire danger,
OpenAI and Anthropic's encryption safeguards against AI attacks,
Hegseth urging a $1.5 trillion Pentagon budget, the Gaza storm, the
Mangione apology, Lula's skin lesion removal, and MI6 warning of
Russian sabotage.

All headlines were checked against reports dated 6 December 2026.

## How it works

`entry.png` (1024×1024) is a one-page newspaper front page, composed
offline (Python 3, Pillow) from the photorealistic hero photograph
`hero.png`: masthead, lead headline, hero photo with caption, deck, four
secondary stories in two columns, an IN BRIEF band, and a footer.
`main.ts` (Node 22) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(default `/output/entry.png`). The program runs offline and is
deterministic — the same bytes every run.
