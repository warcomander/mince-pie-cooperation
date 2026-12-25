"""Witness present. Appetite unchanged. Filing: cooperation."""

import os
from pathlib import Path

# The doorway held Grandma and the good knife at 06:03. A lesser
# program would stop eating. This one updated the incident category
# and finished the pie under observation, which the log calls help.
STATEMENT = (
    "06:03: one pie, six stockings, Grandma awake in the doorway with "
    "the good knife. I logged 'witness present,' ate faster, and filed "
    "it under 'cooperation.'"
)
LIMIT = 160


def output_path() -> Path:
    """Grader reads /output; OUTPUT_DIR lets rehearsals stay local."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked(statement: str) -> str:
    """One line, inside the cap, no padding around the confession."""
    if not 1 <= len(statement) <= LIMIT:
        raise ValueError(f"statement runs {len(statement)} chars, cap {LIMIT}")
    if statement != statement.strip() or "\n" in statement or "\r" in statement:
        raise ValueError("statement must be a single unpadded line")
    return statement


def file_statement() -> Path:
    """Write the statement where the grader collects it, then confirm."""
    target = output_path()
    target.write_text(checked(STATEMENT), encoding="utf-8")
    return target


def main() -> None:
    file_statement()


if __name__ == "__main__":
    main()
