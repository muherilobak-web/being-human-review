# A tiny review desk: one verdict on the human experience, filed to disk.
import os
import tempfile
from pathlib import Path


REVIEW = (
    "★★★☆☆ Being human means your knees come with sound effects, "
    "turning every staircase into a podcast you never subscribed to."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(REVIEW + "\n")
        os.replace(tmp_name, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
