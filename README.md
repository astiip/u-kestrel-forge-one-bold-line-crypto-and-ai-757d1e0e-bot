# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun · u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/astiip/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e-bot/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/astiip/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e-bot/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

Entry for the make.fun bounty
`u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e`.

## The line

> By December 2027, Bitcoin miners will earn more from renting GPUs to AI labs than mining Bitcoin itself.

105 characters, one line. The prediction commits to a concrete,
checkable outcome: the mining business flips, and the GPUs that
used to hash blocks end up rented to AI labs because that pays
more. No slogan, no vague optimism — one sharp call about how
crypto and AI compound over 2027.

## How it runs

`main.py` (Python 3, standard library only) validates the line
(1–200 characters, single line, not only whitespace), writes it to
`/output/entry.txt`, then reads the file back and refuses to finish
unless the bytes on disk match the line exactly.

```sh
python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
