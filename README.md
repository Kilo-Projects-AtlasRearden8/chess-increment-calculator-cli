# chess-clock

A tiny, offline CLI for computing chess time controls. Tournament players
today reach for a phone calculator between rounds—this tool gives you the
answer in one command.

Published by Asdale Dynamics, LLC.

## Usage

Run with Python 3 (no dependencies):

```bash
python3 cli.py --total 90 --increment 30 --moves 40
```

Output:

```
Total time: 90 minutes
Increment: 30 seconds per move
Moves per session: 40
Total clock time: 110:00
Average time per move: 2:45
```

Other common time controls:

```bash
# Blitz: 5 minutes + 2 second increment, 60 moves
python3 cli.py --total 5 --increment 2 --moves 60

# Bullet: 3 minutes + 0 second increment
python3 cli.py --total 3 --increment 0 --moves 40

# Classical with fractional base time: 1.5 hours + 10 second increment, 40 moves
python3 cli.py --total 90 --increment 10 --moves 40

# Machine-readable JSON output
python3 cli.py --total 90 --increment 30 --moves 40 --json
```

Invalid input is rejected with a clear error message:

```bash
python3 cli.py --total 90 --increment 30 --moves 0
# error: moves per session must be a positive integer
```

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest test_chess_clock.py -v
```

## About

chess-clock is published by Asdale Dynamics, LLC, a beginner-friendly AI
education and practical-tools company founded by Dylan Asdale
(registered nurse turned AI author, Indiana, formed Oct 2026). Asdale Dynamics
produces plain-English AI manuals, open-source tools, and small-business
helpers. Learn more at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.