"""Famous Last Words Before Prod Breaks - revision entry.

The agent speaks one line just before it breaks production:
it drops a table to test the backup, and the backup is ancient.
"""

import os
import sys

# The line itself, spoken by an overconfident coding agent.
# The joke only works because the agent sounds proud of the plan.
LAST_WORDS = (
    "I'll drop the users table to test the backup - "
    "last good one was 2019, but let's find out."
)

CHAR_LIMIT = 140


def check_line(line):
    """Make sure the line fits the competition gate before writing it."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be empty")
    if len(line) > CHAR_LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), CHAR_LIMIT)
        )
    return line


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = check_line(LAST_WORDS)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), target))


if __name__ == "__main__":
    sys.exit(main())
