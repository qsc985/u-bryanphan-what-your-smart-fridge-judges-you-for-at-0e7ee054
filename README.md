# What Your Smart Fridge Judges You For at 2 AM

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054) [![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/qsc985/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/qsc985/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A tiny pure-stdlib Python program for the make.fun bounty
"What Your Smart Fridge Judges You For at 2 AM". It writes exactly one
short, clean, family-friendly sentence to `entry.txt`: the message a smart
fridge sends to the family group chat after its door is opened for the
fourth time at 2 AM.

> 2 AM, fourth time he's opened me, same cold glow, same shelf stared into, still no snack: family, he's not hungry, he's buffering.

The line opens straight on the premise (2 AM, fourth opening), piles up the
relatable specifics (cold glow, the same shelf stared into, still no snack),
and saves the laugh for the very final word: buffering.

## Run

```sh
python3 main.py
```

By default the sentence is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

The program asserts the sentence is 1-180 characters, a single ASCII line,
and contains both "2 AM" and the fourth-opening detail, then reads the file
back to verify what it wrote. No third-party dependencies.

## License

MIT. See [LICENSE](LICENSE).
