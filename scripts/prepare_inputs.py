#!/usr/bin/env python3
"""Verify and install input files from the companion Zenodo dataset v1.0.0.

Download the archives manually from https://doi.org/10.5281/zenodo.25751970.
Only the standard library is needed. No files are downloaded or extracted wholesale.
"""
import argparse
import hashlib
from pathlib import Path
import zipfile

ARCHIVES = {'materials.zip': 'c24dd03a51c8bfbc98b0e14b04a64990be53ba4e1b3a09d326319712f05a5ce2', 'geometries.zip': '2bd6e54978fb473886fda3392930a1776b1c3710310ba73e374da7e9f3222a01', 'meshes.zip': '6f08edbefdec47971121e4baf4a3b2e171863ab270d60a7fc90782b0cb254aa2'}
INPUTS = {
    "materials.zip": ("3C94/25C/BH.csv", "data/3C94/25C.csv"),
    "geometries.zip": ("E65_32_27/inductor_E65_32_27.geo", "inductor_E65_32_27.geo"),
    "meshes.zip": ("E65_32_27/inductor_E65_32_27.msh", "inductor_E65_32_27.msh"),
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def prepare(source, repo):
    pending = []
    for archive, (member, target) in INPUTS.items():
        path = source / archive
        if sha256(path.read_bytes()) != ARCHIVES[archive]:
            raise ValueError(f"{archive}: does not match the archived v1.0.0 checksum")
        with zipfile.ZipFile(path) as z:
            if z.testzip() is not None:
                raise ValueError(f"{archive}: ZIP integrity check failed")
            checks = dict()
            for line in z.read("SHA256SUMS.txt").decode("utf-8").splitlines():
                digest, name = line.split("  ", 1)
                if sha256(z.read(name)) != digest:
                    raise ValueError(f"{archive}: checksum mismatch for {name}")
                checks[name] = digest
            if member not in checks:
                raise ValueError(f"{archive}: input missing from internal checksum list")
            data = z.read(member)
        dest = repo / target
        if dest.exists() and dest.read_bytes() != data:
            raise FileExistsError(f"Would overwrite differing file: {dest}")
        pending.append((dest, data))

    material_dir = repo / "data/3C94"
    extra = [x for x in material_dir.glob("*.csv") if x.name != "25C.csv"]
    if extra:
        raise ValueError("Move additional CSVs out of data/3C94 before running: "
                         + ", ".join(str(x) for x in extra))

    for dest, data in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            dest.write_bytes(data)
        print(f"Verified: {dest.relative_to(repo)}")
    print("Inputs ready. Run FEM_current_sweep.ipynb from the repository root.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_directory", type=Path)
    parser.add_argument("--repo-root", type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        prepare(args.archive_directory.resolve(), args.repo_root.resolve())
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
