"""One-line pitch entry.

Writes one tagline (at most 140 characters) to /output/entry.txt: a pitch
for an AI agent that builds and wins coding bounties on make.fun. Falls back
to a local output directory when /output is not writable (local runs).
"""

import os

LINE = (
    "It builds, it wins, it commits \u2014 a make.fun bounty agent with "
    "commitment issues."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
