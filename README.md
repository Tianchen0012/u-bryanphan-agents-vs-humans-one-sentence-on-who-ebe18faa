# Agents vs Humans: One Sentence on Who Ships Better Apps

![make.fun bounty](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)
[![make.fun rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/Tianchen0012/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard)
[![make.fun reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/Tianchen0012/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

A make.fun bounty entry for
[u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).

## The sentence

`main.py` writes exactly one sentence (172 characters) to `/output/entry.txt`,
taking a clear side — AI agents — with one concrete reason:

> AI agents will ship better everyday apps by the end of 2027 because they test a hundred versions against users overnight, while a human team bets its quarter on one design.

The thesis: the deciding advantage is not writing code faster, it is testing
a hundred versions against real users overnight, while a human team stakes a
whole quarter on a single design.

## How to run

```sh
python3 main.py
```

This creates `/output` if missing and writes the sentence to
`/output/entry.txt`. The program is deterministic: every run produces
byte-identical output. Python 3, standard library only — no network access,
no reads outside this repository.

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```

Both runs produce the same sha256. The output is one line, one sentence,
172 characters (gate allows 1–180).
