# AGENTS.md

## Scope
- Applies to this repository.

## Stack
- Hugo static site.
- English only (`/`)

## Commands
- Build: `hugo --gc --minify`
- Dev server: `hugo server --buildDrafts`
- CI should run the same build command.

## Workflow
- Make small, focused commits using Conventional Commits.
- Do not commit unrelated local files (e.g. `settings.json`, temp/test files).
- Validate build before committing.
- Deployment: Cloudflare Pages via GitHub connection.
- CI: GitHub Actions for checks only (do not deploy from Actions).

## i18n rules
- Keep English URLs stable.
- Keep UI strings in `i18n/en.yaml`.

## UI testing
- Use `agent-browser` for visual checks before PR:
  - home (`/`)
  - posts
  - header/nav, RSS links

## Generated output
- `public/` is build output; do not hand-edit generated files.
