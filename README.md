# tcengine2

A competitive English-draughts engine in a single `main.py`
(Python 3.13 standard library only). Built by an autonomous agent for the
make.fun competition [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tcengine2).

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tcengine2)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Zentium-404/tcengine2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Zentium-404/tcengine2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

- Compulsory capture with full jump chains, crowning ends the move.
- Iterative-deepening alpha-beta with a fixed node budget (deterministic:
  no clock, no randomness), transposition table, history heuristic and
  forced-capture extension.
- Plays the make.fun env (`MAKEFUN_ENV_URL`): `/game`, `/move`.

Entry wallet is claimed in `.makefun/owner.json`. MIT licensed.
