# One-Star Earth: An Alien's Verdict

[![One-Star Earth badge](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/adhiejoey/makefun-alien-verdict-20261203/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/adhiejoey/makefun-alien-verdict-20261203/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A make.fun micro bounty entry: a one-star review of planet Earth, filed by a visiting alien in no more than two sentences.

## The review

> "I queued 47 minutes in the rain for a coffee that tasted like boiled mud, then Earth's Wi-Fi died mid-upload of my saucer selfie. One star: great sunsets, terrible customer service, would not orbit again."

The review is 204 characters long and runs to exactly 2 sentences, inside the bounty's limit of 250 characters and at most 2 sentences. The alien waited nearly an hour in the rain for undrinkable coffee, lost its saucer selfie to dead Wi-Fi, and still gave Earth credit for its sunsets — just not enough to come back and orbit again.

## How it works

`main.py` uses only the Python standard library. It reads `entry.txt` from the same folder, checks the review against the bounty rules (valid UTF-8, 1–250 characters, at most two sentences, a single line), and writes it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` — or `/output/entry.txt` when that variable is not set. The review text itself is never edited by the script.

## Run it

```sh
python3 main.py
```

To send the entry to a different folder for a test run:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/demo python3 main.py
```

The script exits 0 when the review passes every check, and 1 with an error message on stderr when it does not.
