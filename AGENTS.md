# Nox Plants workspace

Use Nox for Plants work that spans projects. Keep shared setup, skills, and integration notes here.

- Run `python3 scripts/plants.py` to resolve the child checkouts. Use `repos/<name>/` for navigation and the resolved checkout paths for Git, tests, and tooling.
- Before working in a child checkout, read its root `AGENTS.md` and the applicable instructions down to the target directory. Follow that checkout's issue, Git, and verification rules.
- Use [the workspace map](README.md#child-repos) to pick the owner. Terraball owns reviewed plant evidence and snapshots. Thistle owns individual plants, observation history, and the UI that consumes the knowledge release. AI Media owns video production. Hardware maintains reusable CAD and print-fit guidance. Thistlewick owns digital product sales, marketing, and production prep.
- Keep deliverables in the repo that owns them. Cross-repo handoffs should identify the source revision or asset and the downstream verification.
- The original Nox app lives under `archive/original-nox/`.
