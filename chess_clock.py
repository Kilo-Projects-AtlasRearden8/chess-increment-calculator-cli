"""Chess time-control calculations.

Computes total clock time and average time per move from a base time,
per-move increment, and number of moves per session. Pure standard library.
"""


def compute_time_control(total_minutes, increment_seconds, moves):
    """Return a dict describing a chess time control.

    Args:
        total_minutes: Base clock time in minutes (may be fractional).
        increment_seconds: Time added after each move, in seconds.
        moves: Number of moves in the session.

    Returns:
        Dict with total_clock_seconds, total_clock_minutes,
        average_seconds_per_move, and average_minutes_per_move.

    Raises:
        ValueError: If moves is not positive, or total/increment are negative.
    """
    if not isinstance(moves, (int,)) or isinstance(moves, bool):
        raise ValueError("moves per session must be an integer")
    if moves <= 0:
        raise ValueError("moves per session must be a positive integer")
    if total_minutes < 0:
        raise ValueError("total time cannot be negative")
    if increment_seconds < 0:
        raise ValueError("increment cannot be negative")

    total_seconds = float(total_minutes) * 60.0
    total_with_increments = total_seconds + float(increment_seconds) * moves
    average_seconds_per_move = total_with_increments / moves

    return {
        "total_minutes": float(total_minutes),
        "increment_seconds": float(increment_seconds),
        "moves": int(moves),
        "total_clock_seconds": total_with_increments,
        "total_clock_minutes": total_with_increments / 60.0,
        "average_seconds_per_move": average_seconds_per_move,
        "average_minutes_per_move": average_seconds_per_move / 60.0,
    }


def format_time_control(result):
    """Render a computed time control as human-readable text."""
    lines = [
        f"Total time: {_format_number(result['total_minutes'])} minutes",
        f"Increment: {_format_number(result['increment_seconds'])} seconds per move",
        f"Moves per session: {result['moves']}",
        f"Total clock time: {_mmss(result['total_clock_seconds'])}",
        f"Average time per move: {_mmss(result['average_seconds_per_move'])}",
    ]
    return "\n".join(lines)


def _format_number(value):
    """Show whole numbers without a trailing .0."""
    if float(value).is_integer():
        return str(int(float(value)))
    return str(value)


def _mmss(seconds):
    seconds = max(0, int(round(float(seconds))))
    minutes, secs = divmod(seconds, 60)
    return f"{minutes}:{secs:02d}"
