#!/usr/bin/env python3
"""Lapsed Subscription Mug: an empty desk mug texts at 3 PM.

The mug frames the refill as a subscription renewal: the coffee
plan has lapsed, and restoring it restores the owner's personality.

Every office runs on subscriptions now, so the mug borrows the
language its owner actually responds to. Not a plea, not a threat:
a billing notice. The account is empty, the service is running on
cold air and grudges, and the renewal button is the coffee machine
down the hall. The joke lands because everyone at 3 PM knows the
personality part is not really a joke. Refill the mug, restore the
human, resume the afternoon. No late fee, just a colder mug and
a meeting that should have been an email.
"""

import os

ENTRY = (
    "3:00 PM — your coffee subscription has lapsed. I'm empty, "
    "running on cold air and grudges. Refill to restore your "
    "personality."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
