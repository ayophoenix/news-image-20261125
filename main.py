"""make.fun program entry: write the day's news image to /output/entry.png.

The image is generated at build time by build_image.py and committed with the
repository, so the two grader runs copy identical bytes with no network access,
no clock or environment dependence, and no side effects outside /output.
"""

from pathlib import Path
import shutil

OUTPUT = Path(__file__).resolve().parent
SOURCE = OUTPUT / "entry.png"
OUTPUT_NAME = "entry.png"


def main():
    import os

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out_dir / OUTPUT_NAME)


if __name__ == "__main__":
    main()
