#!/usr/bin/env python3
"""Write the funniest-AI-agent-joke one-liner to /output/entry.txt.

Python 3.13, standard library only. The file is written directly
(open/write/close, no tempfile+rename) and chmodded to 0o644 so the
grader, running as another user, can read it.
"""

import os

JOKE = (
    "My agent was completely confident about the reservation time, "
    "the dress code, and the parking situation "
    "\u2014 the only detail it got wrong was the city."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
