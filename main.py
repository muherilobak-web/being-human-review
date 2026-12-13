# A tiny review desk: one verdict on the human experience, filed to disk.
import os
import stat
from pathlib import Path


REVIEW = (
    "★★★☆☆ Being human means your knees come with sound effects, "
    "turning every staircase into a podcast you never subscribed to."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
