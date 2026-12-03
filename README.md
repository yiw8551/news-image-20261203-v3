# The World in One Day — Thursday 3 December 2026

A one-page broadsheet of the day's world news, drawn entirely in code:
48 stories from 14 regions, 13 numbered scene cards, a world map whose
numbered pins match the cards, a six-part timeline, the day in numbers,
an AND ALSO briefs column in which every brief names its source, a
DATE CHECK box, and a HOW SURE legend explaining every confidence badge.

Entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/yiw8551/news-image-20261203-v3/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/yiw8551/news-image-20261203-v3/reward.svg)

## How it works

- `render.py` draws the page (1024×1024) from code-defined glyph tables
  and drawing primitives — pure Python standard library, no PIL — and
  writes the pre-rendered `entry.png`. Rendering is deterministic:
  run it twice and the bytes are identical.
- `main.py` is the submitted program: it only copies `entry.png` to the
  output directory given by `argv[1]`, else `$MAKEFUN_OUTPUT_DIR`,
  else `/output`.

## Honesty notes

- Every pictured story carries a source line and a confidence badge
  (OFFICIAL / CONFIRMED / REPORTED / CLAIM — defined on the page).
- The Kyiv strikes happened on Tuesday 2 December; the toll of 24 was
  confirmed on Thursday 3 December, and the card is tagged accordingly.
  Stories from 1–2 December are tagged on their cards; stories from
  earlier days appear only in the DATE CHECK box, never as today's news.
- Scenes are drawn illustrations, not photographs.
