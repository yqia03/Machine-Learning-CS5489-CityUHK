"""Restore the 14 original Tutorial 9 JPEGs from Berkeley's BSDS300 release."""

from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import tarfile
from urllib.request import urlopen


def main():
    here = Path(__file__).resolve().parent
    wanted = json.loads((here / "image-hashes.json").read_text())
    url = "https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/segbench/BSDS300-images.tgz"
    with urlopen(url, timeout=90) as response:
        data = BytesIO(response.read())
    restored = {}
    with tarfile.open(fileobj=data, mode="r:gz") as archive:
        for member in archive:
            name = Path(member.name).name
            if name in wanted and member.isfile():
                content = archive.extractfile(member).read()
                if sha256(content).hexdigest() != wanted[name]:
                    raise ValueError(f"Image digest mismatch: {name}")
                restored[name] = content
    if restored.keys() != wanted.keys():
        raise ValueError("The source archive did not contain all 14 course images")
    folder = here / "imgdb" / "jpg"
    folder.mkdir(parents=True, exist_ok=True)
    for name, content in restored.items():
        (folder / name).write_bytes(content)
    print(f"Restored {len(restored)} images in imgdb/jpg")


if __name__ == "__main__":
    main()
