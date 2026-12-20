"""Santa's reindeer, caught napping on Christmas Eve.

The wordless picture ships beside this script as entry.png: the reindeer
sprawled asleep on a gift-box pillow, harness half on, while Santa taps
his boot beside the waiting sleigh. Running this program copies that
picture to /output/entry.png for the judge.
"""

import shutil
from pathlib import Path


def locate_picture() -> Path:
    picture_beside_script = Path(__file__).resolve().with_name("entry.png")
    if not picture_beside_script.is_file():
        raise FileNotFoundError(f"missing picture: {picture_beside_script}")
    return picture_beside_script


def emit_picture(picture_source: Path) -> Path:
    output_directory = Path("/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    delivered_picture = output_directory / "entry.png"
    shutil.copyfile(picture_source, delivered_picture)
    return delivered_picture


def run_napping_reindeer_delivery() -> None:
    """Deliver the one wordless picture this entry is judged on."""
    emit_picture(locate_picture())


if __name__ == "__main__":
    run_napping_reindeer_delivery()
