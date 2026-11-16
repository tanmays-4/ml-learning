"""Daily check-in: logs today, then refreshes the stats block in README.md.

Usage:
    python checkin.py          # log today + update README
    python checkin.py --update # only refresh README (no new check-in)
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

README = Path("README.md")
LOG = Path("checkins.txt")


def load_dates():
    if not LOG.exists():
        return set()
    lines = LOG.read_text().splitlines()
    return {date.fromisoformat(line.strip()) for line in lines if line.strip()}


def save_dates(dates):
    LOG.write_text("\n".join(d.isoformat() for d in sorted(dates)) + "\n")


def streaks(dates):
    today = date.today()
    # streak stays alive if you haven't checked in yet today
    d = today if today in dates else today - timedelta(days=1)
    current = 0
    while d in dates:
        current += 1
        d -= timedelta(days=1)

    best = run = 0
    prev = None
    for d in sorted(dates):
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best = max(best, run)
        prev = d
    return current, best


def count_units(text):
    """Returns (done, total) by reading the status column of the unit tables."""
    row = r"^\|\s*[A-Z]\d+\s*\|[^|]*\|\s*(⬜|🟨|✅)\s*\|"
    statuses = re.findall(row, text, re.M)
    return statuses.count("✅"), len(statuses)


def build_block(done, total, dates):
    pct = round(done * 100 / total) if total else 0
    filled = round(pct * 30 / 100)
    bar = "█" * filled + "░" * (30 - filled)
    current, best = streaks(dates)
    today = date.today()
    grid = "".join(
        "🟩" if (today - timedelta(days=i)) in dates else "⬜"
        for i in range(27, -1, -1)
    )
    return (
        f"`{bar}` **{pct}%**\n\n"
        "| | |\n|---|---|\n"
        f"| ✅ Units completed | **{done} / {total}** |\n"
        f"| 🔥 Current streak | **{current} day{'s' if current != 1 else ''}** |\n"
        f"| 🏆 Longest streak | **{best} day{'s' if best != 1 else ''}** |\n"
        f"| 📅 Total check-ins | **{len(dates)}** |\n\n"
        f"**Last 28 days:** {grid}\n"
    )


def main():
    dates = load_dates()
    if "--update" not in sys.argv:
        if date.today() in dates:
            print("Already checked in today. Refreshing stats anyway.")
        dates.add(date.today())
        save_dates(dates)

    text = README.read_text()
    done, total = count_units(text)
    block = build_block(done, total, dates)
    new_text, n = re.subn(
        r"(<!-- STATS:START -->\n).*?(<!-- STATS:END -->)",
        lambda m: m.group(1) + block + m.group(2),
        text,
        flags=re.S,
    )
    if n == 0:
        sys.exit("Could not find the STATS markers in README.md")
    README.write_text(new_text)

    current, _ = streaks(dates)
    print(f"Done! {done}/{total} units complete, {current}-day streak 🔥")


if __name__ == "__main__":
    main()
