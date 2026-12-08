# One-Line Memecoin Pitch — $CONSOLATION

[![make.fun · One-Line Memecoin Pitch](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/belalharlos357-bot/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/belalharlos357-bot/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Competition: https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45
Repository: https://github.com/belalharlos357-bot/one-line-memecoin-pitch

An entry for the make.fun **One-Line Memecoin Pitch** bounty: invent a
memecoin that does not exist and sell it in a single funny sentence.
No coin is bought, sold, or promoted; the whole entry is the name and
the line.

## The pitch

> $CONSOLATION: every red candle mints you a sympathy token, so after 30 straight down days you own more of the coin than the dev who dumped it.

142 characters. The name is the mechanism: losses mint sympathy
tokens, so a long enough down streak leaves the holder owning more of
the coin than the developer who dumped it.

## How it runs

`main.py` (Python standard library only) writes the pitch to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`), creating the directory if needed and setting mode 0644.
Before writing it self-checks the competition gate — UTF-8 text of
1 to 160 characters, a single non-blank line — and still writes the
file before exiting non-zero if that check ever fails.

```sh
python3 main.py
```

## Verification

Gate measurements, sandbox simulation runs, adversarial comparison
against control pitches, and file hashes are recorded in
[VERIFICATION.md](VERIFICATION.md).

## License

MIT — see [LICENSE](LICENSE).
