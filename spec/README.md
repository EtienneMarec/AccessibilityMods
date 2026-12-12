# The standard

[`features.yaml`](features.yaml) is the single source of truth for every accessibility feature the project knows about. Mods implement features from this list; they do not invent their own names.

## Feature fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | `<category>.<kebab-name>`. **Stable forever**: never renamed or reused. To replace a feature, deprecate it. |
| `category` | yes | One of the categories below. Must match the `id` prefix. |
| `name` | yes | Short human-readable name. |
| `summary` | yes | One sentence: what the player gets. |
| `needs` | yes | Conditions or situations this feature helps with. |
| `params` | no | Player-adjustable parameters (see below). |
| `scope` | yes | Where it can be implemented: `universal` (achievable with an external tool, no mod needed; preferably a cross-platform tool, and never a dependency, see [decision 0004](../docs/decisions/0004-cross-platform.md)), `engine` (generic per engine, belongs in `core/`), `game` (always game-specific work). A `universal` feature can still be worth implementing in a mod, so that it behaves the same on every system. |
| `refs` | no | Guideline references (see below). |
| `notes` | no | Short implementation caveats. Longer design notes go in `docs/features/<id>.md`. |
| `status` | yes | `draft`, `stable` or `deprecated`. |
| `replaced_by` | no | For deprecated features: the ID that replaces it. |

Every feature also has an implicit boolean `enabled` parameter, **off by default**.

### Parameters

```yaml
params:
  - { name: size, type: enum, values: [small, medium, large, xlarge], default: medium }
  - { name: opacity, type: float, min: 0.0, max: 1.0, default: 0.5 }
```

Types: `bool`, `int`, `float`, `enum`, `color`, `list`.

### Categories

`vision`, `hearing`, `motor`, `cognition`, `photosensitivity`, `motion`, `phobia`, `assist`.

A `communication` category (chat speech-to-text and text-to-speech, pings, voice-chat captions) will be added with the first co-op game ([decision 0005](../docs/decisions/0005-coop-in-scope.md)).

### References

- `GAG`: [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/), cited by guideline name.
- `XAG<n>`: [Xbox Accessibility Guidelines](https://learn.microsoft.com/gaming/accessibility/guidelines), cited by number.
- `APX`: [AbleGamers Accessible Player Experiences](https://accessible.games/accessible-player-experiences/), cited by pattern name.
- `W3C COGA`: [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/), cited by pattern title.
- `seen-in`: games that ship this option natively, as design references.

Draft references were written from memory and must be checked against the source before a feature becomes `stable`.

## Versioning

While the spec is in `draft`, anything can change. Once a feature is `stable`, its ID, behavior and parameters can only change in backward-compatible ways: new optional parameters and new enum values are allowed, removals are not.

Longer design notes for a feature go in [`docs/features/<id>.md`](../docs/features/).
