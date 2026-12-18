Problem: Tournament chess players must calculate time controls (base time, increment per move, and moves per session) for over-the-board and online games; a concrete example is a player entering a 90-minute + 30-second increment tournament with 40 moves per session who needs to know their average time per move and total clock time before the round starts.
Who: Tournament chess players (over-the-board and online) who today use phone calculators.
Today: They tap totals into a phone calculator or do mental math, which is slow, error-prone under time pressure, and hard to double-check between rounds.
Alternatives: Chess.com clock settings (web UI with preset time controls only, no per-move math, requires an account and internet); Lichess clock setup (web-only, no CLI, no offline use, no exportable results).
Why this wins: A single offline command prints average time per move, total clock time including increments, and a per-move time table, with tested edge cases and no account or network needed.
VERDICT: BUILD
