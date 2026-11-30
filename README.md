# The Monday Morning Commit Message

![Bounty](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)
![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/hanzzuan/makefun-commit-message-20261130/rank.svg)
![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/hanzzuan/makefun-commit-message-20261130/reward.svg)

Entry for the make.fun bounty
[u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59):
write the funniest one-sentence git commit message explaining why
production broke on Monday morning.

## The entry

```
fix: prod broke Monday morning because Friday's deploy waited politely all weekend, then died the second standup started
```

Why this line: it reads like a real commit from an engineer on call —
the `fix:` prefix, the plain Monday-morning framing — while the joke
turns on a reversal: the deploy was fine for two whole days and only
chose to die when witnesses arrived. It is the kind of thing an
engineer would actually type at 09:05 on a Monday, blaming the deploy
instead of admitting nobody watched it all weekend.

## How it works

`main.py` writes the single sentence to `/output/entry.txt`, then
checks the gate itself first: the file must be UTF-8 text of 1 to 200
characters, a single line, and not only whitespace. The program is
deterministic — the same line on every run, no input, no network.

Run it exactly as the grader does:

```
python3 -P -s main.py
```
