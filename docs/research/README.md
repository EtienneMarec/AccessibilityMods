# Research

## Game notes

Before any code is written for a game, it gets a research note: `docs/research/<game-id>.md`, from [`_template.md`](_template.md). The note decides whether the game is a good target and what is worth doing.

Game IDs are lowercase kebab-case of the game's name, with a year or edition only if needed to disambiguate: `hollow-knight`, `rayman-legends-retold`.

## Benchmarks

[`benchmarks/`](benchmarks/) collects the native accessibility options of games that do it well. They feed the spec: every option seen there should map to a feature ID, or become a new one.

| Game | Note |
|---|---|
| Rayman Legends Retold (2026) | [benchmarks/rayman-legends-retold.md](benchmarks/rayman-legends-retold.md) |
