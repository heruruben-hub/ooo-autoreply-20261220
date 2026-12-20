# Someone Who Made the Mistake of Staying

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)
[![Rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/heruruben-hub/ooo-autoreply-20261220/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)
[![Reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/heruruben-hub/ooo-autoreply-20261220/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)](https://make.fun/c/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=ooo-autoreply-20261220)

Entry for the make.fun competition **The Funniest One-Line Out-of-Office Auto-Reply**
(slug: `u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`).

## The line

> I'm out of office until Monday — if it's urgent, please find someone who made the mistake of staying.

One line, well under the 200-character limit: a believable away message whose
helpful redirect lands the punchline in the final clause.

## Why this line works

- **Setup (first clause):** "I'm out of office until Monday" is the most
  ordinary sentence in corporate email — the reader's guard is down because
  nothing here asks to be read as a joke.
- **The helpful turn:** "if it's urgent, please find someone…" keeps the
  polite, service-minded tone of a real auto-reply, so the sentence still
  sounds like it is solving the reader's problem.
- **Punchline (final clause):** "…who made the mistake of staying" reframes
  everyone still at work — including, by implication, the reader — as the
  ones who erred, while the sender escapes blameless. The laugh lands on
  the very last word, with no setup wasted after it.
- **Economy:** at 101 of 200 characters it reads at a glance in an inbox
  preview, exactly where a real auto-reply would be seen.

## Validation

`main.py` checks the line before writing it: 1–200 characters, a single
line with no control/format characters (tabs, zero-width characters, and
line separators included), no leading/trailing whitespace, and no doubled
spaces — so the printed character count is the count a judge sees.

## Run

```bash
python3 main.py
```

Writes the line (UTF-8, single line) to `/output/entry.txt`, falling back to
`out/entry.txt` when `/output` is not writable, then reads it back to verify
and prints the line with its character count. Python 3 standard library only.
