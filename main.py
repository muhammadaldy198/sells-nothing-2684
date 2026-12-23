"""Emit the attention-monetization call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Google and Meta sold $145B of ads last quarter; "
    "Bitcoin sells nothing."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Ads sold, coin silent.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
