"""One Line of Earned Pride: writes a single line to /output/entry.txt."""
from pathlib import Path

LINE = (
    "At seventy-one, after a year of night classes, Gran read the whole diner "
    "menu with her finger under each word, then ordered the one dish she "
    "couldn't pronounce."
)


MAX_CHARS = 240


def check(line: str) -> str:
    """Hold the line to the bounty's gate: 1 to 240 characters, not only white space."""
    text = line.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(f"entry fails the gate: {len(text)} characters")
    return text


def main() -> None:
    line = check(LINE)
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
