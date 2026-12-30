# Architecture of a native fullscreen change on HU6

This note describes, at an architectural level, how the paid solutions appear to work, so that an independent open-source effort can reason about the problem. It is based on contributor reports and sandboxed static analysis. It deliberately contains **no exploit code, no payload, no reverse-shell recipe, no vulnerable command or port, and no ready-to-run firmware or script.** Work only on hardware you own, in a controlled environment, and follow [responsible disclosure](../SECURITY.md).

## Two separate problems

Native full-width projection is not one change. It is two independent problems, and an open project should treat them separately:

- **A — Privileged access.** Obtaining a shell on the HU6 Linux system.
- **B — The fullscreen change.** Editing projection configuration and patching the rendering component, once a shell exists.

Access (A) is not the feature. It is only what makes (B) reachable. Much of the public interest and the commercial pricing is really about (A).

## A — How privileged access is reportedly obtained

Contributor reports and sandboxed analysis of one small USB board firmware describe the following shape:

- A small single-board computer (an RP2350-class board in the commercial case, but reportedly any board that can act as a **USB CDC-ECM/NCM Ethernet gadget** on the projection USB port) presents itself to the head unit as a network interface.
- On connection it brings up a **private point-to-point link** to the head unit, with a small DHCP responder and a minimal HTTP server, so the two devices can exchange files over USB.
- Contributors have suggested a connection to [CVE-2023-34404](https://github.com/klsecservices/Advisories/blob/master/K-Mercedes-Benz-2023-009.md). The advisory documents an NTG6 vulnerability. We have no independent confirmation that a specific commercial Pico firmware uses it or obtains root on API 081. See [fullscreen and wireless evidence](fullscreen-and-wireless.md).

This repository documents the **existence and research relevance** of that public CVE only. It does not publish the injection, the affected command, the ports, a reverse-shell recipe, or any step-by-step procedure, and it will not. A contributor who has independently reached an unprivileged shell has reported being able to read the relevant configuration files; see the [USB architecture note](usb-architecture.md).

### Why the commercial board firmware cannot simply be copied

The commercial board firmware is **commissioned and locked to a single board**. Sandboxed analysis shows an identity/commissioning scheme: an encrypted secret stored in flash, a fingerprint, a challenge/response step, and a small number of activation slots that are consumed on use. A failed operation can still consume a slot.

The practical consequence: redistributing the paid firmware does not give the community a reusable tool — it is tied to one board and a paid activation. **An open-source solution would have to be an independent, transparent reimplementation**, not a copy. This is the same reason open BMW infotainment work was built from scratch rather than by sharing a vendor binary.

## B — The fullscreen change itself

Once a shell exists, the change is at the Linux application and configuration level, and is documented separately in [RemoteUI and configuration](remoteui-and-config.md):

- **Configuration edits** to the Android Auto runtime files (`screenWidth`, `displayWidth`, `density`, `actualDensity`, `pixelAspectRatio`) and the Apple CarPlay configuration.
- **A binary patch** to the rendering component (`RemoteUI`), which — per the [firmware-specific patching hypothesis](remoteui-and-config.md#firmware-specific-patching-hypothesis) — is tied to specific builds, so there is no single universal edit.

A separate contributor's diagnostic review found **no variant-coding toggle** for fullscreen, which points to this application-level mechanism rather than standard coding. See the [reported negative result](fullscreen-coding.md#a-reported-negative-result).

### Independent corroboration

A separate architectural review of how commercial enablement tools are structured — looking at the app/workflow layer, not the fullscreen rendering mechanism itself — corroborates this A/B split from another angle. It describes two distinct, non-overlapping enablement paths:

- A **non-root coding path** over a diagnostic/OBD cable, which can toggle hardware-gated feature flags (for example, enabling wireless CarPlay/Android Auto) *if the vehicle already reports that hardware is present*. This path does not touch projection width or layout.
- The **root path** described above (A), which is what the fullscreen change (B) actually depends on.

This strengthens rather than contradicts the reported negative result: fullscreen is not reachable through ordinary variant coding because it sits on the other side of this split, at the application/configuration layer behind privileged access. No tool names, hosts, APIs or file contents from that review are reproduced here, consistent with this project's reference-level-only policy.

## What an open-source project still needs (no exploit required)

These are the open, non-weaponized questions where contributions genuinely help:

1. **Is configuration alone ever enough?** On some builds the width change may take effect without a binary patch. This is testable by an owner who already has authorized access, and needs no new exploit.
2. **An offline binary-diff method** for the rendering component, comparing an original and a legitimately modified copy from the *same* build, to identify what the patch actually changes (a hardcoded width, a viewport, a layout constraint, or a coordinate mapping). Share only a redacted summary of the difference.
3. **Reversibility and persistence.** Document, per build, whether the change survives a full reboot, whether any privileged service must remain, and whether the complete factory state can be restored.
4. **A transparent, reversible procedure** that an owner can audit before running, built independently of any proprietary payload.

Contributions, redacted observations and build-specific reports are welcome. See the [research roadmap](research-roadmap.md) and [how to contribute](../CONTRIBUTING.md).
