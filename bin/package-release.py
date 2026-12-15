"""Package one indexed distribution and run its verifier on a clean extraction."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG = re.compile(
    r"v([0-9]{4}(?:0[1-9]|1[0-2])\.[0-9]|202701\.1-beta\.(?:0[1-9]|[1-9][0-9]))"
)


def digest(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def package(root: Path, tag: str, output: Path) -> Path:
    match = TAG.fullmatch(tag)
    if not match or match[1] < "202701.1":
        raise ValueError(f"Invalid release tag {tag!r}")
    version = match[1]
    releases = json.loads((root / "index.json").read_bytes())["releases"]
    entry = releases.get(version)
    if not entry or entry["status"] != "available":
        raise ValueError(f"Distribution {version} is unavailable")
    if "-beta." in version and any(
        "-beta." not in prior and prior >= "202701.1" for prior in releases
    ):
        raise ValueError("Cannot publish a beta after the first official release")

    source = root / "releases" / version
    if source.is_symlink() or source.parent.is_symlink():
        raise ValueError(f"Unexpected symlink in release path {source}")
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        archive = Path(tmp) / f"registry-{version}.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            for path in sorted(source.rglob("*")):
                if path.is_symlink():
                    raise ValueError(f"Unexpected symlink {path}")
                if path.is_file():
                    tar.add(path, arcname=path.relative_to(source))

        check = Path(tmp) / "check"
        with tarfile.open(archive, "r:gz") as tar:
            tar.extractall(check, filter="data")
        pin = entry["manifest_sha256"]
        manifest = check / "manifest.json"
        if digest(manifest) != pin:
            raise ValueError("Indexed manifest digest mismatch")
        data = json.loads(manifest.read_bytes())
        if data["release"] != version or any(
            data[key] != entry[key] for key in ("core", "date", "notes")
        ):
            raise ValueError("Tagged manifest differs from the release index")
        if digest(check / "verify.py") != data["files"]["verify.py"]:
            raise ValueError("Verifier digest mismatch")
        subprocess.run([sys.executable, "-B", "verify.py", pin], cwd=check, check=True)
        return archive.replace(output / archive.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(package(args.root, args.tag, args.output))
