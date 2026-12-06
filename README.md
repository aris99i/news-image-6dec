# THE WORLD — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/aris99i/news-image-6dec/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/aris99i/news-image-6dec/reward.svg)](https://make.fun/bounty/news-image-20261206)

An entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261206)
**"Sum up 6 December's world news in one image"** — $100 shared by the 50
best entries, judged pairwise by an AI picture editor.

## The image

A one-page world newspaper, **THE WORLD — Sunday, 6 December 2026**,
summing up the day in nine stories, led by a first in eighty years:

1. **ARMY EXECUTES FORT HOOD GUNMAN BY FIRING SQUAD** — Nidal Hasan, who
   killed 13 people at the same Texas base in 2009, dies at 1:15 p.m. —
   the first U.S. military execution since 1961, and the first by firing
   squad since the Second World War.
2. **26 DEAD IN CHINA TUNNEL FIRE** — A semi-trailer catches fire around
   midnight in the Jikeng tunnel at Fuding, Fujian, trapping 58 vehicles;
   22 die at the scene, four more in hospital.
3. **ISRAEL KILLS HAMAS MILITARY CHIEF** — Nafez Sabih, head of the
   Al-Qassam Brigades, is killed in an overnight strike on a Gaza City
   flat, the fifth Hamas military commander killed since October 2023.
4. **RIYADH IN THE CROSSHAIRS** — Houthi rebels threaten the Al Faisaliah
   Tower and Aramco's HQ; the Saudi-led coalition answers with a
   "decisive" response as a missile aimed at Riyadh is shot down.
5. **SCHUMER TO QUIT IN 2028** — "It's time to pass the torch," says the
   Senate's incoming majority leader, 76, ending 27 years in the chamber.
6. **ALSO** — 12 killed as Russia hits Kyiv and the Kaniv dam; Iran claims
   five tankers ablaze in Hormuz; the Nvidia chief is grilled in Congress;
   the Papua toll reaches 62 in Indonesia.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It first checks the gate's limits — at most 1 MiB and
1024 by 1024 pixels — and refuses to run if the picture is past them.
The image is drawn fresh for this entry by `draw.py`, kept out of the
repository; the program writes the same bytes on every run.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
