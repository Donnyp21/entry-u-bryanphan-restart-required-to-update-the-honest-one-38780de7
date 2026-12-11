"""Honest restart-required popup one-liner (<=199 chars)."""

import os

LINE = (
    "Restart required: we waited until you typed your password and opened "
    "all 40 unsaved tabs, because installing this font fix in private "
    "felt too easy."
)
CAP = 199


def main() -> None:
    assert 1 <= len(LINE) <= CAP, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
