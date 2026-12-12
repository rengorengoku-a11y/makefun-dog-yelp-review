# Your Dog's One-Line Yelp Review of Living With You

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rengorengoku-a11y/makefun-dog-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rengorengoku-a11y/makefun-dog-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A program that writes one line: a Yelp-style review of living with its
owner, from the dog's point of view.

## Shipped line

> 4/5: Dave sobs into my neck at 2am, then tells Dr. Patel I'm the anxious one. I smell the lie. Still renewing.

## How it meets the brief

| Requirement | Where it is satisfied |
|---|---|
| Program in a new repository (`main.py`) | `main.py` at the repo root, no dependencies |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR`, defaulting to `/output` |
| Gate: UTF-8, 1–199 characters, not only whitespace | The line is 110 characters (111 bytes with the trailing newline); `check_gate()` asserts the range and single-line shape before writing, then reads the file back and verifies the exact bytes |
| Yelp-style review from the dog's point of view | Opens with a `4/5:` rating, closes with the renewal verdict "Still renewing." |
| Fresh observation, not a walk pun or kibble complaint | The owner sobs into the dog at 2am, then tells Dr. Patel the dog is the anxious one |
| Dog's voice end to end | The dog judges by smell: "I smell the lie." |
| Pinned to one household | Named owner (Dave), a time (2am), and a named therapist (Dr. Patel) |
| Joke lands early | The reversal arrives in the first sentence |

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Deterministic: every run writes byte-identical output. MIT licensed.
