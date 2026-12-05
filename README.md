# The Sunday Globe — 6 December 2026 in one page

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Mastomy2/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Mastomy2/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A one-page newspaper front page summing up the world news of **Sunday
6 December 2026** — six stories, every one of them happening today, first
reported today, or due today. Lead: **Northern Cyprus votes in a snap
parliament poll** — 227,642 voters elect all 50 seats, 08:00–18:00, with
the centre-left CTP close to a governing majority. Around it: Gambia
awaits its presidential result after Saturday's marble vote, Czech PM
Babiš begins a four-day visit to Vietnam, the Formula 1 season ends at
Yas Marina with Hadjar on maiden pole, derby Sunday in the Premier
League (Spurs–Arsenal, Newcastle–Sunderland, Everton–Fulham), and game
10 of the world chess title match in Geneva.

## Date discipline

Items from other days were checked and left out or labelled with their
real day: the Reko Diq siege, the F-16 down near Hormuz, the Fujian
tunnel fire, the US jobs report, the Waltz press-secretary pick and the
Nidal Hasan execution (all 5 Dec); the Gukesh–Sindarov game 8 draw
(3 Dec). Saturday events on the page — Gambia's vote, Hadjar's pole —
are labelled Saturday; only today's events are presented as today's
news. Full source log in [NEWS.md](NEWS.md).

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024, <1 MiB)
```

`main.py` is standard library + Pillow, no network, deterministic.
It writes only to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
