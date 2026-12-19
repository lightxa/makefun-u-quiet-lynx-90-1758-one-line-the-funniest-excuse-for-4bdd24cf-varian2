"""One line excuse entry, deterministic and stdlib only."""

from pathlib import Path

LINE = (
    "Sorry I'm late: my bus stopped for a duck crossing, "
    "the duck boarded, and it took my seat like it commutes Tuesdays."
)

assert len(LINE) <= 140, len(LINE)
assert "\n" not in LINE


def main() -> None:
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
