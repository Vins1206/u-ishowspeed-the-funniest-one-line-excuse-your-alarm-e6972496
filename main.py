"""One-line excuse from the alarm clock itself.

Pure standard library. Prints exactly one line, at most 200 characters.
"""

CANDIDATES = (
    "I did wake you at 7 - you snoozed me nine times, threw me across "
    "the room, and somehow I'm the one writing an excuse?",
    "I rang at 7, you looked me dead in the digits, hit snooze, and "
    "chose unemployment with your whole chest.",
    "Sorry, my battery died at 6:59, right after you set me for 7 and "
    "whispered 'new year, new me' like a liar.",
    "I screamed for ten minutes, got thrown at a wall, and still showed "
    "up today - name one coworker who would do that.",
    "You didn't oversleep, you negotiated: snooze, snooze, 'five more "
    "minutes,' then blamed the only witness.",
    "I rang so hard I fell off the nightstand, and you slept through my "
    "entire death scene.",
    "At 7:00 I did my job; at 7:01 you promoted the snooze button to "
    "manager and fired me.",
    "My battery's dead, my snooze button's bruised, and you still have "
    "the audacity to ask why YOU'RE late?",
    "You hugged me like a teddy bear and whispered 'not today' - I am a "
    "clock, not your therapist.",
    "Every morning I risk being thrown across the room to save your job, "
    "and this is the thanks I get?",
)


_WEIGHTS = {
    "excuse": 4,
    "snooz": 3,
    "threw": 3,
    "thrown": 3,
    "battery": 2,
    "blamed": 2,
    "room": 2,
    "7": 2,
    "?": 1,
    "job": 1,
}


def _score(line: str) -> int:
    """Reward concrete alarm-clock grievances and the blame reversal."""
    lowered = line.lower()
    return sum(weight for word, weight in _WEIGHTS.items() if word in lowered)


def best_line() -> str:
    """Pick the strongest candidate that fits the one-line limit."""
    eligible = [line for line in CANDIDATES if len(line) <= 200 and "\n" not in line]
    return max(eligible, key=_score)


def main() -> None:
    line = best_line()
    assert len(line) <= 200
    print(line)


if __name__ == "__main__":
    main()
