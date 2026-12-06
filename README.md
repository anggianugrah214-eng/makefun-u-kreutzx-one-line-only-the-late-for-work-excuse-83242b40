# One Line Only: The Late-for-Work Excuse Contest

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

A single line of text: the funniest excuse for being late to work we could
write, kept inside the entry's 120-character cap.

## The entry

> Sorry I'm late — I stopped to help a man carry a piano up three flights, and I'm now emotionally committed to the piano

119 characters. It stays on subject ("Sorry I'm late"), names a concrete
detail that sells it (three flights of stairs), and lands its laugh through
absurd escalation: a good deed turns into an emotional commitment to a piano.
No traffic, no alarm clock, no flat tyre — a fresh angle, said straight-faced
at the office door.

## How it works

`main.py` writes that one line to `/output/entry.txt`, exactly, with no
trailing newline, so the file stays inside the 1–120 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## Candidates considered

Eight one-liners were drafted and measured against the judge's brief
(on-subject, twist, sounds said at the office door, tight, fresh angle).
The piano line won: the strongest punchline with the cleanest causal chain
(helping → late), and 119 characters leaves a one-character margin even if
a newline is ever appended. Runners-up: the swan that stared until it got an
apology (114 chars), and the neighbour's parrot that shouts your name from
the balcony (116 chars).
