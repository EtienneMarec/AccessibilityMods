# Decision log

One file per decision that shapes the project, numbered in order: `NNNN-short-title.md`.

A decision is never edited after the fact. To change one, write a new decision that supersedes it and mark the old one `Superseded by NNNN`.

Template:

```markdown
# NNNN. Title

- Status: Accepted | Proposed | Superseded by NNNN
- Date: YYYY-MM-DD

## Context
## Decision
## Consequences
```

| # | Decision | Status |
|---|---|---|
| [0001](0001-monorepo.md) | One repository for spec, core and all game mods | Accepted |
| [0002](0002-english-only.md) | Everything in the repository is written in English | Accepted |
| [0003](0003-deploy-by-copy.md) | Mods are deployed into games by copying build output | Accepted |
| [0004](0004-cross-platform.md) | Cross-platform by design: no dependency on a single OS | Accepted |
| [0005](0005-coop-in-scope.md) | Co-op games are in scope; anti-cheat and competitive games stay out | Accepted |
| [0006](0006-mod-loaders.md) | Each game uses its community's mod loader, behind a thin adapter | Accepted |
| [0007](0007-flash-reduction-research.md) | Flash reduction starts as a measured research project, outside the mods | Accepted |
| [0008](0008-licenses.md) | MIT for code, CC BY 4.0 for documentation and the standard | Accepted |
