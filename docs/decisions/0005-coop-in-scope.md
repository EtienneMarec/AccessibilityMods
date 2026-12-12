# 0005. Co-op games are in scope

- Status: Accepted
- Date: 2026-12-12
- Amends: the "single-player or offline only" boundary in [vision.md](../vision.md) and hard rule 2 in `CLAUDE.md`

## Context

The original boundaries excluded every multiplayer game, to avoid anti-cheat bans and fairness problems. But playing with other people matters: disabled players should be able to join friends in co-op games, and those games are some of the most played (Lethal Company, PEAK, Deep Rock Galactic, Risk of Rain 2, Barotrauma, Sea of Thieves...). The research also showed that a whole group of features (chat speech-to-text and text-to-speech, ping systems, voice-chat captions) exists only in multiplayer.

## Decision

1. **Co-op and casual multiplayer games are in scope**, provided they have **no anti-cheat** and mods are tolerated by the publisher. No co-op game is being worked on yet; they are candidates for later.
2. **Still excluded**: games with anti-cheat, competitive PvP, ranked modes and online leaderboards. Accessibility assists there raise fairness debates and ban risks that the project cannot handle yet.
3. **In co-op, a feature must never degrade other players' experience.**
   - Presentation features (subtitles, captions, color filters, text size, speech output, remapping) are local to the player who enables them.
   - Features that change shared game state (game speed, enemy behavior, damage to the world) are allowed only if every player, or the host, agrees, and the mod must make that visible. If the game cannot keep them local or agreed, they are not offered in multiplayer.
   - A mod states clearly whether it is client-side only or must be installed by every player.
4. **Communication features become in scope.** A `communication` category is added to the spec when the first co-op game is worked on, as the conditions inventory suggested (XAG 119, GAG Speech section).

## Consequences

- Research notes for co-op games add go/no-go checks: anti-cheat, publisher policy on mods in multiplayer, client-side vs all-players install, and host authority.
- Parts of the conditions inventory marked "out of scope (multiplayer)" are back in scope for co-op games.
- Competitive games stay out until a later decision revisits them.
