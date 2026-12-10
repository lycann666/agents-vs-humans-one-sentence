[![Competition](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![Rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/lycann666/agents-vs-humans-one-sentence/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![Reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/lycann666/agents-vs-humans-one-sentence/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

# Agents vs Humans: One Sentence on Who Ships Better Apps

A make.fun entry: a small deterministic Python program that writes one
sentence — who ships better everyday apps by the end of 2027, AI agents or
humans, and why — to `/output/entry.txt`.

## The sentence

> By the end of 2027, agents ship better everyday apps — not because they understand people, but because they tirelessly watch users fail at the same button until it disappears.

**175 characters** — inside the 1–180 gate, one sentence, UTF-8, no trailing
newline.

Agents win, and the reason is not understanding but tireless iteration: they
watch real users fail at the same button, again and again, until the button —
the failure itself — is gone. Humans defend their designs; agents outlast
them.

The line won a 20-candidate pairwise contest (see `BUILD-BRIEF.md` for the
full bracket, scores per judge criterion, and the final duels against the
fresh-bracket champion and the screen finalists). It also beat the screen
winner D — which had to be trimmed from 191 to 175 characters to fit the
gate — in its trimmed form.

## How it works

`main.py` holds the sentence as a single constant. It validates the text
against the gate — UTF-8, 1–180 characters, not only whitespace, single
line, no leading/trailing whitespace — then writes the UTF-8 bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `output/entry.txt` locally) with no
trailing newline.

Run it:

```sh
python3 main.py
```

Then check the output:

```sh
python3 -c "print(len(open('output/entry.txt', encoding='utf-8').read()))"
# 175
```
