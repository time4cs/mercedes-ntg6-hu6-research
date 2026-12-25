# Finding the fullscreen change — a method for contributors

The fastest route to an open solution is **not** the access mechanism. It is a precise, build-specific description of the fullscreen change itself — the part the commercial tools actually sell. This note gives a reproducible method for an owner who **already has authorized access to their own unit** to locate exactly what changes, using this repository's offline tools, and to share a result others can build on.

Scope and rules:

- This note assumes you already have authorized access to a unit you own. It does **not** describe how to obtain access; that stays at the [architecture level](root-and-fullscreen-architecture.md) with a public CVE reference only.
- Share only **redacted** results: offsets, the nature of a change, the build id, and the measured visible effect. Never share the binaries, the vendor payload, or an access method.
- Keep file hashes and exact sizes private. Work only on your own hardware, and follow [responsible disclosure](../SECURITY.md).

## What "fullscreen" is made of

Two layers, to be tested separately (see [RemoteUI and configuration](remoteui-and-config.md)):

1. **Projection configuration files** (INI): Android Auto `aap.ini` / `aap39.ini`, Apple CarPlay `carplay25.ini`.
2. **A build-specific patch** to the `RemoteUI` rendering component.

Either may matter. The goal is to find out, per build, which is actually necessary.

## Fastest path first: the config-only test

Configuration edits are reversible and need no binary patch, so test them before anything else. **No contributor has reported this test in isolation yet, so it is the single most valuable open result.**

1. **Baseline.** Record panel resolution, the current projected window (measure with `tools/viewport.py` against a phone screenshot taken during projection), the software build id, and a private copy of the relevant INI files.
2. **Compute candidates.** Run `tools/fullscreen_config.py --panel-width <your panel width>` to get candidate full-width values.
3. **Change only the INI.** Apply the candidate values to the runtime configuration. Do **not** patch any binary. Reboot the unit fully.
4. **Measure again.** Use `tools/viewport.py`. Did the projected width grow? Do circular icons keep their shape (no stretch or crop)? Record per platform (Android Auto and CarPlay separately).
5. **Restore** the original INI afterward.

Outcomes:

- **Projection widens with config alone** → a reversible, open, binary-free result for that build. Report it; this is the best case.
- **No change** → the binary patch is required on that build. Continue below.

## If a binary patch is required: locate it by diff

1. **Obtain two copies, read-only, from the same build:** the original rendering component and a legitimately modified one (for example, after a modification you are authorized to have on your own unit). Record the build id and SHA-256, kept private.
2. **Diff them** with the repository tool:

   ```sh
   python3 tools/remoteui_diff.py original modified --disasm
   ```

   It reports the exact byte regions that change and the AArch64 instructions around each.
3. **Also diff the INI files** so configuration deltas are not confused with binary deltas.
4. **Classify each changed region.** Common possibilities:
   - a hardcoded width constant (for example a 32-bit `1280` → `1920`, little-endian `00 05 00 00` → `80 07 00 00`);
   - a comparison or bound that caps the viewport;
   - a layout constraint or a touch-coordinate mapping.

A single width constant is the ideal finding: it makes an **independent, reversible patch** straightforward to document openly, without copying any vendor payload.

## Apple CarPlay specifics

Apply the same method with `carplay25.ini` and the CarPlay path in the rendering component. We currently have less CarPlay data than Android Auto: a contributor reported a CarPlay window of **1280×708 inside a 1920×720 panel**, plus a **900×540** "destination" resolution of unknown role. A baseline capture and config-only test for CarPlay are therefore especially useful. Record whether the two platforms appear to share a rendering path or are handled separately.

## What to publish

For each report, redacted:

- platform (Android Auto or CarPlay), software build id and panel resolution;
- whether the config-only test changed the visible width;
- for a binary patch: relative offsets and the **nature** of each change (e.g. "a 32-bit width constant changed from 1280 to 1920"), never the bytes of a third-party binary;
- the measured visible result and whether circular icons kept their shape.

From enough redacted diffs across builds, the project can describe an **open, documented, reversible** patch — built from understanding, not from a copied payload. See the [research roadmap](research-roadmap.md) and [how to contribute](../CONTRIBUTING.md).
