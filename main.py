#!/usr/bin/env python3
"""make.fun entry: One-Star Review, Written by the Cat.

Writes one line to /output/entry.txt: a one-star review of the owner's
work-from-home setup, written in the voice of a house cat who believes
the apartment is hers and the human is merely a troublesome tenant.

The grievances: her sunbeam spot was moved so the human could take
"calls", and her food bowl is now called "a boundary" — as if any cat
has ever respected a boundary. She still pays rent, in purrs.
"""

# The cat's verdict on the human's work-from-home setup, in her own words:
# sunbeam spot relocated, bowl renamed, rent still paid in purrs.
TEXT = "One star. Human moved my sunbeam spot for 'calls' and calls my bowl 'a boundary.' I pay rent in purrs."


def main() -> None:
    import os

    assert len(TEXT.split()) <= 20, "entry must be at most 20 words"
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
