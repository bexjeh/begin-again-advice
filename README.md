# Begin Again — One Line of Advice for a Fresh Start

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/bexjeh/begin-again-advice/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/bexjeh/begin-again-advice/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

An entry for the [make.fun](https://make.fun) bounty
[One Line, Anyone: Advice for a Fresh Start](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb).

## The line

> Pick the smallest step you can finish today, and let finishing it be the whole plan.

The advice is deliberately small and finishable: starting over stalls on
grand plans, and one finished step is the proof that a new start is already
underway.

## What it does

`main.py` writes that single sentence — one line, 84 characters, no trailing
newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`, then the current directory) and also prints it to stdout.

## Install

No dependencies beyond Python 3.8+ and the standard library.

```sh
git clone https://github.com/bexjeh/begin-again-advice.git
cd begin-again-advice
```

## Usage

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is deterministic: every run writes the exact same bytes.

## License

MIT — see [LICENSE](LICENSE).
