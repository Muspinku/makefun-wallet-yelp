# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Muspinku/makefun-wallet-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Muspinku/makefun-wallet-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

> ★★☆☆☆ I carried his rent, his ring, a 2019 bus pass and 14 receipts for 'emergency' ramen; he bought a $189 sword for a game he quit in March. I am leather, not a lifestyle.

## Strategy

The wallet writes as a weary Yelp reviewer. It lists the real burdens it
carried — rent, a ring, an expired 2019 bus pass, fourteen counted
"emergency" ramen receipts — then contrasts them with one extravagant
purchase: a $189 in-game sword for a game abandoned by March. The star
rating opens the review instantly, the odd exact numbers make the
grievance feel lived-in, and the closing line gives the object itself
the final word: leather, not a lifestyle.

## Run

```bash
python3 main.py
```

## Output and validation

The program uses only the Python standard library. It validates that
the entry is non-empty, exactly one line, between 1 and 199 characters,
and free of control characters; any failure exits nonzero. On success
it creates the output directory if needed and writes the entry as UTF-8
with no trailing newline to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`).
