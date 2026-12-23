"""Check the distribution, replay in a clean temporary directory and test the published contrasts."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check file integrity only")
    args = parser.parse_args()
    if not __debug__ or sys.version_info < (3, 9):
        parser.error("Use CPython 3.9+ with assertions enabled.")
    manifest = json.loads((ROOT / "manifest.json").read_bytes())
    for name, pin in manifest["files"].items():
        path = ROOT / name
        if not path.is_relative_to(ROOT) or path.resolve() != path or not path.is_file():
            raise ValueError("Missing or unsafe file " + name)
        if sha256(path.read_bytes()).hexdigest() != pin["sha256"]:
            raise ValueError("Digest mismatch for " + name)
    print("Distribution checksums match.", flush=True)
    if args.check:
        return
    with TemporaryDirectory() as temporary:
        work = Path(temporary).resolve()
        with ZipFile(ROOT / manifest["archive"]) as archive:
            for info in archive.infolist():
                path = work / info.filename
                if not path.is_relative_to(work) or path.resolve() != path or info.is_dir():
                    raise ValueError("Unsafe archive entry")
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as out:
                    out.write(archive.read(info))
        root = work / manifest["directory"]
        for command in manifest["commands"]:
            subprocess.run([sys.executable, "-IBSu", *command], cwd=root, check=True)
        subprocess.run([sys.executable, "-IBS", ROOT / "checks.py"], cwd=root, check=True)
    print("PASS. Offline replication and manuscript checks agree.")


if __name__ == "__main__":
    main()
