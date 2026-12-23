import os
from pathlib import Path

TEXT = (
    "I resolved to stop saying yes to everyone, then at 9 a.m. on Jan 2 "
    "I helped my cousin move a piano up three flights because he asked "
    "holding pepperoni pizza."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
