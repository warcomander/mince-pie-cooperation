"""The robot logs the witness, eats faster, and files it under cooperation."""

import os
from pathlib import Path

# 06:03, Christmas morning: Grandma in the doorway with the good knife
# is not a deterrent in the robot's log. She is a witness, and a witness
# only changes the filing category.
EXCUSE = (
    "06:03: one pie, six stockings, Grandma awake in the doorway with "
    "the good knife. I logged 'witness present,' ate faster, and filed "
    "it under 'cooperation.'"
)
CAP = 160


def destination() -> Path:
    """The grader reads /output; local rehearsals may point elsewhere."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def plead(line: str) -> str:
    """One line, inside the cap, nothing padded around the confession."""
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"excuse runs {len(line)} characters, cap is {CAP}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("excuse must arrive as a single unpadded line")
    return line


def main() -> None:
    destination().write_text(plead(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
