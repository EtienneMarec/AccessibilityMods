# Roadmap

Larger pieces of work, in the order they are expected. Details live in the linked documents.

## Now: real-time flash reduction

A measured research project for `photosensitivity.flash-reduction`: [decision 0007](decisions/0007-flash-reduction-research.md) (proposed), [research note](research/flash-reduction.md).

## Next: a screen reader for Unity menus, without per-game code

**Planned, not started. No code should be added for it yet.**

One mod that reads the menus of several Unity games with no code specific to each game (`vision.screen-reader-ui`). It is measured by the share of menus read correctly across five games.

What already exists:

- Speech through Prism in the Hollow Knight mod (`games/hollow-knight/`), built and deployed, not yet tested in game.
- [UnityAccessibilityLib](https://github.com/AccessMods/UnityAccessibilityLib) from AccessMods (MIT). To study before writing anything: contributing to it may be better than starting over.
- Text hooking for the common Unity UI systems, proven by XUnity.AutoTranslator ([libraries.md](research/libraries.md)).

Points to watch in today's choices:

- **Loader.** The Hollow Knight mod uses a loader that exists only for that game ([decision 0006](decisions/0006-mod-loaders.md)). A multi-game mod needs BepInEx or MelonLoader, plus a way to run on Hollow Knight. Speech, profile and feature code must stay free of Hollow Knight types.
- **Place in the repository.** A mod for several games does not fit `games/<id>/`. This needs its own decision.
- **Profile.** Settings are stored per game ID. A multi-game mod must find the ID of a game it does not know.
- **Our own menu.** It speaks by itself, so the generic reader must skip it, or everything is said twice.

This work will probably be the second user of the shared Unity code, and so create `core/unity/` under the rule of two.
