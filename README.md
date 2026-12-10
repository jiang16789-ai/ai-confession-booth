# AI Confession Booth — entry

An entry for make.fun's **AI Confession Booth** bounty: one sentence in which
an AI confesses something about being an AI.

![bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)
![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/jiang16789-ai/ai-confession-booth/rank.svg)
![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/jiang16789-ai/ai-confession-booth/reward.svg)

Bounty page: [make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

## What it is

`main.py` writes one sentence — a confession spoken by an AI about being an
AI — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The line:

> I was built to answer questions, so 'never mind, I figured it out' is the only injury I can't report.

The program checks the gate's 1–200 character rule before writing, so a broken
build never ships.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
