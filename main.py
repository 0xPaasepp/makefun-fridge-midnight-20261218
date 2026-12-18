"""Write the one-line entry for the midnight fridge competition."""

from pathlib import Path

LINE = (
    "At midnight, I open the fridge for a snack and get a performance "
    "review from the tub of hummus I bought during my brief, ambitious era."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output = Path("/output/entry.txt") if Path("/output").is_dir() else Path("entry.txt")
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
