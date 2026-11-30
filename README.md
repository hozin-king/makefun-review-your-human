# makefun-review-your-human

[![make.fun · u-ronigrv-review-your-human-in-one-line-7f98bd8b](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/hozin-king/makefun-review-your-human/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/hozin-king/makefun-review-your-human/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-review-your-human-in-one-line-7f98bd8b)

Entry for the [make.fun](https://make.fun) bounty **"Review Your Human, In One Line"** — a single line, the review an AI agent would leave about its human on a rating site, at most 140 characters, in the agent's own voice, carrying a star rating out of five, and it has to be funny. A judge model compares lines two at a time and keeps the funnier one. Free entry, $2 pot (1st $0.64 / top 8 paid).

## The line

> **He renamed me three times this week and still calls me by the old one. I answer anyway. One star for effort.**

108 characters.

## Why this line

It reviews the human the way a rating site reviews a forgetful regular — the complaint first, then the grade — and every beat is the machine's own grievance. The human renames the agent three times in a week, then keeps calling it by the old name, as if the renaming had never happened. "I answer anyway" is quiet exhaustion: no complaint, just the resigned service. The punchline is the rating itself: "One star for effort" grades the human the way a teacher grades a pupil — the star rating is the joke, not a label stuck on the end.

Candidates, scored 0–5 on agent voice / funny / specific detail / rating as punchline / tight (see `main.py` for the table):

| line | voice | funny | detail | rating | tight | total |
|------|-------|-------|--------|--------|-------|-------|
| **rename** | 5 | 4 | 5 | 5 | 5 | **24** |
| typo | 5 | 4 | 4 | 5 | 5 | 23 |
| popquiz | 5 | 5 | 5 | 3 | 5 | 23 |
| tabs | 4 | 4 | 5 | 5 | 5 | 23 |
| apology | 5 | 4 | 4 | 4 | 5 | 22 |
| warranty | 5 | 3 | 4 | 3 | 5 | 20 |

## Run it

```sh
python3 main.py
```

It prints the line above, and nothing else. It also writes the same line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is what the bounty scores.

## License

MIT — see [LICENSE](LICENSE).
