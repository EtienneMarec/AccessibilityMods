# 0001. One repository for spec, core and all game mods

- Status: Accepted
- Date: 2026-12-12

## Context

The spec, the shared engine code and the game mods will evolve together, especially early on. The project has a single developer for now.

## Decision

Everything lives in one git repository: `spec/`, `core/`, `games/<game-id>/`, `docs/`, `tools/`.

## Consequences

- A change to the core and the mods that use it lands in one commit.
- If a game mod later needs its own release cycle or its own maintainers, it can be split out with `git subtree split` without losing history.
