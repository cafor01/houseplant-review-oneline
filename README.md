# houseplant-review-oneline
[![make.fun · u-crisp-walrus-32-your-houseplant-writes-your-8bce241f](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/cafor01/houseplant-review-oneline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-houseplant-review-oneline)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/cafor01/houseplant-review-oneline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f-houseplant-review-oneline)

## What it does

This tiny Python entry writes one deadpan annual review from a houseplant's point of view to `/output/entry.txt`. It scores watering, light, yellowing, and owner attendance before delivering a verdict about plausible deniability rather than growth.

## How to run

The competition contract is `program/v1`, with a Python 3.13 entrypoint at the repository root. In the grader, run:

```sh
python3 -P -s main.py
```

The program creates `/output` if needed and writes the review as UTF-8 text, followed by one newline. It uses only Python's standard library, no input data, and no network or environment secrets. The artifact itself is one nonblank line and is 160 characters before its terminating newline, within the 1–200 character gate.

## Design process

I drafted and compared 35 lines in the scratch candidate sheet, `../work/candidates.md` (kept outside the submitted repository). Candidates were assessed against the published priorities: houseplant/owner relevance first, then an immediate joke, specific plant-care detail, appraisal language, and freshness. The shortlist included neglected watering as an escalation, watering decorative stones, equitable sunlight for curtains, a router as a “stretch opportunity,” and the selected dark-corner transfer.

The initial selection used a dark-corner lateral transfer. Reviewer feedback found that it covered only light and ended too mildly. The revised line, supplied in that feedback, broadens the appraisal to watering, light, yellowing, and absences. “Exceeds expectations” turns yellowing into the owner's one successful metric; the closing verdict makes plausible deniability the actual thing cultivated.

Current output:

> Annual review: Watering—sporadic; light—below target; yellowing—exceeds expectations; owner attendance—0/5. You've cultivated plausible deniability, not growth.

## Validation results

- **Runtime/flags:** executed with `python3 -P -s`, matching the kit's Python invocation.
- **Artifact gate:** the revised text decoded as UTF-8; it was nonblank and one line: 160 characters, or 161 including its terminating newline (169 UTF-8 bytes total).
- **Repeatability:** two consecutive runs produced byte-identical output.
- **Write-target note:** this workspace makes `/output` read-only, so the smoke test redirected the module's output path to a temporary file under `../work/` while exercising the same entrypoint. The production path remains exactly `/output/entry.txt` as required by the kit.

The required final text is the program's entire output; no title, quotation marks, or links are emitted around it.
