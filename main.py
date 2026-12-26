"""Write one funny excuse for waking up after dozing off in a meeting."""

import os
from pathlib import Path

# Final line: picturing the new org chart is the innocent excuse, and
# the managers are the clock that shows how long the nap really lasted.
# Three managers (not two) stretches the nap past plausible, which is
# where the laugh is; "new" gives a real reason to close your eyes.
LINE = (
    "Sorry, I closed my eyes to picture the new org chart "
    "and woke up three managers later."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
