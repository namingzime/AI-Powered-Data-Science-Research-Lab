# Requirements: Public Demo Starter

## Goal
Provide a minimal public repository that demonstrates a clean two-application layout.

## Requirements
1. The repository contains exactly two independent demo app folders under `apps/`.
2. Each app has its own README and runnable Streamlit entry point.
3. Examples use only synthetic or hard-coded public-safe sample content.
4. A root-level `.kiro/` directory is tracked by Git.
5. A visible MIT license is included.
6. Private data, unpublished research code, manuscripts, credentials, and personal information are excluded.

## Acceptance checks
- `apps/data-profile-demo/app.py` exists.
- `apps/text-metrics-demo/app.py` exists.
- `.kiro/steering/` and this spec are committed.
- `.gitignore` does not exclude `.kiro/`.
