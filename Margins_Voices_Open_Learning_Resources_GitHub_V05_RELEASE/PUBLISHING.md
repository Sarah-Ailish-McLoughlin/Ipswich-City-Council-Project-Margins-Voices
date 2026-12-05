# GitHub publication — human and machine workflow

Target: `Sarah-Ailish-McLoughlin/Ipswich-City-Council-Project-Margins-Voices`

## Preflight (offline, no GitHub Actions)

Run at the extracted archive root:

```bash
python3 tools/preflight.py
python3 tools/resources.py verify
python3 tools/resources.py search "creative ownership"
```

Both checks SHALL pass. Review `RIGHTS.md` and scan for third-party assets, confidential information and personal data before public publication. The applicant approved CC BY 4.0 for original educational items; the publisher must validate any embedded third-party rights notices. Individual creator credits and icon visual descriptions have not been independently reviewed.

## Publish (human-approved branch + PR)

The ZIP is a transport envelope. **Do not upload the 241 MB ZIP as a repository file.** Extract and commit its constituent files. GitHub accepts files below 100 MB; this package's largest is about 25.2 MB.

For an empty repository, clone or initialise it via GitHub Desktop or Git, make the first repository commit with the provided `README.md`, then create a branch (`add-open-learning-library-v05`). Extract all remaining files into that branch's repository root, run the preflight, commit and push, and open a PR for review. If GitHub already contains files, inspect the existing tree and use a branch; never overwrite existing files without reconciliation.

**No GitHub Actions workflow is required or included.** These checks are executed locally with Python 3 standard library only. PR merging, public release and Council submission are separate decisions.

Suggested commit: `Add stable, accessible, machine-operable V05 learning library`.

## After merge

Independently verify `manifest.json`, `START_HERE.html`, `AGENTS.md`, identity crosswalk and 56 asset paths in the actual repository. Record the commit SHA in project evidence. Do not claim GitHub discoverability or public release until the merge is verified.
