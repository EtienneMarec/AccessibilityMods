# 0003. Mods are deployed into games by copying build output

- Status: Accepted
- Date: 2026-12-12

## Context

Mods have to be tested inside the installed game. Cloning the source into game folders would scatter copies of the code to keep in sync and risks committing game files.

## Decision

Source code stays in this repository. `tools/deploy.ps1` builds a mod and copies only its build output (`games/<id>/dist/`) into the game's mod-loader folder. Install paths are machine-specific and live in the uncommitted `local.config.json`.

## Consequences

- One source of truth; game folders only ever contain build artifacts.
- Each new game needs an entry in `local.config.json` before it can be deployed.
- Games that need a non-standard deployment provide their own `games/<id>/deploy.ps1`.
