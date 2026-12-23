# AI Risk Registry

The [AI Risk Registry](https://riskregistry.ai/) is in public beta. This repository contains its data and documentation. Each published distribution is immutable. The first official release will be `202701.1`.

Read [the release index](index.json) for the current distribution and prior citations. Select a release from a trusted checkout and keep its manifest digest with your selection. In that release's directory, use Python 3.12 or later and jsonschema 4.23 or later.

```sh
python verify.py "$MANIFEST_SHA256"
```

The verifier checks the selected file set, content digests, JSON schemas, hierarchy, relationship endpoints, mappings and the bulk download. A release directory is self-contained. To consume it, read the manifest, core.json and only the listed crosswalk editions. The bulk archive contains the same data files and their checksums. The outer manifest also covers the archive.

A record is cited by distribution and identifier. For example, cite **[AI Risk Registry 202701.1-beta.06](https://riskregistry.ai/releases/202701.1/R-1110.001), R-1110.001**. The rules, methodology and editorial decisions are under `guidance/`. Each edition includes its own terms, source references, coverage and mapping rationale. Class 4 legal examples are illustrative.

Use GitHub Issues to [propose a correction](https://github.com/riskregistry-ai/registry/issues/new?template=correction.yml), [suggest an addition or change](https://github.com/riskregistry-ai/registry/issues/new?template=proposal.yml) or [propose a new crosswalk](https://github.com/riskregistry-ai/registry/issues/new?template=crosswalk.yml). For a correction, identify the release and record, explain what is wrong and suggest a change. Issues are public. Please leave out confidential information.

Accepted changes appear in a new release. If material must be withdrawn for confidentiality or redistribution reasons, keep its identifier in the release index with the reason and any successor. Copies already distributed may persist.

See [AI Risk Registry Contributors](CONTRIBUTORS.md) for project credits.

## Signed releases

Use the archive and the matching `.sigstore.json` from the
[GitHub release](https://github.com/riskregistry-ai/registry/releases).
For example, to check the public beta with
[Cosign](https://docs.sigstore.dev/cosign/verifying/verify/) and the standalone
data verifier, start in a clean directory with Python 3.12 or later and
`jsonschema>=4.23` installed.

```sh
version=202701.1-beta.06
archive="registry-$version.tar.gz"
cosign verify-blob "$archive" --bundle "$archive.sigstore.json" \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --certificate-identity "https://github.com/riskregistry-ai/registry/.github/workflows/release.yml@refs/tags/v$version"
```

After signature verification succeeds, unpack into an empty directory and
check the files against the authenticated manifest.

```sh
mkdir data
tar -xzf "$archive" -C data
cd data
python verify.py "$(python -c 'import hashlib, pathlib; print(hashlib.sha256(pathlib.Path("manifest.json").read_bytes()).hexdigest())')"
```

The archive contains one complete distribution, including `manifest.json` and
`registry.zip`. The inner ZIP is a smaller bulk download. The outer manifest
covers both the ZIP and the individual files.

Launch betas use `202701.1-beta.01` through `202701.1-beta.99`. The permanent
[edition link](https://riskregistry.ai/releases/202701.1/) shows the latest beta
until the first official release. Include the exact beta version in citations
so readers can retrieve that draft from the signed GitHub releases.

## Publishing a distribution

Before the first tag, enable
[immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)
and restrict creation of tags matching `v*` to maintainers. Check the
[workflow](.github/workflows/release.yml) can request a GitHub OIDC token
and publish releases. No stored signing key is needed.

1. Review the public files, crosswalk selection, terms and the corresponding
   `index.json` entry. Record the approved manifest digest. Commit the
   directory and index together on `main`.
2. Test locally with `python -m unittest discover -s tests`. Run
   `python bin/package-release.py --tag "$tag" --output dist`
   with `tag` set to the new version including its leading `v`. The packager verifies
   a fresh extraction before returning the archive.
3. Push the reviewed commit to `main`, then tag that same commit, for example
   `git tag "$tag"` and `git push origin "refs/tags/$tag"`.
   GitHub Actions signs the archive, attaches both files to a draft and
   verifies the signature before publishing. The suffix marks a prerelease.
   Use fresh unsuffixed tags from the official release onward.
4. Check the downloaded pair using the commands above. If a run failed after
   creating a draft, inspect and remove that unpublished draft before retrying.
   Corrections to a published release require a new distribution identifier.

The [site](https://github.com/riskregistry-ai/site) has its own releases.
Publishing data does not change the live website.

## Reading crosswalk quotations

Starting with preview 202612.7, each claim includes the publisher's selected words
in `sources` and a reading copy in `display_quote`. A mapping's
`decision_card.display_quote` shows the wording for that particular link.
When a mapping selects more specific spans, it also lists them in `sources`.
Reading copies normalize whitespace and mark internal omissions with `[...]`.
The control, object, and explanation are registry analysis. ISO/IEC 42001
provides references and analysis only.

## Licensing

The [MIT License](LICENSE) covers only the project's software code and its technical documentation, including the standalone `verify.py` distributed with registry releases.

Registry content, including risk definitions, crosswalks, methodology and editorial text, is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) with [additional permissions](https://riskregistry.ai/use/licensing#additional-permissions). Third-party materials retain their own licenses.

For attribution, credit **Van Lindberg and the AI Risk Registry Contributors**.
For commercial licensing, email **licensing(at)riskregistry.ai**. Replace `(at)` with `@`.

The [CC BY-NC 4.0 license](releases/202701.1-beta.06/LICENSE.txt)
and [additional permissions](releases/202701.1-beta.06/ADDITIONAL-PERMISSIONS.md) apply to this beta.
Consult the files supplied with the release you use. Earlier previews retain their
original notices.
