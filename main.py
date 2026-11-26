"""Generates the funniest out-of-office auto-reply for make.fun bounty entry."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_LINE = "I am on approved leave until tomorrow. If anything breaks, please ask Dave; he told the CTO he wrote all this code himself anyway."


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
