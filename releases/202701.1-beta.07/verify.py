# MIT License
#
# Copyright (c) 2026 Van Lindberg and the AI Risk Registry Contributors
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Standalone verification for a public AI Risk Registry release. Requires jsonschema."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

from jsonschema import Draft202012Validator

# Only launch distributions may use numbered betas.
VERSION = r"(?:[0-9]{4}(?:0[1-9]|1[0-2])\.[0-9]|202701\.1-beta\.(?:0[1-9]|[1-9][0-9]))"
EDITION = r"[a-z][a-z0-9_-]*"
GUIDANCE = ("rules", "decisions", "methodology")
LICENSING = ("LICENSE.txt", "ADDITIONAL-PERMISSIONS.md")
REQUIRED = {
    "core.json",
    "verify.py",
    "schemas/core.schema.json",
    "schemas/edition.schema.json",
    "schemas/manifest.schema.json",
    "registry.zip",
    "RELEASE.md",
    *{f"guidance/{name}.md" for name in GUIDANCE},
}


def digest(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def load(path: Path) -> dict:
    def unique(items):
        d = {}
        for key, value in items:
            if key in d:
                raise ValueError(f"Duplicate JSON property {key} in {path}")
            d[key] = value
        return d

    return json.loads(path.read_text(), object_pairs_hook=unique)


def validated(data: dict, schema: dict, name: str) -> None:
    error = next(Draft202012Validator(schema).iter_errors(data), None)
    if error:
        keys = "/".join(map(str, error.absolute_path))
        raise ValueError(f"{name}/{keys}: {error.message[:220]}")


def check_core(core: dict) -> None:
    ids = {}
    for group, field, parent in (
        ("classes", None, None),
        ("domains", "class_id", "classes"),
        ("patterns", "domain_id", "domains"),
        ("risks", "pattern_id", "patterns"),
    ):
        ids[group] = set()
        for row in core[group]:
            key = row["id"]
            if any(key in keys for keys in ids.values()):
                raise ValueError(f"Duplicate identifier {key}")
            if field and row[field] not in ids[parent]:
                raise ValueError(f"Broken {field} on {key}")
            if group == "domains" and key[2] != row[field]:
                raise ValueError(f"Wrong class on {key}")
            if group == "patterns" and key[:4] != row[field][:4]:
                raise ValueError(f"Wrong domain on {key}")
            if group == "risks" and key != f"{row[field]}.{row['sequence']:03d}":
                raise ValueError(f"Wrong sequence or pattern on {key}")
            ids[group].add(key)
    if ids["classes"] != set("1234"):
        raise ValueError("All four classes are required")
    edges = set()
    for edge in core["relationships"]:
        a, b, t = edge["source"], edge["target"], edge["relationship_type"]
        if {a, b} - ids["risks"] or a == b or (a, b, t) in edges:
            raise ValueError(f"Broken or duplicate relationship {a} {t} {b}")
        if (
            (t == "exploits" and (a[2], b[2]) != ("1", "2"))
            or (
                t == "enabled_by"
                and (a[2] not in "12" or (b[2] != "3" and not b.startswith("R-24")))
            )
            or (t == "causes" and b[2] == "3")
        ):
            raise ValueError(f"Invalid direction {a} {t} {b}")
        edges.add((a, b, t))
    pairs = {}
    for row in core["risks"]:
        rid = row["id"]
        if row.get("superseded_by") and row["superseded_by"] not in ids["risks"]:
            raise ValueError(f"Unknown successor on {rid}")
        if row["status"] != "active":
            continue
        fields = (
            ("protected_subject",)
            if rid[2] == "4"
            else ("control", "object_of_control")
        )
        pair = tuple(" ".join(row[field].casefold().split()) for field in fields)
        for other in pairs.setdefault(pair, []):
            if rid[2] == other[2] or not any(
                (x, y, t) in edges
                for x, y in ((rid, other), (other, rid))
                for t in ("enabled_by", "exploits")
            ):
                raise ValueError(f"Unjustified shared identity {other} and {rid}")
        pairs[pair].append(rid)


def check_passages(node: dict, owners: set[str]) -> None:
    texts = {}
    selected = {}
    for passage in node.get("passages", []):
        key = (passage["owner"], passage["id"])
        if key in texts or key[0] not in owners:
            raise ValueError(f"Invalid passage {key} at {node['id']}")
        texts[key] = passage["text"]
        selected[key] = []
    for row in node["claims"] + node["mappings"]:
        for ref in row.get("sources", []):
            text = texts.get((ref["owner"], ref["passage"]), "")
            a, b = ref["start"], ref["end"]
            if not 0 <= a < b <= len(text) or text[a:b] != ref["quote"]:
                raise ValueError(
                    f"Invalid quotation offsets at {node['id']}/{ref['passage']}"
                )
            selected[ref["owner"], ref["passage"]].append((a, b))
    for passage in node.get("passages", []):
        text = passage["text"]
        for omission in passage["omissions"]:
            gap = omission["text"]
            if not gap.strip() or len(re.findall(r"\b\w+\b", gap)) != omission["words"]:
                raise ValueError("Invalid omitted text or word count")
        cursor = 0
        markers = []
        for a, b in sorted(selected[passage["owner"], passage["id"]]):
            gap = text[cursor:a]
            if gap.strip():
                if gap != " […] " or not cursor:
                    raise ValueError("Unquoted text in exported passage")
                markers.append((cursor + 1, a - 1))
            cursor = max(cursor, b)
        if cursor != len(text) or markers != [
            (m["start"], m["end"]) for m in passage["omissions"]
        ]:
            raise ValueError("Inconsistent passage omissions")


def verify(root: Path, pin: str) -> dict:
    path = root / "manifest.json"
    if path.is_symlink() or digest(path) != pin:
        raise ValueError("Unexpected manifest digest")
    manifest = load(path)
    keys = manifest["editions"]
    if any(not re.fullmatch(EDITION, k) for k in keys):
        raise ValueError("Invalid edition key")
    expected = REQUIRED | {f"crosswalks/{key}/edition.json" for key in keys}
    # Earlier previews have neither file. Never accept a partial license bundle.
    if manifest["release"] >= "202612.6" or any(
        name in manifest["files"] for name in LICENSING
    ):
        expected.update(LICENSING)
    if set(manifest["files"]) != expected:
        raise ValueError("Unexpected file selection in manifest")
    actual = set()
    for item in root.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Unexpected link {item}")
        if item.is_file():
            actual.add(item.relative_to(root).as_posix())
    if actual != expected | {"manifest.json"}:
        raise ValueError(
            f"Unlisted or missing files {actual ^ (expected | {'manifest.json'})}"
        )
    for name, checksum in manifest["files"].items():
        if digest(root / name) != checksum:
            raise ValueError(f"Digest mismatch on {name}")

    def schema(name):
        return load(root / f"schemas/{name}.schema.json")

    validated(manifest, schema("manifest"), "manifest")
    core = load(root / "core.json")
    validated(core, schema("core"), "core")
    check_core(core)
    risks = {r["id"] for r in core["risks"]}
    if set(manifest["edition_revisions"]) != set(keys):
        raise ValueError("Wrong edition revisions")
    for key in keys:
        edition = load(root / f"crosswalks/{key}/edition.json")
        validated(edition, schema("edition"), key)
        if (
            edition["id"] != key
            or edition["core"] != manifest["core"]
            or edition["revision"] != manifest["edition_revisions"][key]
        ):
            raise ValueError(f"Wrong edition or core {key}")
        nodes = set()
        owners = {n["id"] for n in edition["nodes"]}
        for node in edition["nodes"]:
            check_passages(node, owners)
            if node["id"] in nodes:
                raise ValueError(f"Duplicate node {key}/{node['id']}")
            nodes.add(node["id"])
            for link in node["mappings"]:
                if link["risk_id"] not in risks:
                    raise ValueError(
                        f"Unknown risk {link['risk_id']} at {key}/{node['id']}"
                    )
    with ZipFile(root / "registry.zip") as z:
        if len(z.namelist()) != len(expected) or set(z.namelist()) != (
            expected - {"registry.zip"}
        ) | {"checksums.json"}:
            raise ValueError("Wrong download contents")
        checksums = {k: v for k, v in manifest["files"].items() if k != "registry.zip"}
        if json.loads(z.read("checksums.json")) != checksums:
            raise ValueError("Wrong download checksums")
        for name, sha in checksums.items():
            if hashlib.sha256(z.read(name)).hexdigest() != sha:
                raise ValueError(f"Download differs at {name}")
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "manifest_sha256", help="Digest from the selected release reference"
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    print("Verified", verify(args.root, args.manifest_sha256)["release"])
