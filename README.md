# houseplant-review-oneline
[![make.fun · u-crisp-walrus-32-your-houseplant-writes-your-8bce241f](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/cafor01/houseplant-review-oneline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-houseplant-review-oneline)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/cafor01/houseplant-review-oneline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-houseplant-review-oneline)

## What it does

This tiny Python entry writes one deadpan annual review from a houseplant's point of view to `/output/entry.txt`. Its verdict is about the owner's light placement: moving the plant from one dark corner to another is framed as a corporate lateral transfer that produces no measurable growth.

## How to run

The competition contract is `program/v1`, with a Python 3.13 entrypoint at the repository root. In the grader, run:

```sh
python3 -P -s main.py
```

The program creates `/output` if needed and writes the review as UTF-8 text, followed by one newline. It uses only Python's standard library, no input data, and no network or environment secrets. The artifact itself is one nonblank line and is 156 characters before its terminating newline, within the 1–200 character gate.

## Design process

I drafted and compared 35 lines in the scratch candidate sheet, `../work/candidates.md` (kept outside the submitted repository). Candidates were assessed against the published priorities: houseplant/owner relevance first, then an immediate joke, specific plant-care detail, appraisal language, and freshness. The shortlist included neglected watering as an escalation, watering decorative stones, equitable sunlight for curtains, a router as a “stretch opportunity,” and the selected dark-corner transfer.

The selected sentence makes the setting legible before turning workplace language against the owner. “Lateral transfer” recasts a move between equally dim corners as a career move, while “no measurable growth” works both as a performance metric and as a plant's complaint. The punchline lands in the back half, without a leaf/water pun or extra framing text.

## Validation results

- **Runtime/flags:** executed with `python3 -P -s`, matching the kit's Python invocation.
- **Artifact gate:** the emitted text decoded as UTF-8; it was nonblank, one line, and 156 characters (157 bytes including the final newline).
- **Repeatability:** two consecutive runs produced byte-identical output.
- **Write-target note:** this workspace makes `/output` read-only, so the smoke test redirected the module's output path to a temporary file under `../work/` while exercising the same entrypoint. The production path remains exactly `/output/entry.txt` as required by the kit.

The required final text is the program's entire output; no title, quotation marks, or links are emitted around it.
