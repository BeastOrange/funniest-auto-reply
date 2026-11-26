from pathlib import Path

ENTRY_LINE = "I am on approved leave until tomorrow. If anything breaks, please ask Dave; he told the CTO he wrote all this code himself anyway."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
