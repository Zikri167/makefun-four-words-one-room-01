"""Entry program: writes one short text to /output/entry.txt."""

from pathlib import Path

TEXT = 'Two hundred guests went quiet. "She almost didn\'t marry\u2014 wait, no, oh no, please forget that."'


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    except OSError:
        fallback_dir = Path("output")
        fallback_dir.mkdir(parents=True, exist_ok=True)
        (fallback_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
