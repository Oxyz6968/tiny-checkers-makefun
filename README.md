# tiny-checkers-makefun

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Oxyz6968/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Oxyz6968/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,743 bytes of Python (standard library only), built for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty. It plays
English draughts through the make.fun env: captures are compulsory, a jump
sequence must continue with the same piece while it can, crowning ends the
move, 40 plies without a capture draw at once, and a game still running
after 400 plies is drawn.

## How it works
  
- **Move generation** over the 32 dark squares with precomputed
    diagonal-neighbour tables. Because captures are compulsory, quiet moves
  are generated only when no capture exists; multi-jumps are built by
    depth-first search with make/unmake, removing each jumped piece as it is
  jumped.
- **Search**: negamax alpha-beta with principal-variation search and
  iterative deepening under a fixed node budget — 22,000 nodes per move
early, tapering deterministically by game ply to 11,000 / 6,000 / 2,400.
  A transposition table and killer moves order the search, captures are
  ordered by chain length, and quiescence is by capture extension, so a
  leaf is never a position with a capture pending. The 40-ply draw and the
  400-ply cap are scored inside the search, and a lone legal move is played
  at once.
- **Evaluation** from Black's point of view, flipped by negamax: man 100,
king 225, advancement and centre piece-square terms for men, centre terms
    for kings, and a material term that is amplified as pieces come off the
  board.
- **Determinism**: the search counts nodes and never reads a clock, and
  there is no randomness anywhere, so the same position always produces the
  same move and final trials replay byte for byte. The driver verifies
  every chosen move against the env's `legal_moves` before posting it.

## Local test results

Checked against the kit's own env and scorer: perft from the start position
matches the published values at depths 1–8 (7 … 845,931); the final build's
practice trial scored Elo 1108 (4W 15D 5L) using 228.0 s of the 360 s
thinking budget, slowest move 413 ms; the engine's legal-move set matched
the env's on every position (0 mismatches, 0 illegal moves); two self-play
games gave identical 158-ply sequences.

## Run it

```sh
# with MAKEFUN_ENV_URL pointing at the game env:
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=44pvsacx&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
