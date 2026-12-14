# AI Risk Registry

This checkout contains the public data and documentation for local evaluation. Each distribution is immutable. No public launch or v1.0 stability commitment has been made.

Read [the release index](index.json) for the current distribution and prior citations. Select a release from a trusted checkout and keep its manifest digest with your selection. In that release's directory, use Python 3.12 or later and jsonschema 4.23 or later.

```sh
python verify.py "$MANIFEST_SHA256"
```

The verifier checks the selected file set, content digests, JSON schemas, hierarchy, relationship endpoints, mappings and the bulk download. A release directory is self-contained. To consume it, read the manifest, core.json and only the listed crosswalk editions. The bulk archive contains the same data files and their checksums. The outer manifest also covers the archive.

A record is cited by distribution and identifier. For example, cite **AI Risk Registry 202612.1, R-1110.001**. The rules, methodology and editorial decisions are under `guidance/`. Each edition includes its own terms, source references, coverage and mapping rationale. Class 4 legal examples are illustrative.

To propose a correction, identify the distribution, record, source and evidence for the change. Accepted corrections appear in a new release. If material must be withdrawn for confidentiality or redistribution reasons, keep its identifier in the release index with the reason and any successor. Copies already distributed may persist.

Redistribution terms are pending. This local preview does not grant rights in third-party sources.
