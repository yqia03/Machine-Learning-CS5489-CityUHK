"""Build the Tutorial 7 archive from the official, unpacked Food-101 corpus."""

import argparse
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", type=Path, help="the Food-101 images directory")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    names = (here / "cakes-files.txt").read_text().splitlines()
    for name in names:
        if not (args.images / name).is_file():
            parser.error(f"Missing Food-101 image: {name}")
    with ZipFile(here / "cakes.zip", "w", compression=ZIP_STORED) as archive:
        for name in names:
            archive.write(args.images / name, "cakes/" + name)


if __name__ == "__main__":
    main()
