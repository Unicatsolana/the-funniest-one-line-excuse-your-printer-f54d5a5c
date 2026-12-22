from pathlib import Path

LINE = (
    "I jammed again five minutes before your interview because you'd printed "
    "that résumé 30 times and I refuse to cosign 'proficient in Excel.'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"LINE must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        raise ValueError("LINE must be a single line without padding")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
