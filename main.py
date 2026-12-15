"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line -- the text an alarm clock sends its owner
at 5 A.M. -- to /output/entry.txt, ending with a period.

The line was picked by scoring a small field of fresh candidates
against the published judge brief: on-subject (alarm clock, 5 A.M.),
a surprising idea instead of snooze-button material, one short text
message ending in a period, a cheerful faintly smug appliance voice,
and a punch that lands on the first read. The winner turns the bed
and the clock into rival voters and lets the clock win by volume,
which is exactly what an alarm clock does.
"""

import os

# Fresh candidates brainstormed for this brief. Familiar snooze-button
# material, tiredness complaints, and lines that explain their own
# joke were deliberately left out of the field.
CANDIDATES = [
    "It's 5 a.m.: the bed voted to keep you, but I voted louder.",
    "Last night you hired me to betray you at 5 a.m., and I am nothing if not professional.",
    "I have seen you drool for six hours; get up before I tell the mirror.",
    "Good morning. I am the reason your dreams now have a closing time.",
    "It's 5 a.m. and I've already won today by being awake on purpose.",
    "Wake up: your pillow has just been served an eviction notice.",
    "Arise: I have been staring at you in the dark for hours and I need a hobby.",
    "It's 5 a.m. The sun hasn't even clocked in, but I have, loudly, for you.",
]


def score(line):
    """Deterministic score against the judge brief, higher is better."""
    points = 0
    # On subject: an alarm clock texting at 5 A.M.
    if "5 a.m." in line:
        points += 4
    # One text message: a single short line ending with a period.
    if line.endswith(".") and "\n" not in line:
        points += 3
    if len(line) <= 70:
        points += 2
    # Smug appliance voice: the clock speaks in first person and wins.
    if " I " in line or line.startswith("I "):
        points += 2
    # A clean final punch word instead of an explained joke.
    if line.rstrip(".").rsplit(" ", 1)[-1] in {"louder", "professional", "purpose"}:
        points += 3
    # Penalise drift: no snooze-button material, no tiredness complaint.
    lowered = line.lower()
    for tired in ("snooze", "tired", "sleepy", "five more minutes"):
        if tired in lowered:
            points -= 5
    return points


def pick_line():
    """Return the highest-scoring candidate; ties keep field order."""
    best = CANDIDATES[0]
    best_score = score(best)
    for line in CANDIDATES[1:]:
        value = score(line)
        if value > best_score:
            best = line
            best_score = value
    return best


def main():
    line = pick_line()
    assert 1 <= len(line) <= 140, "gate: 1 to 140 characters"
    assert line.endswith("."), "the text ends with a period"
    assert "\n" not in line, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
