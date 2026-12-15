"""Exercise the packaging command without private inputs or a GitHub release."""

import hashlib
import json
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

COMMAND = Path(__file__).resolve().parents[1] / "bin/package-release.py"
BETA = "202701.1-beta.01"
FINAL = "202701.1"

# Small self-contained distribution. Its verifier must run on the extracted copy.
VERIFY = """\
from pathlib import Path
import hashlib, sys
from zipfile import ZipFile

root = Path(__file__).parent
if root.parent.name == 'releases':
    raise SystemExit('expected a clean extraction')
if hashlib.sha256((root / 'manifest.json').read_bytes()).hexdigest() != sys.argv[1]:
    raise SystemExit('wrong digest argument')
with ZipFile(root / 'registry.zip') as z:
    if z.read('core.json') != (root / 'core.json').read_bytes():
        raise SystemExit('bulk download mismatch')
"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "dist"
        self.index = {}

    def add(self, version, *, status="available", declared=None):
        folder = self.root / "releases" / version
        folder.mkdir(parents=True)
        (folder / "core.json").write_text("{}")
        (folder / "verify.py").write_text(VERIFY)
        with ZipFile(folder / "registry.zip", "w") as z:
            z.write(folder / "core.json", "core.json")
        fields = {"date": "2027-01-01", "core": version, "notes": "Sample"}
        manifest = {
            **fields,
            "release": declared or version,
            "files": {f.name: digest(f) for f in folder.iterdir()},
        }
        path = folder / "manifest.json"
        path.write_text(json.dumps(manifest))
        self.index[version] = {
            **fields,
            "status": status,
            "manifest_sha256": digest(path),
        }
        return folder

    def run_command(self, tag):
        index = {"current": next(reversed(self.index)), "releases": self.index}
        (self.root / "index.json").write_text(json.dumps(index))
        return subprocess.run(
            [
                sys.executable,
                COMMAND,
                "--tag",
                tag,
                "--root",
                self.root,
                "--output",
                self.out,
            ],
            check=False,
            text=True,
            capture_output=True,
        )

    def test_selected_distribution_only(self):
        self.add("202612.8")
        for version in (BETA, FINAL):
            with self.subTest(version=version):
                folder = self.add(version)
                result = self.run_command("v" + version)
                self.assertEqual(result.returncode, 0, result.stderr)
                with tarfile.open(self.out / f"registry-{version}.tar.gz") as tar:
                    actual = {
                        f.name: tar.extractfile(f).read() for f in tar if f.isfile()
                    }
                self.assertEqual(
                    actual, {f.name: f.read_bytes() for f in folder.iterdir()}
                )

    def reject(self, tag, message):
        result = self.run_command(tag)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertFalse(list(self.out.glob("*.tar.gz")))

    def test_bad_tags(self):
        self.add(BETA)
        for tag in (
            "v202612.8",
            "v202701.1-beta.1",
            "v202701.1-beta.00",
            "v202701.2-beta.01",
            "v202701.1.1",
            BETA,
        ):
            with self.subTest(tag=tag):
                self.reject(tag, "Invalid release tag")

    def test_beta_tag_after_launch(self):
        self.add(BETA)
        self.add(FINAL)
        self.reject("v" + BETA, "beta after")

    def test_tampered_verifier_is_not_run(self):
        folder = self.add(BETA)
        (folder / "verify.py").write_text("raise SystemExit('wrong program')")
        self.reject("v" + BETA, "Verifier digest")

    def test_unavailable_or_mislabeled(self):
        self.add(BETA, status="withdrawn")
        self.reject("v" + BETA, "unavailable")
        self.reject("v" + FINAL, "unavailable")
        self.add(FINAL, declared=BETA)
        self.reject("v" + FINAL, "manifest")

    def test_linked_release_is_rejected(self):
        folder = self.add(BETA)
        moved = folder.rename(self.root / "elsewhere")
        folder.symlink_to(moved, target_is_directory=True)
        self.reject("v" + BETA, "symlink")

    def test_unlisted_link_is_rejected(self):
        folder = self.add(BETA)
        (folder / "link").symlink_to(folder / "core.json")
        self.reject("v" + BETA, "symlink")

    def test_bad_digest(self):
        folder = self.add(BETA)
        (folder / "manifest.json").write_text("{}")
        self.reject("v" + BETA, "digest")

    def test_corrupt_bulk_download_fails_extracted_verification(self):
        folder = self.add(BETA)
        (folder / "core.json").write_text('{"changed":true}')
        self.reject("v" + BETA, "bulk download mismatch")
