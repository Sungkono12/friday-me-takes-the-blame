"""Friday-Me Takes the Blame — the too-honest excuse for a missed deadline.

Writes the excuse to /output/entry.txt (the bounty harness reads it there)
and echoes it to stdout. No dependencies, no network.
"""

import os

LINE = (
    "Honestly, Monday-me promised it, Tuesday-me hid in meetings, "
    "Wednesday-me answered emails about it, Thursday-me called that "
    "progress, and Friday-me is here to take the blame."
)


def main() -> None:
    # One line, by construction: no embedded newline can sneak into the
    # entry, and it stays short enough to say to a boss in one breath.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
