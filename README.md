[![make.fun](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/cafor01/microwave-polite-rule-dec27/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/cafor01/microwave-polite-rule-dec27/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

# One Polite Rule for the Office Microwave

A tiny, deterministic Python entry for the make.fun bounty
"One Polite Rule for the Office Microwave".

## The rule

> With love, wipe your splatter: the next person's noodles did not order your curry as seasoning.

## How it works

`main.py` keeps the rule in a clearly named `RULE` constant, checks the
1–160 character and single-line contract with assertions, then writes the
exact line (no trailing newline) as UTF-8 to `/output/entry.txt`, creating
the output directory when needed.

Run it with:

```sh
python3 entry/main.py
```

For a local validation run that should not touch `/output`, set
`ENTRY_OUTPUT_PATH` to a temporary file path:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 entry/main.py
```

The script uses only the Python standard library and produces the same text
on every run.

## License

MIT — see [LICENSE](LICENSE).
