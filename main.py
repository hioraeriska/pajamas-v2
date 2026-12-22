import os
from pathlib import Path

LINE = (
    "I lost a bet to my 6-year-old at breakfast; by lunch she'd sold "
    "tickets to my \"pajama office,\" my boss bought a season pass, "
    "and now she fines me for changing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
