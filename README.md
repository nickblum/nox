# Nox Plants workspace

Nox brings the plant research, collection app, media pipeline, modeling guidance, and digital product work together. Each child is a separate Git checkout and can also be opened directly.

## Setup on macOS or Linux

Run setup from the Nox root with Git and Python 3.9 or newer.

```sh
python3 scripts/plants.py
```

Setup looks for existing repos alongside Nox and one directory higher. It prints their resolved paths and links them under `repos/`. Run it again after moving a checkout. Terraball, Hardware, and Thistlewick are matched against their GitHub origins during automatic discovery.

Use `python3 scripts/plants.py --clone` to clone missing checkouts beside Nox when a source is configured. Hardware, Terraball, and Thistlewick have default sources. Thistle can use its existing private Git remote, which you can look up with `git remote get-url origin` from a working Thistle checkout. For AI Media, reuse a checkout or set its Git remote as a local clone source.

For a different layout or to supply private or local clone sources, create `.plants.local.json` in Nox. Relative paths are resolved from the Nox root. A path entry selects the existing checkout directly or names the destination for an explicit clone. A source can be a Git remote URL or an absolute path to a local Git repo.

```json
{
  "paths": {
    "ai-media": "../ai-media",
    "terraball": "../../terraball"
  },
  "sources": {
    "ai-media": "ssh://git@your-git-host/path/to/ai-media.git",
    "thistle_backend": "ssh://git@your-git-host/path/to/thistle_backend.git"
  }
}
```

On this Mac, the automatic Terraball match resolves to `/Volumes/External SSD/terraball`. The host-specific config and generated links are Git-ignored.

## Open in Codex

In the desktop app, create a local **Plants** project with Nox as the primary folder. Use **Edit project → Add folder** to attach all resolved paths printed by setup. For the CLI, use `python3 scripts/plants.py codex` to start Codex in Nox with all checkout paths.

Nox supplies workspace instructions and skills. The child repos supply their own instructions and tooling when you work in them. [Codex local projects](https://learn.chatgpt.com/docs/projects#use-local-projects-for-folders-and-codebases) · [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## Child repos

| Checkout | Owns | Entry point |
|---|---|---|
| `ai-media` | Shared video tooling, render jobs, and export verification | `tools/video/README.md` |
| `thistle_backend` | Plants UI, collection and observation records, and Terraball release consumption | `README.md`, `static/plants.html`, `vendor/terraball/README.md` |
| `thistlewick` | Digital product sales, marketing, and production prep | `AGENTS.md`, `README.md`, `status/current.md` |
| `hardware` | Modeling and print-fit conventions | Mechanical print feedback in `AGENTS.md` |
| `terraball` | Cited plant research, reviewed knowledge records, and the SQLite snapshot | `docs/research/knowledge-data-contract.md`, `software/knowledge/README.md` |

The 2021 PHP app and RF controller are preserved in [archive/original-nox](archive/original-nox/).
