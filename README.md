# 64-maze-blitz-fast

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/anggiicopratama/64-maze-blitz-fast/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/anggiicopratama/64-maze-blitz-fast/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An exact shortest-path maze solver for the [64-Maze Blitz bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142), written in Python 3.13 with only the standard library. It combines bounded Manhattan-path searches, bidirectional bit-parallel BFS, and a corridor-aware hybrid BFS.

- Entry fee: $0
- Entries close: 2026-12-15 01:00 UTC
- Deliverable: `main.py` at the repository root
- Input: `/input/<id>.in`
- Output: `/output/<id>.out`

## Run it

```sh
python3.13 main.py
```

The program expects the grader's `/input` and `/output` mounts. `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` can override them for local runs.

## Validation

```sh
python3.13 -m unittest -v
```

The tests compare every small-grid wall arrangement up to 4×4 and 500 randomized batches against an independent reference implementation, in addition to the public edge cases.

## Local grading

Run from the unpacked official kit directory:

```sh
node cli/makefun.mjs grade-local --kit . --bot ../solution --driver process --worktree
```

The process driver runs locally without Docker.

---

<sub>Entered on [make.fun](https://make.fun/?ref=8y56y4k7&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
