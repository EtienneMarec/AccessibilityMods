# AccessibilityMods

A library of mods that adds accessibility options to games that lack them, following **one shared standard**: the same settings, the same names and the same behavior from one game to the next.

The project takes inspiration from games that already ship strong options (for example *Rayman Legends Retold*) and from existing community mods (Say the Spire, Hearthstone Access, [AccessMods](https://accessmods.github.io/), and others).

> Status: **design phase**. No mod is usable yet.

## Layout

| Folder | Contents |
|---|---|
| [`spec/`](spec/) | The standard: catalog of accessibility features (`features.yaml`) |
| [`docs/`](docs/) | Vision, architecture, decisions, per-game research notes |
| [`core/`](core/) | Shared code, one base per engine (Unity, Unreal, ...) |
| [`games/`](games/) | One subproject per game |
| [`tools/`](tools/) | Development scripts (build, deploy into the game) |
| [`research/`](research/) | Experiments and measurements; no mod depends on them |

Start with [docs/vision.md](docs/vision.md), then [docs/architecture.md](docs/architecture.md). Planned work is in [docs/roadmap.md](docs/roadmap.md).

## Testing a mod locally

1. Copy `local.config.example.json` to `local.config.json` and set the game's install folder.
2. Run:

   ```powershell
   ./tools/deploy.ps1 -Game <game-id>
   ```

   On Linux and macOS, use [PowerShell 7](https://learn.microsoft.com/powershell/scripting/install/installing-powershell): `pwsh ./tools/deploy.ps1 -Game <game-id>`.

The script builds the mod and copies **only the build output** into the game folder. Source code stays in this repository.

## Platforms

Windows, Linux (including Steam Deck and Proton) and macOS. No feature depends on a tool specific to one operating system ([decision 0004](docs/decisions/0004-cross-platform.md)).

## Contributing

The project is open to advice and contributions, especially from people directly affected by the disabilities it targets. A contribution guide will follow once the first mod is playable.

## License

Code is under the [MIT license](LICENSE). Documentation and the standard (`docs/`, `spec/` and Markdown files) are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Third-party components keep their own license. Details in [decision 0008](docs/decisions/0008-licenses.md).
