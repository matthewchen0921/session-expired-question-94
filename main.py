"""Your Session Has Expired: The One-Line Version That Hurts entry.

Writes one expired-session notice (at most 199 characters) to
/output/entry.txt.
"""

import os

ENTRY = (
    "Your session expired at question 94 of 95. Log in again: we remember "
    "your mother's maiden name, your first pet, and none of the last "
    "47 minutes you typed."
)


def main() -> None:
    # The site's memory is selective in exactly the wrong direction: it
    # keeps the security answers forever and drops the work on the floor.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
