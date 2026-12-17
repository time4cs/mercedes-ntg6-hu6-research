# Mercedes-Benz MBUX NTG6 / HU6 Research

Can Apple CarPlay and Android Auto use the full width of the factory NTG6 display without aftermarket hardware? This independent community project collects reproducible evidence for each platform separately.

**Status — open question.** No standard coding procedure or compatible HU6 build has been verified here. The first contribution is a reproducible fingerprint of a microcontroller image.

## Working hypothesis for native fullscreen

Our goal is full-width projection on both platforms, preferably without persistent root access or additional background services on HU6. No successful conversion has been independently verified.

The project contributor reports the following candidate widths from a review of a Windows application. The Windows application was not independently examined for this report. These numbers describe a hypothesis, not a tested coding procedure.

| Platform | Reported configuration | Baseline width | Candidate width |
| --- | --- | ---: | ---: |
| Android Auto | `aap.ini` and `aap39.ini`, fields `screenWidth` and `displayWidth` | 1280 | 1920 |
| Apple CarPlay | `carplay25.ini`, image width | 1280 | 1920 |

The phone may negotiate a wider image while MBUX still reserves a smaller display area. A 1920-pixel stream displayed inside the original viewport would support this explanation. A full-width image alone could also result from stretching or cropping. Record both dimensions and check whether circular icons retain their shape.

The contributor found references to width checks, RemoteUI, separate binary changes and restoration. The review also mentions Bosch diagnostic and DoIP resources and server downloads. No complete fullscreen patch was located in the executable or local cache. Whether RemoteUI, a library or another component controls the viewport remains unknown.

## Hardware and evidence limits

The reported setup requires a **Raspberry Pi Pico 2 W (RP2350)**. The offline Python tools require no board. The exact board requirement and the need for additional hardware during everyday projection remain unverified.

Sample 001 contains DHCP references. Its [UF2 header report](research/firmware-analysis.md) records 683,008 bytes and 1,334 blocks. SHA-256 for the complete file is `4852550fc39ee61fd7b031db52619ed85b7b88761629360673b02dff7f54e100`.

The contributor reports USB Ethernet, saved hotspot settings, automatic Wi-Fi reconnection, communication with HU6 and Windows, and privileged access management. A reported message suggests USB activity may occur without Wi-Fi. Static strings cannot establish what happens on connection. The firmware is excluded from this repository.

**Recovery remains unverified.** The contributor reports a workflow involving persistent root and an irreversible Pico OTP secure boot option. License backups, system archives and individual rollback controls do not establish full recovery after a failed modification. Do not assume that connecting the board is read-only.

## Questions for independent review

- Does connection alone change HU6, and does any vehicle information leave the local network?
- On build 081, can configuration alone account for fullscreen? Do both platforms share a display component?
- Which factory components change, and does fullscreen persist without privileged access or added services?
- Can the entire factory state be restored? What happens during subsequent Mercedes-Benz updates?

## Research tracks

- [Compare HU6 releases](research/firmware-compatibility.md) including 080, 081, FreshUp 3.7 and FreshUp 4.
- [Measure the projection area](research/fullscreen-coding.md) and evaluate documented DTS Monaco variant parameters.
- [Study USB architecture](research/usb-architecture.md) and check the CDC-ECM hypothesis.
- [Review UF2 evidence](research/firmware-analysis.md) for RP2350 and the proposed Raspberry Pi Pico 2 W platform.

## Reproduce the metadata

Use Python 3.8+ with a local file you are authorized to inspect. Both tools use the standard library and read files offline.

```sh
python3 tools/firmware-info.py sample.uf2
python3 tools/uf2-parser.py sample.uf2
```

The parser checks block framing and summarizes headers. It cannot certify completeness, authenticity or device compatibility.

## Join the research

Engineers, researchers and owners can start with one [redacted observation](CONTRIBUTING.md). Partial-width results are useful too. See [security reporting](SECURITY.md) before sharing.

This project is independent of Mercedes-Benz. Work only on authorized hardware in a controlled environment. Third-party firmware remains subject to its original ownership and licensing terms.
