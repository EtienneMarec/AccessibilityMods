# Research

## Game notes

Before any code is written for a game, it gets a research note: `docs/research/<game-id>.md`, from [`_template.md`](_template.md). The note decides whether the game is a good target and what is worth doing.

Game IDs are lowercase kebab-case of the game's name, with a year or edition only if needed to disambiguate: `hollow-knight`, `rayman-legends-retold`.

| Game | Note | Decision |
|---|---|---|
| Hollow Knight | [hollow-knight.md](hollow-knight.md) | Go (first test game) |

## Reference studies

| Document | Contents |
|---|---|
| [conditions-inventory.md](conditions-inventory.md) | Disabilities and conditions (permanent, temporary, situational), barriers in games, solutions, modding feasibility |
| [libraries.md](libraries.md) | Libraries, models and tools the project can build on, with licenses and status |
| [flash-reduction.md](flash-reduction.md) | Real-time flash reduction: existing filters, thresholds read at the source, choice of judges |

## Benchmarks

[`benchmarks/`](benchmarks/) collects the native accessibility options of games that do it well. They feed the spec: every option seen there should map to a feature ID, or become a new one.

| Game | Note |
|---|---|
| Rayman Legends Retold (2026) | [benchmarks/rayman-legends-retold.md](benchmarks/rayman-legends-retold.md) |
