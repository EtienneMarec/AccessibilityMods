# 0008. MIT for code, CC BY 4.0 for documentation and the standard

- Status: Accepted
- Date: 2026-12-17

## Context

The repository is public but had no license, so nobody could legally reuse it. The goal is the opposite: other modders should be able to take the standard and the code.

## Decision

| Content | License | Text |
|---|---|---|
| Code: source files, scripts, shaders, build files, configuration and manifests | MIT | [`LICENSE`](../../LICENSE) |
| `docs/`, `spec/` and every Markdown file | CC BY 4.0 | [`LICENSE-CC-BY-4.0.txt`](../../LICENSE-CC-BY-4.0.txt) |
| Third-party files | Their own license, kept next to them | - |

- Feature IDs, names and parameters may be used in any mod or game without asking. Copying the text of the standard requires the credit that CC BY 4.0 asks for: "AccessibilityMods, https://github.com/EtienneMarec/AccessibilityMods, CC BY 4.0".
- Contributions are accepted under the same licenses.

## Consequences

- Code without a license, or under a copyleft license such as GPL, cannot be copied into our files.
- A library under another license (Prism is MPL-2.0) stays a separate component with its notices, as [libraries.md](../research/libraries.md) describes.
- Both licenses allow commercial use.
- Changing license later needs the agreement of every contributor whose work is concerned.
