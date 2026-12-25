# Public projects and the remaining HU6 question

Our goal is a reproducible, openly licensed way to use the factory display for Apple CarPlay and Android Auto without an extra device in everyday use. This repository currently provides research and offline measurement tools.

| Public work | What contributors can learn | Where the comparison stops |
| --- | --- | --- |
| [BMW / MINI NBT Evo CarPlay project](https://github.com/st1ng/nbtevo-carplay-advanced) | Record exact software builds and distinguish in-car tests from untested configurations. | BMW layout results do not establish Mercedes-Benz compatibility or Android Auto support. |
| [BMW MGU app store project](https://github.com/robertnisipeanu/mgu-store) | An openly developed BMW infotainment project shows the kind of transparent, reproducible work this repository aims for. | A BMW head unit differs from HU6; its methods do not transfer directly. |
| [Community projection compatibility table](https://github.com/catplay-labs/catplay) | The project lists MBUX 1 NTG 6.0 and documents projection compatibility. | A working projection connection does not demonstrate a native change to the HU6 viewport. |

In the public sources reviewed, we found no reproducible open-source demonstration of native full-width projection on HU6 for both platforms. This is a limited search result. Commercial demonstrations and forum reports can suggest configurations to test, but do not by themselves establish the mechanism.

## A lead worth checking

Contributors note that Baidu CarLife reportedly renders full-width on some Mercedes-Benz units sold in China. If a non-Chinese unit carries CarLife configuration files, comparing them against the Apple CarPlay and Android Auto configuration could show whether full-width rendering is already expressed somewhere in the factory configuration. Record the exact files and build, and share only a redacted summary.

### Independent public corroboration

A public owner forum thread on this exact question ([AutoGMT, "CarPlay Full Screen with NTG6"](https://autogmt.com/threads/carplay-full-screen-with-ntg6.1762/)) is useful corroboration, cited here for its publicly posted content only — no private, paid or proprietary material:

- Multiple posters independently state that **ordinary variant coding cannot make CarPlay full-width**, matching the [reported negative result](fullscreen-coding.md#a-reported-negative-result) found elsewhere in this project.
- Posters report the Baidu CarLife wide-screen path requires **NTG6 API level 081 or a later software build**, matching the build threshold already in the [HU6 compatibility matrix](firmware-compatibility.md).
- They describe CarLife as a gated, Mercedes-native optional feature (comparable to other dealer/coding-activated options such as a track-telemetry function, a dashcam function, or smartphone integration itself), enabled or blocked through the vehicle's standard online/offline variant-coding and entitlement process — the same general coding architecture used for any factory option, not something specific to this project.
- One poster lists several plain-text values reportedly visible among the System Activation / RemoteUI-related coding parameters, including region tags (`Europe`, `China`, `Japan`) and one labelled `TEST-CARPLAY`. Nobody in the thread reports getting it to work. The existence of a test-labelled value is a lead worth independently confirming, not a result.
- Separately, this public commercial-activation market (the one this project exists to make unnecessary) is itself evidence of build-dependence: providers that advertise this upgrade publicly describe it as conditional on the specific vehicle's software version, sometimes requiring a software update first, and ask for the customer's own head-unit software screen before confirming feasibility — the same kind of measurement this project asks owners for, just collected per paying customer instead of openly.

## What would change that assessment?

A useful report links to public source code with explicit reuse terms, specifies the HU6 variant and full software build, and documents the visible result for each platform. State whether extra hardware or services remained necessary. Include an independent reproduction when available. Do not upload proprietary files or identifiers.

An API label alone is insufficient for matching reports. Record API 080 or 081, software build and FreshUp generation independently. A missing option in one diagnostic dataset cannot rule out every configuration.
