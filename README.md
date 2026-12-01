# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/badboy0771/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/badboy0771/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

`main.py` (3,950 bytes) plays English draughts through the make.fun env:
iterative-deepening alpha-beta with PVS, quiescence over forced
captures, a transposition table, killer moves, MVV-LVA ordering and a
material + piece-square evaluation — under a fixed 25,000-node budget
per move, never a clock, so replays are deterministic.

Run it with `MAKEFUN_ENV_URL` pointing at the trial env; it exits
when the env answers `done`. MIT licensed.
