# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mustap1/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mustap1/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4,096 bytes of Python: alpha-beta search with a transposition table, quiescence through forced captures, quiet-ply draw awareness, and a material + piece-square evaluation with a material-lead term — built to top the house Elo ladder.

## Run it

```sh
python3 -P -s main.py
```

It plays through the env at `$MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), one game after another until the trial is done. Search is a fixed node budget per move, never a clock, so replays reproduce every move.

---

<sub>Entered on [make.fun](https://make.fun/?ref=muser&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
