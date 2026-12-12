#!/usr/bin/env python3
"""Build and round-trip-check the two-file skill archive using Python 3.9+."""

import argparse
import hashlib
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    members = {
        "final-polish/" + relative: (root / "skills/final-polish" / relative).read_bytes()
        for relative in ("SKILL.md", "agents/openai.yaml")
    }
    output = args.out.resolve()
    # Generated packages belong outside the source tree.
    if output == root or root in output.parents:
        parser.error("choose an output directory outside the repository")
    output.mkdir(parents=True, exist_ok=True)
    archive = output / "final-polish.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_STORED) as bundle:
        for name, data in sorted(members.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_STORED
            bundle.writestr(entry, data)
    with zipfile.ZipFile(archive) as bundle:
        if bundle.namelist() != sorted(members) or bundle.testzip() is not None:
            raise RuntimeError("archive member or integrity check failed")
        for name, expected in members.items():
            if bundle.read(name) != expected:
                raise RuntimeError("archive round-trip mismatch for " + name)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum = output / "SHA256SUMS.txt"
    checksum.write_text(digest + "  final-polish.zip\n", encoding="ascii")
    print("Verified two archive members against source bytes.")
    print(digest + "  " + str(archive))
    print("Checksums written to " + str(checksum))


if __name__ == "__main__":
    main()
