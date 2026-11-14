"""
app/utils.py
------------
Presentation helpers for the console report (kept separate from the
business logic so formatting changes never affect calculations).
"""

from app.models import Student, StudentStats

LINE_WIDTH = 40


def format_report(students: list[Student], stats: StudentStats) -> str:
    """Return the full student report as a printable string."""
    lines = [
        "=" * LINE_WIDTH,
        f"{'STUDENT SCORE REPORT':^{LINE_WIDTH}}",
        "=" * LINE_WIDTH,
    ]
    if not students:
        lines.append("No students found.")
        return "\n".join(lines)

    lines.append(f"{'ID':<5}{'Name':<22}{'Score':>7}  Status")
    lines.append("-" * LINE_WIDTH)
    for s in students:
        status = "PASS" if s.passed else "FAIL"
        lines.append(f"{s.id:<5}{s.name:<22}{s.score:>6.1f}  {status}")
    lines.append("-" * LINE_WIDTH)
    lines.append(f"{'Students:':<20}{stats.count:>8}")
    lines.append(f"{'Average score:':<20}{stats.average:>8.2f}")
    lines.append(f"{'Median score:':<20}{stats.median:>8.2f}")
    lines.append(f"{'Pass rate:':<20}{stats.pass_rate:>7.1f}%")
    lines.append(f"{'Highest score:':<20}{stats.highest.score:>8.1f}  ({stats.highest.name})")
    lines.append(f"{'Lowest score:':<20}{stats.lowest.score:>8.1f}  ({stats.lowest.name})")
    lines.append("=" * LINE_WIDTH)
    return "\n".join(lines)
