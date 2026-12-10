#!/usr/bin/env python3
"""One-Line Office Joke: Make the Judge Laugh.

Prints the office joke, one line, nothing else. Deterministic, standard
library only, no I/O besides stdout. The line itself lives in entry.txt;
this program prints the same line so the grader can run it.

Note on the line: the joke is a self-referential escalation loop — the
attempt to stop the reply-all storm IS the reply-all storm, and the
concrete number (forty-seven) makes the inbox on fire easy to picture.
The punchline is the last clause, which reframes everything before it.
"""

LINE = (
    "I replied-all to say please stop replying-all, "
    "and now there are forty-seven emails about stopping the emails."
)

MAX_CHARS = 200


def validate(line):
    """Check the joke obeys the competition's rules."""
    assert isinstance(line, str)
    assert "\n" not in line.strip(), "must be a single line"
    assert len(line) <= MAX_CHARS, "must be at most 200 characters"
    assert '"' not in line, "no quotes around it"
    assert "http" not in line.lower(), "no links allowed"
    assert line == line.strip(), "no leading or trailing whitespace"
    return True


def main():
    validate(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
