# MV-OPEN-LEARNING-RELEASE V05 — machine execution contract

**Intent:** enable offline, human-operable, AI-retrievable and machine-executable educational resource discovery without dependency on external models, APIs or CI minutes.

1. **Inherit:** use immutable IDs in `metadata/identity-registry.json` and the V04 crosswalk; do not recalculate IDs or rebuild PDFs/icons.
2. **Discover:** parse `manifest.json` as source inventory, `metadata/resources.jsonl` for record streaming, `START_HERE.html` for human access.
3. **Execute:** `python3 tools/resources.py list`, `search QUERY`, `show ID`, `export --format jsonl`, `verify`.
4. **Validate:** `python3 tools/preflight.py` for file integrity, GitHub limits, all offline HTML links, and checksum list.
5. **Preserve:** original binary SHA-256, filename and previous ID fields; do not move/rename a stable ID without updating the manifest and crosswalk.
6. **Rights:** CC BY 4.0 applies to applicant-authorised original educational materials, not presumed third-party/family archival sources. Always retain creator credits, rights caveats and provenance.
7. **Review gates:** human review before publication, sublicensing, rights adjudication, accessibility certification, and Council acquittal claims.
8. **Cost discipline:** no GitHub Actions workflows, no cloud services, no repeated OCR/PDF rendering and no duplicated binary asset paths.
9. **Verification receipt:** after GitHub merge, record exact repo URL, commit SHA, manifest version, validated file count, issue exceptions and human reviewer. Preparing a ZIP is not a publication receipt.

Unknown is not zero. Inferred teaching pairings are not validated. Online access and family rights are never implied by proximity in the catalogue.
