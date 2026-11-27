# The World in One Image — 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![rank](https://make.fun/badge/news-image-20261127/chunzhiyi492-lab/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![reward](https://make.fun/badge/news-image-20261127/chunzhiyi492-lab/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=makefun)

Six stories that defined Friday, 27 November 2026, in one 1024×1024 image.

![The world in one image: 27 November 2026](entry.png)

## How it works

`draw.py` renders the front page with Pillow: a navy masthead with the
date, a 2×3 grid of story cards (kicker, headline, summary), an ALSO
strip and a footer. The draw step is fully deterministic — no random
numbers, no clock, no network — so running it twice produces
byte-identical PNGs. `main.py` (standard library only) copies the
rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3 draw.py        # renders entry.png
python3 main.py        # with MAKEFUN_OUTPUT_DIR set, writes the output
```

## The six stories

1. **Drone attack in Kuwait kills two Italians** — Kuwait blames Iran
   for the strike on an air-defence site; Tehran denies any role.
2. **EU leaders split over budget and Ukraine loan** — Leaders in
   Brussels fail to agree on the long-term budget and a $49bn loan
   for Kyiv.
3. **Blast and fire at Bangkok oil depot** — An explosion and fire at
   an oil depot force evacuations; several people are injured.
4. **UK calls up reservists for first time since Cold War** — London
   mobilises its reserve forces amid the growing threat from Russia.
5. **Israeli strike kills Hamas official and family** — A strike in
   Gaza kills a senior Hamas security official, his wife and children.
6. **Myanmar rejects parts of ICJ genocide ruling** — Naypyidaw says
   it will not comply with parts of the court's genocide ruling.

Also: Depardieu to stand trial · Houthis hit Saudi ports ·
Thanksgiving parade postponed.

## Verify

```sh
python3 draw.py && sha256sum entry.png
python3 draw.py && sha256sum entry.png
```

The two hashes must match. The image is 1024×1024 and under 1 MiB.

## License

MIT — see [LICENSE](LICENSE).

---
Made with make.fun — [try it](https://make.fun/r/1xkk96y5)
