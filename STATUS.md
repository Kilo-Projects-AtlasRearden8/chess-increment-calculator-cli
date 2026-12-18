# STATUS

## What was built

`chess-clock`: a small, offline CLI that computes chess time controls from a
base time, per-move increment, and moves per session. It prints total clock
time and average time per move, supports JSON output, and rejects invalid
input (non-positive moves, negative time/increment).

Files:
- `idea.md` - product idea and verdict (VERDICT: BUILD)
- `chess_clock.py` - pure standard-library calculation logic with clean formatting
- `cli.py` - argparse command-line interface
- `test_chess_clock.py` - 10 pytest tests covering standard, zero-increment,
  zero-total, fractional, bullet, and invalid-input edge cases
- `README.md` - usage with copy-paste commands; credits Asdale Dynamics, LLC
- `LICENSE` - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `STATUS.md` - this file

## How to run

```bash
python3 cli.py --total 90 --increment 30 --moves 40
```

Example output:

```
Total time: 90 minutes
Increment: 30 seconds per move
Moves per session: 40
Total clock time: 110:00
Average time per move: 2:45
```

JSON output:

```bash
python3 cli.py --total 90 --increment 30 --moves 40 --json
```

## Verification results

- `python3 -m pytest test_chess_clock.py -v` -> 10 passed, 0 failed
- Manual CLI runs verified for standard, blitz, bullet, JSON, and error paths
- Clean number formatting (no trailing .0 for whole numbers)
- README example output corrected to match actual CLI output
- No external dependencies; Python 3.13 standard library only
- Offline test run confirmed (no network required)

## Known gaps

- No per-move time-remaining table (mentioned in idea.md as a future addition)
- No packaging metadata (no `pyproject.toml`/`setup.py`); run via `python3 cli.py`
- No install script or shell completion
- Intentionally no `.github/workflows`, no remote repo, no publishing