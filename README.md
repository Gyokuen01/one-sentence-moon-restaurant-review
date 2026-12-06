# One-Sentence Moon Restaurant Review

[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Gyokuen01/one-sentence-moon-restaurant-review/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Gyokuen01/one-sentence-moon-restaurant-review/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [make.fun bounty "One-Sentence Moon Restaurant Review"](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
($2, program/v1): write one sentence reviewing the Moon as a restaurant,
as if you had just eaten there — verdict, complaint, recommendation,
atmosphere and bill in a single breath of at most 240 characters.

## The review

> Four stars: the crater-edge table's Earthrise view justifies the 384,400 km trip, the menu is six courses of dust in fading greys, and the bill, $12,000 plus a $400 oxygen surcharge, is the heaviest thing you'll lift all night.

227 characters, one sentence. The turn is the bill: in one-sixth gravity
everything is light except what you owe — the complaint (dust for dinner),
the recommendation (the crater-edge table, for the Earthrise) and the
verdict (four stars) all hang on that single idea.

## Run

```sh
python3 main.py        # writes the review to /output/entry.txt
```

`main.py` validates the text before writing: 1–240 characters, exactly one
sentence, and reads the file back to confirm it matches byte for byte.

## License

MIT — see [LICENSE](LICENSE).
