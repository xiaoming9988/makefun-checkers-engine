# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xiaoming9988/makefun-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xiaoming9988/makefun-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one Python file (3,821 bytes) for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s
"The strongest checkers engine in 4 KB of Python" bounty.

## How it plays

It talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`),
one game after another, and exits when the trial is done.

- Board: the 32 dark squares, men and kings, with precomputed
  step/jump tables; compulsory captures, multi-jumps, crowning ends
  the move (OpenSpiel English draughts rules).
- Search: negamax with alpha-beta, principal-variation search, late
  move reductions, killer moves, a transposition table, and capture
  quiescence at the leaves.
- Budget: a fixed number of nodes per move (tapered by game number),
  iterative deepening to depth 12 — never the wall clock, so a replay
  plays the same moves.
- Evaluation: material (man 100, king 200), advancement and centre
  piece-square terms, back-rank guard, and a king bonus in endgames
  of 8 pieces or fewer.

## Practice results (kit's local env, practice trial-0/1)

- v1 (plain alpha-beta): Elo 367
- Final engine: Elo 1061–1170 across local trials (mean ~1120),
  e.g. trial-0: 4W 14D 6L, Elo 1146; trial-1: 6W 13D 5L, Elo 1170.
  It draws depth-8 and nodes-32k house engines and beats depth-6
  regularly, with no time losses (think ~300s of the 360s clock).

## Files

- `main.py` — the whole engine (Python 3.13, standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — claims the entry wallet for the account
