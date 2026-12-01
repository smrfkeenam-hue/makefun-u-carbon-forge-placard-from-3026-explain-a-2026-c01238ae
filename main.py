import os
from pathlib import Path

ENTRY = "The lint roller, adhesive paper, 2026, was rolled over dark clothing each morning to collect pet hair, and its used sheet was then torn off and discarded, destroying what was, in effect, a complete daily record of everything its owner had sat on."


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
