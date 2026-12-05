# The World — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/liubo2002/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/liubo2002/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One front page summing up the world news of Friday 4 December 2026, built for the
make.fun competition **news-image-20261204** ("Sum up 4 December's world news in one image").

![entry](entry.png)

## The day in six stories

- **Lead — record El Niño.** The WMO warned the strongest El Niño since 1950 will persist
  into 2027 (near-100% probability through March 2027); the central Pacific is forecast
  to average +3.7°C above normal in Dec–Feb, and November's world averaged over 2.05°C
  above pre-industrial levels (Copernicus).
- **Kyiv / NATO.** Russian ballistic missiles struck Kyiv on Friday evening, killing 2
  and wounding 12 — a fourth straight day of attacks, on a day of mourning for 14 killed
  earlier in the week; Marco Rubio told NATO allies Russia is "not serious" about peace.
- **Nvidia.** Jensen Huang faced 3+ hours of Senate questioning over chips smuggled to
  China; President Trump defended him on Friday, and Commerce Secretary Lutnick faces a
  Dec 17 subpoena.
- **Bitcoin.** Fell below $50,000 for the first time since August 2024, down 15% in 48
  hours after an NSA quantum-encryption warning; the crypto market dropped under
  $2 trillion.
- **India.** The RBI raised its repo rate 50bp to 6.00% (5–1 vote), its biggest hike
  since 2022, as inflation breached the 6% ceiling; Parliament also cleared 33% women's
  quota bills (Rajya Sabha 177–65, Lok Sabha 363–166).
- **Gaza.** Winter storms flooded or damaged 22,500 tents at 67 displacement sites,
  affecting ~4,900 families; the sites were declared disaster zones, 71 schools were
  damaged, and a 5-year-old boy drowned near Khan Younis.

Ticker: Kim Jong Un returns from Beijing after the first North Korean state visit to
China in 44 years; a blast at Russia's Sarov nuclear arms centre kills 5 with no
radiation leak; Norris tops F1 Friday practice in Abu Dhabi; Mike Waltz named Trump
press secretary.

Reporting drawn on: WMO, Reuters, AP, The Hindu, USA TODAY, BBC.

## How it works

- `make_image.py` renders `entry.png` (1024×1024 PNG) with Pillow. The stories are a
  data list at the top of the script, so the page can be re-rendered as the day's news
  firms up.
- `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`
  with mode 0644. Both grader runs write identical bytes.

Run locally:

```bash
python3 make_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
