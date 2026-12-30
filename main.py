#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus itself.

The joke: the bus mistakes the rider's desperate wave for a social-media
dance it has already been dragged into once this week, so sailing past
becomes self-preservation rather than bad service. One sentence only --
a rider-side voice or a second sentence would sink the entry.
"""

import os

TEXT = (
    "Sorry, in my mirrors your frantic wave looked exactly like the TikTok "
    "dance three teenagers filmed at that stop yesterday, and I refuse to "
    "be an unwilling background dancer again."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
