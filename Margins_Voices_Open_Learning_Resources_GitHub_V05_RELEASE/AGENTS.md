# Machine-operable collection — Margins & Voices

## Authority and reading order
1. Read `README.md` and `RIGHTS.md` to understand project scope and rights.
2. Read `manifest.json` (canonical catalogue) or stream `metadata/resources.jsonl`.
3. Use `metadata/identity-registry.json` to resolve permanent IDs and aliases.
4. Use `python3 tools/resources.py list|search|show|verify|export` (standard library only).
5. Link or cite resource by stable ID and its `path`, retaining original attribution from source assets.

## SHALL obligations
- SHALL treat `MV-LEARN-###` and `MV-AAC-###` as permanent IDs, never derive replacements from hashes, spelling or title changes.
- SHALL preserve original source filenames in metadata, their checksum, rights and provenance; preserve asset bytes in subsequent edits.
- SHALL distinguish filename-derived AAC concepts and inferred relationships from visually or pedagogically reviewed evidence.
- SHALL not infer individual authorship, instructional effectiveness, publication consent for third-party materials, measured impact, completed print production or accessibility conformance.
- SHALL keep Council grant evidence distinct from wider project-enabled educational outputs.
- SHALL NOT assume the linked Rollo’s World family archive is licensed under this repository’s CC BY 4.0 terms.
- SHALL avoid network dependencies, automatic publication, GitHub Actions, or nonessential repeated extraction.
- SHALL verify checksums and local paths before publication and after changes.

## Executable commands
```
python3 tools/resources.py list
python3 tools/resources.py search "creative ownership"
python3 tools/resources.py show MV-AAC-001
python3 tools/resources.py export --format jsonl
python3 tools/resources.py verify
```
All commands work locally with Python 3 and no third-party packages. The `verify` command checks every original asset against the catalogue SHA-256, unique IDs and local text references. Search is case-insensitive over catalogue fields and any existing transcript, with no OCR/network request.

## Metadata status
`creator_metadata` and visual descriptions are carried from the prior package and have not been individually independently adjudicated. `related_resources` records text phrase matches rather than an approved curriculum relationship. CC BY 4.0 applies only to applicant-authorised original educational resources; retain creator attribution and third-party exceptions.
