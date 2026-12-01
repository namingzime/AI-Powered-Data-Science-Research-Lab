# Repository Structure

- `.kiro/`: project-level Kiro steering and specifications.
- `apps/data-profile-demo/`: first standalone application.
- `apps/text-metrics-demo/`: second standalone application.
- `docs/`: public documentation.
- Root files: shared setup, dependencies, license, and repository overview.

Keep the two applications separate. Shared dependencies belong in the root requirements file unless a future app needs a clearly isolated environment.
