import os
from pathlib import Path

# One deadpan grievance, told by the luggage itself: overpacked,
# barely used, then abandoned unopened with the laundry inside.
LINE = (
    "You sat on me to shut the zip, wore one outfit all week, "
    "and left me by the door still zipped around your damp swimsuit."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
